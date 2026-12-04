"""Per-language test: accuracy and macro F1 per model and for the weighted ensemble, plus coverage
(language routing, models available per language, share of reviews routed to the right model group).
Sources per language are tried in order; if none loads, rows from ml/data are used.
Run from backend:  python -m scripts.language_benchmark --cap 400"""
import argparse
import json
from pathlib import Path

from app.services import benchmark as B
from app.services import polarity_check as P
from app.services import sentiment
from app.services import stacker as S
from app.services.language import detect_language
from app.services.routing import MEMBERS, group_of
from scripts.benchmark_labeled import weights_for
from scripts.eval_heldout import OUT, label_of, predict, read

DOCS = Path("../docs")
NAMES = {"en": "English", "es": "Spanish", "de": "German", "fr": "French", "hi": "Hindi", "pt": "Portuguese"}
# (hub id, config, split, label kind)
SOURCES = {
    "en": [("SetFit/amazon_reviews_multi_en", None, "test", "5")],
    "es": [("SetFit/amazon_reviews_multi_es", None, "test", "5"), ("mteb/tweet_sentiment_multilingual", "spanish", "test", "3")],
    "de": [("SetFit/amazon_reviews_multi_de", None, "test", "5"), ("mteb/tweet_sentiment_multilingual", "german", "test", "3")],
    "fr": [("SetFit/amazon_reviews_multi_fr", None, "test", "5"), ("mteb/tweet_sentiment_multilingual", "french", "test", "3")],
    "hi": [("mteb/tweet_sentiment_multilingual", "hindi", "test", "3"), ("cardiffnlp/tweet_sentiment_multilingual", "hindi", "test", "3")],
    "pt": [("mteb/tweet_sentiment_multilingual", "portuguese", "test", "3")],
}


def load_hf(hub, cfg, split, kind):
    from datasets import load_dataset
    ds = load_dataset(hub, cfg, split=split) if cfg else load_dataset(hub, split=split)
    tcol, lcol = B.pick_columns(ds.column_names)
    if tcol is None or lcol is None:
        raise ValueError(f"columns {ds.column_names} not recognised")
    names = getattr(ds.features.get(lcol), "names", None)
    rows = []
    for ex in ds:
        lab = B.polarity(ex[lcol], names, kind)
        t = str(ex[tcol] or "").strip()
        if lab and 3 <= len(t) <= 1500:
            rows.append((t, lab))
    return rows


def load_local(lang):
    rows = []
    for f in ("test_seen.jsonl", "test_unseen.jsonl"):
        rows += [r for r in read(f) if r.get("lang") == lang]
    return [(r["text"], label_of(r)) for r in rows if 3 <= len(r["text"]) <= 1500]


def load_lang(lang, cap):
    for hub, cfg, split, kind in SOURCES.get(lang, []):
        try:
            rows = load_hf(hub, cfg, split, kind)
            if len(rows) >= 30:
                src = hub + (f"/{cfg}" if cfg else "")
                break
        except Exception as e:
            print(f"  {hub} {cfg or ''}: {type(e).__name__}: {str(e)[:90]}")
    else:
        rows, src = load_local(lang), "ml/data (local public rows)"
    if lang == "hi" and rows:
        o = P.orientation([(t, {"neg": 0, "pos": 2}[y]) for t, y in rows if y in ("neg", "pos")])
        if o["verdict"] == "inverted":
            rows = [(t, {"neg": "pos", "pos": "neg"}.get(y, y)) for t, y in rows]
            print("  labels were swapped in this source; corrected")
    return B.stratified(rows, cap), src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=int, default=400, help="reviews per language")
    ap.add_argument("--only", default="", help="comma list of language codes")
    a = ap.parse_args()
    want = [x for x in a.only.split(",") if x] or list(SOURCES)
    val_all = read("val.jsonl")
    md = ["# Language test: accuracy and coverage", "",
          "Each language is scored with the models of its route group, then combined with the weighted ensemble the pipeline uses. "
          "Labels are written by people (polarity datasets) or derived from product-review stars. Intervals are 95% bootstrap ranges.", ""]
    summary, cover, out_json = [], [], {}
    wcache = {}
    for lang in want:
        print(f"\n=== {NAMES.get(lang, lang)}")
        rows, src = load_lang(lang, a.cap)
        if len(rows) < 30:
            print("  skipped: no usable rows")
            continue
        g = group_of(lang)
        members = [k for k in MEMBERS[g] if sentiment.available(k)]
        if not members:
            print(f"  skipped: no models for group {g}")
            continue
        if g not in wcache:
            wcache[g] = weights_for(g, members, val_all)
        w = wcache[g]
        texts = [{"text": t} for t, _ in rows]
        gold = [y for _, y in rows]
        probs = {}
        for k in members:
            print(f"  scoring with {k} ...")
            probs[k] = [tuple(p[:3]) for p in predict(k, texts)]
        systems = {k: B.score_system(gold, probs[k], False) for k in members}
        systems["weighted ensemble"] = B.score_system(
            gold, [S.weighted_average(members, {k: probs[k][i] for k in members}, w) for i in range(len(gold))], False)
        det = [detect_language(t)[0] for t, _ in rows]
        exact = sum(d == lang for d in det) / len(det)
        routed = sum(group_of(d) == g for d in det) / len(det)
        mix = {c: gold.count(c) for c in set(gold)}
        md += B.table_for(NAMES.get(lang, lang), f"Source: {src}", len(gold), mix, systems)
        e = systems["weighted ensemble"]
        summary.append((NAMES.get(lang, lang), len(gold), e["accuracy"], e["macro_f1"]))
        cover.append((NAMES.get(lang, lang), g, ", ".join(members), exact, routed))
        out_json[lang] = {"source": src, "n": len(gold), "systems": systems, "language_id": exact, "routed_ok": routed}
        print(f"  ensemble: accuracy {e['accuracy']:.3f}, macro F1 {e['macro_f1']:.3f}; routed to the right group {routed:.0%}")
    if summary:
        head = ["## Summary (weighted ensemble)", "", "| Language | Reviews | Accuracy | Macro F1 |", "|---|---|---|---|"]
        head += [f"| {n} | {c} | {B.f(a_)} | {B.f(f_)} |" for n, c, a_, f_ in summary]
        head += ["", "## Coverage", "",
                 "| Language | Route group | Models that vote | Language detected exactly | Routed to the right group |", "|---|---|---|---|---|"]
        head += [f"| {n} | {g} | {m} | {ex:.1%} | {ro:.1%} |" for n, g, m, ex, ro in cover]
        head += ["", f"Languages covered: {len(summary)}. Hinglish (Hindi in Latin script) is detected by cue words and routed to the multilingual group.", ""]
        md = md[:4] + head + md[4:]
    DOCS.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    (DOCS / "language_benchmark.md").write_text("\n".join(md), encoding="utf-8")
    (OUT / "language_benchmark.json").write_text(json.dumps(out_json, indent=2, default=str), encoding="utf-8")
    print("\nwrote", DOCS / "language_benchmark.md")


if __name__ == "__main__":
    main()

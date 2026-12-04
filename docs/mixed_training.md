# Mixed-genre training results (cross-validated, rows the models never trained on)

Result: **applied** - beats the weighted average across genres without hurting reviews.

Overall macro F1: weighted average 0.730, stacker 0.745. Accuracy 0.751 to 0.756.

| Source | Rows | Weighted avg acc | Stacker acc | Weighted avg F1 | Stacker F1 | Stacker without text clues F1 |
|---|---|---|---|---|---|---|
| amazon_polarity | 700 | 0.933 | 0.933 | 0.945 | 0.945 | 0.940 |
| financial_news | 700 | 0.661 | 0.701 | 0.577 | 0.562 | 0.552 |
| reviews | 1400 | 0.749 | 0.749 | 0.673 | 0.693 | 0.675 |
| sst2 | 700 | 0.769 | 0.769 | 0.833 | 0.833 | 0.820 |
| sst5 | 700 | 0.723 | 0.714 | 0.662 | 0.639 | 0.648 |
| tweet_eval | 700 | 0.739 | 0.724 | 0.732 | 0.704 | 0.736 |
| tweet_sentiment | 700 | 0.690 | 0.710 | 0.678 | 0.711 | 0.730 |

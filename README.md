# ReviewIQ – Customer Review Sentiment Analysis Platform

An intelligent customer review analysis platform that combines sentiment analysis, rating intelligence, aspect-based analysis, and complaint clustering to help businesses understand customer feedback and identify hidden dissatisfaction.

## Key Features

- **Multi-Format Upload:** Supports 8 file formats with automatic column-role detection.
- **Review Processing:** Cleans review data and filters spam to improve analysis quality.
- **Ensemble Sentiment Analysis:** Uses TF-IDF, RoBERTa, XLM-R, and nlptown models through a language-routed ensemble with a gated learned stacker.
- **Rating Intelligence:** Combines textual sentiment with star ratings to identify rating-text mismatches, calculate True Rating, and uncover Hidden Dissatisfaction in 4–5 star reviews.
- **Aspect-Based Analysis:** Uses Sentence-BERT for aspect tagging and complaint clustering.
- **Issue Prioritization:** Groups complaints into ranked issues to highlight recurring customer concerns.
- **Actionable Insights:** Provides dashboards, ranked issues, and AI-assisted draft replies.

## Model Performance

| Dataset / Evaluation | Performance |
|---|---:|
| Amazon Polarity Accuracy | 94.4% |
| SST-2 Accuracy | 87.6% |
| Sentence-level ABSA agreement | 89.1% |

The aspect-based analysis matched an independent ABSA model on 89.1% of evaluated sentences.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React |
| Database | PostgreSQL, pgvector |
| NLP & Transformers | Hugging Face Transformers, RoBERTa, XLM-R, Sentence-BERT |
| Machine Learning | Scikit-learn, TF-IDF, Ensemble Learning |
| Deployment | Docker |

## System Workflow

1. **Upload:** Import customer reviews in supported file formats.
2. **Detection:** Automatically identify relevant columns and their roles.
3. **Preprocessing:** Clean review text and filter spam.
4. **Sentiment Analysis:** Apply the language-routed ensemble to classify review sentiment.
5. **Rating Intelligence:** Compare textual sentiment with star ratings to identify mismatches and hidden dissatisfaction.
6. **Aspect Analysis:** Extract aspects and cluster complaints using Sentence-BERT.
7. **Insights:** Display dashboards, ranked customer issues, and draft replies.

## Technical Highlights

- Language-aware routing across multiple sentiment models.
- Gated learned stacking to combine model predictions.
- Joint analysis of review text and numerical ratings.
- Sentence-BERT-based aspect tagging and complaint clustering.
- PostgreSQL-backed job queue for processing tasks.
- Docker-based application infrastructure.

## Future Improvements

- Expand evaluation across additional multilingual review datasets.
- Improve aspect-level sentiment classification.
- Enhance complaint clustering and issue prioritization.
- Extend dashboard analytics and response recommendations.

---

**ReviewIQ** — Turning customer feedback into actionable business insights.

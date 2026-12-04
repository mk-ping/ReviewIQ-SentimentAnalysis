# Benchmark on human-labelled sentiment datasets

These datasets carry sentiment labels written by people, so they test the model without relying on star ratings. Binary sets (positive or negative) are scored on those two classes only. Intervals are 95% bootstrap ranges.

## Summary (weighted ensemble)

| Dataset | What it is | Reviews | Accuracy | Macro F1 | Best system |
|---|---|---|---|---|---|
| tweet_eval | Tweets, 3 classes, people-labelled (SemEval) | 500 | 0.622 | 0.628 | roberta |
| tweet_sentiment | Tweets, 3 classes, people-labelled | 499 | 0.681 | 0.677 | learned stacker |
| sst5 | Movie sentences, 5 levels collapsed to 3 | 500 | 0.744 | 0.658 | weighted ensemble |
| sst2 | Movie sentences, positive or negative | 500 | 0.872 | 0.872 | weighted ensemble |
| amazon_polarity | Product reviews, positive or negative | 500 | 0.938 | 0.938 | learned stacker |
| financial_news | Finance tweets, 3 classes | 500 | 0.650 | 0.582 | roberta |
| imdb | Movie reviews, positive or negative | 500 | 0.878 | 0.878 | weighted ensemble |
| amazon_reviews_en | Product reviews, 1 to 5 stars turned into negative, neutral, positive | 500 | 0.732 | 0.654 | learned stacker |
| amazon_reviews_es | Spanish product reviews, stars to 3 classes | 500 | 0.778 | 0.699 | nlptown |
| amazon_reviews_de | German product reviews, stars to 3 classes | 500 | 0.738 | 0.640 | nlptown |
| **average** | | | **0.763** | **0.722** | |

### tweet_eval

Tweets, 3 classes, people-labelled (SemEval). 500 reviews (neg 162, neu 242, pos 96).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.486 | 0.446 to 0.530 | 0.450 | 0.162 | 0.157 | 0.652 | 0.0337 | 0.050 |
| roberta | 0.726 | 0.690 to 0.768 | 0.734 | 0.571 | 0.568 | 0.883 | 0.0685 | 0.008 |
| nlptown | 0.438 | 0.392 to 0.486 | 0.387 | 0.294 | 0.225 | 0.751 | 0.2558 | 0.080 |
| weighted ensemble | 0.622 | 0.586 to 0.666 | 0.628 | 0.454 | 0.433 | 0.856 | 0.0725 | 0.026 |
| learned stacker | 0.680 | 0.644 to 0.722 | 0.682 | 0.484 | 0.482 | 0.851 | 0.0433 | 0.008 |

### tweet_sentiment

Tweets, 3 classes, people-labelled. 499 reviews (neg 143, neu 200, pos 156).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.573 | 0.531 to 0.613 | 0.577 | 0.349 | 0.347 | 0.772 | 0.0487 | 0.040 |
| roberta | 0.689 | 0.647 to 0.727 | 0.690 | 0.546 | 0.538 | 0.878 | 0.0873 | 0.034 |
| nlptown | 0.501 | 0.457 to 0.545 | 0.445 | 0.331 | 0.284 | 0.766 | 0.1920 | 0.092 |
| weighted ensemble | 0.681 | 0.641 to 0.721 | 0.677 | 0.552 | 0.531 | 0.871 | 0.0951 | 0.040 |
| learned stacker | 0.717 | 0.677 to 0.756 | 0.721 | 0.581 | 0.577 | 0.880 | 0.0307 | 0.022 |

### sst5

Movie sentences, 5 levels collapsed to 3. 500 reviews (neg 206, neu 88, pos 206).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.630 | 0.586 to 0.670 | 0.536 | 0.398 | 0.394 | 0.744 | 0.1060 | 0.160 |
| roberta | 0.656 | 0.614 to 0.698 | 0.615 | 0.485 | 0.476 | 0.830 | 0.0933 | 0.036 |
| nlptown | 0.652 | 0.606 to 0.690 | 0.559 | 0.443 | 0.442 | 0.785 | 0.0635 | 0.086 |
| weighted ensemble | 0.744 | 0.704 to 0.780 | 0.658 | 0.589 | 0.588 | 0.842 | 0.1501 | 0.044 |
| learned stacker | 0.740 | 0.698 to 0.774 | 0.650 | 0.582 | 0.579 | 0.850 | 0.0433 | 0.052 |

### sst2

Movie sentences, positive or negative. 500 reviews (neg 245, pos 255).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.790 | 0.756 to 0.824 | 0.790 | 0.580 | 0.580 | 0.854 | 0.1052 | 0.210 |
| roberta | 0.844 | 0.812 to 0.876 | 0.844 | 0.694 | 0.689 | 0.920 | 0.0835 | 0.156 |
| nlptown | 0.814 | 0.776 to 0.846 | 0.813 | 0.629 | 0.627 | 0.899 | 0.0483 | 0.186 |
| weighted ensemble | 0.872 | 0.842 to 0.900 | 0.872 | 0.744 | 0.744 | 0.935 | 0.0904 | 0.128 |
| learned stacker | 0.870 | 0.842 to 0.900 | 0.870 | 0.741 | 0.740 | 0.941 | 0.0237 | 0.130 |

### amazon_polarity

Product reviews, positive or negative. 500 reviews (neg 250, pos 250).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.842 | 0.810 to 0.876 | 0.842 | 0.684 | 0.684 | 0.927 | 0.0957 | 0.158 |
| roberta | 0.912 | 0.886 to 0.936 | 0.912 | 0.824 | 0.824 | 0.970 | 0.0313 | 0.088 |
| nlptown | 0.934 | 0.910 to 0.954 | 0.934 | 0.868 | 0.868 | 0.982 | 0.0182 | 0.066 |
| weighted ensemble | 0.938 | 0.916 to 0.958 | 0.938 | 0.876 | 0.876 | 0.985 | 0.0889 | 0.062 |
| learned stacker | 0.942 | 0.918 to 0.960 | 0.942 | 0.884 | 0.884 | 0.985 | 0.0053 | 0.058 |

### financial_news

Finance tweets, 3 classes. 500 reviews (neg 73, neu 328, pos 99).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.654 | 0.608 to 0.694 | 0.472 | 0.234 | 0.223 | 0.660 | 0.0687 | 0.030 |
| roberta | 0.684 | 0.642 to 0.724 | 0.587 | 0.350 | 0.348 | 0.806 | 0.0743 | 0.004 |
| nlptown | 0.220 | 0.186 to 0.260 | 0.215 | 0.102 | 0.061 | 0.604 | 0.4297 | 0.124 |
| weighted ensemble | 0.650 | 0.610 to 0.690 | 0.582 | 0.349 | 0.347 | 0.777 | 0.1358 | 0.018 |
| learned stacker | 0.704 | 0.664 to 0.746 | 0.578 | 0.357 | 0.343 | 0.810 | 0.0553 | 0.002 |

### imdb

Movie reviews, positive or negative. 500 reviews (neg 250, pos 250).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.816 | 0.782 to 0.852 | 0.816 | 0.632 | 0.632 | 0.898 | 0.0920 | 0.184 |
| roberta | 0.832 | 0.798 to 0.864 | 0.832 | 0.664 | 0.664 | 0.914 | 0.0823 | 0.168 |
| nlptown | 0.864 | 0.832 to 0.892 | 0.864 | 0.729 | 0.728 | 0.939 | 0.0387 | 0.136 |
| weighted ensemble | 0.878 | 0.848 to 0.908 | 0.878 | 0.756 | 0.756 | 0.955 | 0.0810 | 0.122 |
| learned stacker | 0.876 | 0.848 to 0.904 | 0.876 | 0.753 | 0.752 | 0.954 | 0.0342 | 0.124 |

### amazon_reviews_en

Product reviews, 1 to 5 stars turned into negative, neutral, positive. 500 reviews (neg 200, neu 100, pos 200).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.652 | 0.610 to 0.686 | 0.600 | 0.458 | 0.457 | 0.810 | 0.1096 | 0.082 |
| roberta | 0.702 | 0.658 to 0.738 | 0.620 | 0.528 | 0.525 | 0.844 | 0.0875 | 0.060 |
| nlptown | 0.734 | 0.696 to 0.770 | 0.662 | 0.582 | 0.579 | 0.881 | 0.0659 | 0.028 |
| weighted ensemble | 0.732 | 0.688 to 0.768 | 0.654 | 0.578 | 0.575 | 0.878 | 0.0917 | 0.028 |
| learned stacker | 0.734 | 0.696 to 0.770 | 0.663 | 0.581 | 0.579 | 0.876 | 0.0592 | 0.038 |

### amazon_reviews_es

Spanish product reviews, stars to 3 classes. 500 reviews (neg 200, neu 100, pos 200).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.462 | 0.418 to 0.510 | 0.431 | 0.176 | 0.175 | 0.639 | 0.0352 | 0.180 |
| nlptown | 0.780 | 0.744 to 0.820 | 0.718 | 0.653 | 0.651 | 0.915 | 0.0283 | 0.028 |
| xlmr | 0.700 | 0.660 to 0.740 | 0.614 | 0.526 | 0.520 | 0.812 | 0.0693 | 0.062 |
| weighted ensemble | 0.778 | 0.742 to 0.816 | 0.699 | 0.650 | 0.643 | 0.888 | 0.1527 | 0.040 |

### amazon_reviews_de

German product reviews, stars to 3 classes. 500 reviews (neg 200, neu 100, pos 200).

| System | Accuracy | 95% range | Macro F1 | MCC | Kappa | ROC AUC | ECE | Opposite errors |
|---|---|---|---|---|---|---|---|---|
| tfidf | 0.426 | 0.382 to 0.468 | 0.400 | 0.120 | 0.116 | 0.571 | 0.0204 | 0.264 |
| nlptown | 0.794 | 0.760 to 0.828 | 0.740 | 0.676 | 0.675 | 0.916 | 0.0273 | 0.018 |
| xlmr | 0.666 | 0.624 to 0.704 | 0.545 | 0.473 | 0.459 | 0.765 | 0.1234 | 0.078 |
| weighted ensemble | 0.738 | 0.698 to 0.772 | 0.640 | 0.589 | 0.577 | 0.885 | 0.1367 | 0.050 |

### multilingual_hi

Skipped: RuntimeError.

### multilingual_es

Skipped: RuntimeError.

### multilingual_de

Skipped: RuntimeError.

### multilingual_fr

Skipped: RuntimeError.

# ReviewIQ final metrics

Generated 18 Nov 2026. Every number below comes from a script in backend/scripts, so it can be reproduced.

## 1. How to read this

- Macro F1 averages the F1 of negative, neutral and positive equally, so the rare neutral class counts as much as positive.
- MCC and Cohen kappa correct for chance agreement. Quadratic kappa also penalises negative-versus-positive mistakes more than negative-versus-neutral ones.
- ROC AUC, log loss and Brier score judge the probabilities, not just the final label. Expected calibration error says whether 90% confidence means right about 90% of the time.
- 95% ranges come from resampling the test reviews. McNemar and paired bootstrap tests say whether a difference between two systems is more than noise.

## 2. Model comparison on held-out data

Each model alone, the ensemble, and the ensemble with one model removed. Intervals are 95% bootstrap ranges.

**Route group english, seen categories (stars)**

| System | Macro F1 | 95% range | Accuracy |
|---|---|---|---|
| tfidf | 0.675 | 0.640 to 0.707 | 0.717 |
| roberta | 0.593 | 0.558 to 0.624 | 0.702 |
| nlptown | 0.737 | 0.698 to 0.769 | 0.790 |
| ensemble (all) | 0.720 | 0.679 to 0.755 | 0.783 |
| ensemble without tfidf | 0.689 | 0.648 to 0.722 | 0.768 |
| ensemble without roberta | 0.740 | 0.702 to 0.775 | 0.788 |
| ensemble without nlptown | 0.659 | 0.613 to 0.694 | 0.747 |

Ensemble minus best single model (nlptown): -0.016, no clear difference.

**Route group english, unseen categories (stars)**

| System | Macro F1 | 95% range | Accuracy |
|---|---|---|---|
| tfidf | 0.644 | 0.608 to 0.677 | 0.682 |
| roberta | 0.595 | 0.554 to 0.633 | 0.675 |
| nlptown | 0.703 | 0.665 to 0.742 | 0.762 |
| ensemble (all) | 0.700 | 0.662 to 0.741 | 0.757 |
| ensemble without tfidf | 0.680 | 0.635 to 0.720 | 0.747 |
| ensemble without roberta | 0.730 | 0.697 to 0.768 | 0.777 |
| ensemble without nlptown | 0.636 | 0.598 to 0.672 | 0.703 |

Ensemble minus best single model (nlptown): -0.003, no clear difference.

**Route group english, polarity (tweets, Hindi)**

| System | Macro F1 | 95% range | Accuracy |
|---|---|---|---|
| tfidf | 0.648 | 0.606 to 0.687 | 0.665 |
| roberta | 0.625 | 0.587 to 0.659 | 0.657 |
| nlptown | 0.493 | 0.461 to 0.519 | 0.592 |
| ensemble (all) | 0.669 | 0.626 to 0.714 | 0.720 |
| ensemble without tfidf | 0.618 | 0.578 to 0.659 | 0.675 |
| ensemble without roberta | 0.612 | 0.574 to 0.651 | 0.692 |
| ensemble without nlptown | 0.715 | 0.672 to 0.749 | 0.740 |

Ensemble minus best single model (tfidf): +0.022, no clear difference.

**Route group multi, polarity (tweets, Hindi)**

| System | Macro F1 | 95% range | Accuracy |
|---|---|---|---|
| tfidf | 0.536 | 0.490 to 0.570 | 0.550 |
| xlmr | 0.324 | 0.290 to 0.351 | 0.333 |
| ensemble (all) | 0.514 | 0.474 to 0.547 | 0.545 |

Ensemble minus best single model (tfidf): -0.022, no clear difference.

## 3. Learned combination (stacker) versus weighted average

The weighted average is what the pipeline used before. The stacker learns each model's habits from the validation split. It is switched on only when cross-validation shows a clear gain. Test-set numbers below were never used for training or for that decision.

### Route group: english

Gate: applied. beats the weighted average in cross-validation. Validation reviews: 1500. Cross-validated macro F1: stacker 0.715, weighted average 0.692.

**seen categories (stars), n=600**

| Metric | Weighted average | Stacker |
|---|---|---|
| Accuracy | 0.785 | 0.765 |
| Balanced accuracy | 0.721 | 0.749 |
| Macro precision | 0.737 | 0.745 |
| Macro recall | 0.721 | 0.749 |
| Macro F1 | 0.723 | 0.739 |
| Weighted F1 | 0.773 | 0.774 |
| MCC | 0.660 | 0.646 |
| Cohen kappa | 0.657 | 0.641 |
| Quadratic kappa | 0.811 | 0.790 |
| ROC AUC (one vs rest) | 0.903 | 0.912 |
| Log loss (lower is better) | 0.549 | 0.538 |
| Brier score (lower is better) | 0.308 | 0.316 |
| Opposite-polarity errors (lower is better) | 0.032 | 0.027 |
| Expected calibration error (lower is better) | 0.0746 | 0.0140 |
| Macro F1, 95% range | 0.683 to 0.760 | 0.699 to 0.776 |
| Accuracy, 95% range | 0.752 to 0.817 | 0.732 to 0.798 |

Significance: McNemar exact test p = 0.2408 (38 reviews only the stacker got right, 50 only the average). Paired bootstrap on macro F1: +0.016 (95% range -0.020 to +0.054), no clear difference.

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| neg | 0.863 | 0.714 | 0.781 | 220 |
| neu | 0.491 | 0.689 | 0.573 | 122 |
| pos | 0.883 | 0.845 | 0.863 | 258 |

**unseen categories (stars), n=600**

| Metric | Weighted average | Stacker |
|---|---|---|
| Accuracy | 0.757 | 0.722 |
| Balanced accuracy | 0.698 | 0.715 |
| Macro precision | 0.704 | 0.725 |
| Macro recall | 0.698 | 0.715 |
| Macro F1 | 0.700 | 0.702 |
| Weighted F1 | 0.753 | 0.743 |
| MCC | 0.618 | 0.597 |
| Cohen kappa | 0.616 | 0.583 |
| Quadratic kappa | 0.786 | 0.783 |
| ROC AUC (one vs rest) | 0.880 | 0.886 |
| Log loss (lower is better) | 0.598 | 0.631 |
| Brier score (lower is better) | 0.341 | 0.371 |
| Opposite-polarity errors (lower is better) | 0.035 | 0.013 |
| Expected calibration error (lower is better) | 0.0478 | 0.0356 |
| Macro F1, 95% range | 0.663 to 0.739 | 0.668 to 0.734 |
| Accuracy, 95% range | 0.725 to 0.788 | 0.688 to 0.753 |

Significance: McNemar exact test p = 0.0295 (32 reviews only the stacker got right, 53 only the average). Paired bootstrap on macro F1: +0.002 (95% range -0.033 to +0.035), no clear difference.

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| neg | 0.831 | 0.705 | 0.763 | 244 |
| neu | 0.396 | 0.684 | 0.502 | 117 |
| pos | 0.948 | 0.757 | 0.842 | 239 |

**polarity (tweets, Hindi), n=600**

| Metric | Weighted average | Stacker |
|---|---|---|
| Accuracy | 0.722 | 0.717 |
| Balanced accuracy | 0.668 | 0.721 |
| Macro precision | 0.684 | 0.708 |
| Macro recall | 0.668 | 0.721 |
| Macro F1 | 0.671 | 0.702 |
| Weighted F1 | 0.713 | 0.724 |
| MCC | 0.560 | 0.579 |
| Cohen kappa | 0.558 | 0.571 |
| Quadratic kappa | 0.665 | 0.656 |
| ROC AUC (one vs rest) | 0.876 | 0.890 |
| Log loss (lower is better) | 0.669 | 0.640 |
| Brier score (lower is better) | 0.383 | 0.378 |
| Opposite-polarity errors (lower is better) | 0.092 | 0.077 |
| Expected calibration error (lower is better) | 0.0959 | 0.0257 |
| Macro F1, 95% range | 0.629 to 0.713 | 0.666 to 0.736 |
| Accuracy, 95% range | 0.682 to 0.757 | 0.680 to 0.748 |

Significance: McNemar exact test p = 0.8496 (54 reviews only the stacker got right, 57 only the average). Paired bootstrap on macro F1: +0.031 (95% range -0.007 to +0.071), no clear difference.

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| neg | 0.817 | 0.647 | 0.722 | 241 |
| neu | 0.492 | 0.744 | 0.592 | 121 |
| pos | 0.814 | 0.773 | 0.793 | 238 |

### Route group: multi

Gate: applied. beats the weighted average in cross-validation. Validation reviews: 579. Cross-validated macro F1: stacker 0.598, weighted average 0.526.

**polarity (tweets, Hindi), n=576**

| Metric | Weighted average | Stacker |
|---|---|---|
| Accuracy | 0.545 | 0.630 |
| Balanced accuracy | 0.538 | 0.627 |
| Macro precision | 0.540 | 0.631 |
| Macro recall | 0.538 | 0.627 |
| Macro F1 | 0.514 | 0.627 |
| Weighted F1 | 0.519 | 0.629 |
| MCC | 0.328 | 0.446 |
| Cohen kappa | 0.314 | 0.444 |
| Quadratic kappa | 0.324 | 0.342 |
| ROC AUC (one vs rest) | 0.723 | 0.811 |
| Log loss (lower is better) | 0.955 | 0.814 |
| Brier score (lower is better) | 0.573 | 0.478 |
| Opposite-polarity errors (lower is better) | 0.111 | 0.170 |
| Expected calibration error (lower is better) | 0.0557 | 0.0510 |
| Macro F1, 95% range | 0.474 to 0.549 | 0.586 to 0.661 |
| Accuracy, 95% range | 0.503 to 0.582 | 0.589 to 0.663 |

Significance: McNemar exact test p = 0.0000 (93 reviews only the stacker got right, 44 only the average). Paired bootstrap on macro F1: +0.113 (95% range +0.074 to +0.155), beats.

| Class | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| neg | 0.597 | 0.695 | 0.642 | 200 |
| neu | 0.712 | 0.679 | 0.695 | 193 |
| pos | 0.585 | 0.508 | 0.544 | 183 |

## Not yet run

- database not reachable (ConnectionRefusedError); start it and run again for the gold-set and star metrics

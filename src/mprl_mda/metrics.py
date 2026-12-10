"""Paper metrics and validation threshold from the formal evaluator."""
import numpy as np
from sklearn.metrics import roc_auc_score, average_precision_score, accuracy_score, f1_score, matthews_corrcoef

def validation_f1_threshold(y, p):
    y = np.asarray(y, dtype=int)
    p = np.asarray(p, dtype=float)
    if len(y) != len(p) or not len(y) or not np.isfinite(p).all():
        raise ValueError("Invalid validation probabilities for threshold selection")
    thresholds = np.unique(p)
    scores = np.asarray([f1_score(y, p >= threshold, zero_division=0) for threshold in thresholds])
    return float(thresholds[int(np.argmax(scores))])  # sorted thresholds: lowest tie wins


def all_metrics(y, p, thr=0.5):
    y = np.asarray(y, dtype=int)
    p = np.asarray(p, dtype=float)
    if len(y) != len(p) or not len(y) or not np.isfinite(p).all():
        raise ValueError("Invalid evaluation probabilities")
    yh = (p >= thr).astype(int)
    return dict(auroc=roc_auc_score(y, p), aupr=average_precision_score(y, p),
                accuracy=accuracy_score(y, yh), f1=f1_score(y, yh),
                mcc=matthews_corrcoef(y, yh))

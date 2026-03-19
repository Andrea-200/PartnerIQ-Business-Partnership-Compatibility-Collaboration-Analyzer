import numpy as np
from sklearn.linear_model import LogisticRegression


# normalize compatibility between partners
def compatibility_score(a, b):
    max_diff = 4
    return 1 - (abs(a - b) / max_diff)


# weighted model
def overall_score(scores):
    weights = [0.4, 0.3, 0.3]
    total = 0

    for s, w in zip(scores, weights):
        total += s * w

    return total


# logistic regression risk model
def predict_risk(score):

    risk = (1 - score) * 100

    return risk/100
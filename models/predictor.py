from sklearn.linear_model import LogisticRegression
import numpy as np

# Dummy training data (IMPORTANT: we’ll improve later)
# [similarity, matched_skills, missing_skills]
X = np.array([
    [0.9, 8, 1],
    [0.8, 7, 2],
    [0.7, 6, 3],
    [0.6, 5, 4],
    [0.5, 4, 5],
    [0.4, 3, 6],
    [0.3, 2, 7],
    [0.2, 1, 8],
])

# 1 = selected, 0 = rejected
y = np.array([1, 1, 1, 1, 0, 0, 0, 0])

model = LogisticRegression()
model.fit(X, y)


def predict_selection(similarity, matched_skills, missing_skills):
    features = np.array([[similarity, matched_skills, missing_skills]])
    probability = model.predict_proba(features)[0][1]
    return round(probability * 100, 2)
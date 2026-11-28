from pathlib import Path

import joblib
from sklearn.datasets import load_iris

model_path = Path(__file__).resolve().parents[1] / "model.joblib"
model = joblib.load(model_path)
species_names = load_iris().target_names


def predict(features):
    """Identify one iris from sepal length, sepal width, petal length and petal width."""
    label = model.predict([features])[0]
    return species_names[label]

from app.predict import predict

from sklearn.datasets import load_iris

LABELS = load_iris().target_names


def test_prediction_returns_valid_class():
    features = (5.1, 1.4, 3.5, 0.2)
    result = predict(features)
    assert result in LABELS

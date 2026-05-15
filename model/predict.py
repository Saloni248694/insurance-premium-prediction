import pickle
import pandas as pd


with open("model/model.pkl", "rb") as f:
    model = pickle.load(f)


MODEL_VERSION = "1.0.0"


def predict_output(data: dict):

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    probabilities = model.predict_proba(df)[0]

    class_labels = model.classes_

    class_probabilities = {
        label: float(prob)
        for label, prob in zip(class_labels, probabilities)
    }

    confidence = max(class_probabilities.values())

    return {
        "predicted_category": prediction,
        "confidence": confidence,
        "class_probabilities": class_probabilities
    }
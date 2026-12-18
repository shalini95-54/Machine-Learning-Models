
import joblib
import pandas as pd

# Load the saved model bundle
bundle = joblib.load("random_forest_attack_model.joblib")

model = bundle["model"]
feature_cols = bundle["feature_cols"]
attack_labels = bundle["attack_labels"]


def predict_attack(sample):
    """Predict whether network traffic is benign or an attack."""

    # Create a copy so the original input is not modified
    sample = sample.copy()

    # Feature engineering
    sample["syn_ratio"] = sample["syn"] / max(sample["pkts"], 1)
    sample["http_404_ratio"] = (
        sample["http_404"] / max(sample["http_reqs"], 1)
    )
    sample["pkts_per_dport"] = (
        sample["pkts"] / max(sample["dports"], 1)
    )

    # Arrange features in the exact training order
    input_df = pd.DataFrame([sample])[feature_cols]

    # Make prediction
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)[0]

    confidence = max(probabilities) * 100

    return {
        "predicted_class": prediction,
        "attack_type": attack_labels[prediction],
        "confidence": round(confidence, 2)
    }


# Example network traffic
sample = {
    "pkts": 120,
    "tcp": 100,
    "udp": 10,
    "icmp": 10,
    "syn": 80,
    "dports": 15,
    "dsts": 8,
    "mean_len": 450,
    "http_reqs": 20,
    "http_404": 5,
    "http_uris": 12,
    "ssh_fails": 2,
    "ssh_users": 3
}

# Run prediction
result = predict_attack(sample)

print("Predicted Class:", result["predicted_class"])
print("Attack Type:", result["attack_type"])
print("Confidence:", result["confidence"], "%")

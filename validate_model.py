"""
validate_model.py
Validate phishing detection model with sample URLs
"""

from app.model_predict import predict_url
import pandas as pd

# -----------------------------
#  Test URLs
# -----------------------------
test_urls = {
    "https://www.google.com": "Legitimate",
    "https://www.wikipedia.org": "Legitimate",
    "https://github.com": "Legitimate",
    "https://www.bankofamerica.com": "Legitimate",
    "https://www.amazon.in": "Legitimate",
    "http://192.168.0.1/login/secure-update": "Phishing",
    "http://login-paypal.com.verify-user-account.net/": "Phishing",
    "http://update-yourbankinfo.security-login.ru/": "Phishing",
    "http://free-gift-card.win/microsoft": "Phishing",
    "http://secure-facebook-login.com/verify": "Phishing"
}

# -----------------------------
#  Run predictions
# -----------------------------
results = []

print("\n VALIDATING MODEL ON SAMPLE URLS\n")

for url, true_label in test_urls.items():
    pred = predict_url(url)
    results.append({
        "URL": url,
        "Expected": true_label,
        "Predicted": "Legitimate" if "Legitimate" in pred else "Phishing",
        "Raw Output": pred
    })
    print(f"URL: {url}")
    print(f"→ Expected: {true_label}")
    print(f"→ Predicted: {pred}\n")

# -----------------------------
#  Summary
# -----------------------------
df = pd.DataFrame(results)
df["Match"] = df["Expected"] == df["Predicted"]

print("\n🧾 SUMMARY REPORT")
print(df[["URL", "Expected", "Predicted", "Match"]])

accuracy = df["Match"].mean() * 100
print(f"\n Validation Accuracy: {accuracy:.2f}%")

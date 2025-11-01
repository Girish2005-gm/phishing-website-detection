"""
Enhanced training script:
- Trains both XGBoost and Random Forest models
- Compares accuracy and saves the better one to model/xgb_model.joblib
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from xgboost import XGBClassifier
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

print(" Loading dataset...")
data = pd.read_csv('dataset/phishing.csv')

print(" Original shape:", data.shape)

# Drop id column if present
if 'id' in data.columns:
    data = data.drop(columns=['id'])
    print(" Dropped 'id' column")

# Ensure label column is valid
if 'CLASS_LABEL' in data.columns:
    data['CLASS_LABEL'] = data['CLASS_LABEL'].replace(-1, 0).astype(int)
else:
    raise ValueError("Dataset must contain 'CLASS_LABEL' column")

# Remove duplicates
data = data.drop_duplicates().reset_index(drop=True)
print(" After dedup shape:", data.shape)

# Split features and target
X = data.drop(columns=['CLASS_LABEL'])
y = data['CLASS_LABEL']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f" Train shape: {X_train.shape}, Test shape: {X_test.shape}")

# -----------------------------
# 1️ Train XGBoost Model
# -----------------------------
print("\n Training XGBoost...")
xgb_model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    use_label_encoder=False,
    eval_metric='logloss',
    random_state=42,
    verbosity=0
)
xgb_model.fit(X_train, y_train)
xgb_pred = xgb_model.predict(X_test)
xgb_acc = accuracy_score(y_test, xgb_pred)

print(f" XGBoost Accuracy: {xgb_acc*100:.2f}%")
print(classification_report(y_test, xgb_pred))

# -----------------------------
# 2️ Train Random Forest Model
# -----------------------------
print("\n Training Random Forest...")
rf_model = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    random_state=42,
    n_jobs=-1
)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_acc = accuracy_score(y_test, rf_pred)

print(f"Random Forest Accuracy: {rf_acc*100:.2f}%")
print(classification_report(y_test, rf_pred))

# -----------------------------
# 3️ Compare and Save Best Model
# -----------------------------
os.makedirs("model", exist_ok=True)

if xgb_acc >= rf_acc:
    joblib.dump(xgb_model, "app/model/xgb_model.joblib")
    print("\n Saved best model: XGBoost ")
else:
    joblib.dump(rf_model, "app/model/xgb_model.joblib")
    print("\n Saved best model: Random Forest ")

print("\n Training complete! Model saved to app/model/xgb_model.joblib")

# 🛡️ Phishing Website Detection

A machine learning project to detect phishing websites based on URL and domain-level features.
Built with **Python, Scikit-learn, Flask, and XGBoost**, this application predicts whether a given website is *Legitimate* or *Phishing* through a clean, minimal web interface.

---

## 🚀 Features

* URL-based and domain-based feature extraction
* Trained models using **XGBoost** and **Random Forest**
* Evaluated using accuracy, precision, recall, and confusion matrix
* Flask-based web deployment for real-time predictions
* Minimal and elegant UI for easy interaction

---

## 🧠 Workflow

1. **Data Preprocessing** – Cleaned and normalized dataset, handled missing values, dropped ID columns.
2. **Model Training** – Trained and evaluated models using cross-validation.
3. **Evaluation** – Compared performance metrics and finalized best model.
4. **Deployment** – Integrated Flask for real-time phishing detection using saved model.

---

## 🥩 Tech Stack

**Languages & Tools**
Python, Flask, Scikit-learn, XGBoost, Pandas, NumPy, HTML, CSS

---

## 📊 Results

* Achieved high accuracy on test data with balanced precision and recall.
* XGBoost model selected for production deployment.
* Random Forest used for model comparison and validation.

---

## 💻 Project Structure

* **app.py** → Flask web server
* **templates/** → Frontend HTML templates
* **model/** → Trained model files (.joblib)
* **dataset/** → CSV dataset for training
* **model_predict.py** → Prediction and preprocessing logic
* **train_model.py** → Model training and evaluation

---

## 🦯 How It Works

Enter a website URL → Model extracts features → Predicts if the site is **Legitimate** or **Phishing** in real-time.

---

## 📸 UI Overview

Simple, minimal interface with:

* Input field for website URL
* “Scan” button
* Result card with clear verdict (Legitimate / Phishing)

![alt text](image.png)
---

## 👨‍💻 Author

Built with ❤️ by Girish Kumar


## 🪪 License

This project is licensed under the MIT License. You are free to use, distribute, and modify it for learning or personal projects.


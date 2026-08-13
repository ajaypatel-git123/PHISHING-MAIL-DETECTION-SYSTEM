# 🛡️ Phishing Mail Detection System

A machine learning-based web application that detects **phishing emails** and analyzes **suspicious URLs**.

The system uses **TF-IDF + LinearSVC** for email classification and a **rule-based URL scanner** to identify common phishing indicators.

---

## ✨ Features

### 📧 Email Detection

- Analyze email subject and body
- TF-IDF text feature extraction
- LinearSVC machine learning model
- Classifies emails as:
  - 🟢 Safe
  - 🔴 Phishing

### 🔗 URL Scanner

Checks URLs for suspicious characteristics such as:

- 🔒 HTTPS usage
- 🌐 IP address instead of domain
- ⚠️ Suspicious keywords
- 📊 Risk score

URL results are classified as:

- 🟢 Low Risk
- 🟡 Medium Risk
- 🔴 High Risk

### 🛡️ Security Report

The application provides a combined report containing:

- Email prediction
- URL risk
- URL score
- Detection reasons
- Overall risk level

---

## 🧠 Machine Learning

The email detection system follows this pipeline:

```text
Email Subject + Body
        ↓
   Text Cleaning
        ↓
      TF-IDF
        ↓
  Feature Vector
        ↓
    LinearSVC
        ↓
 Safe / Phishing

````

### Model

**LinearSVC (Linear Support Vector Classifier)**

### Feature Extraction

**TF-IDF (Term Frequency-Inverse Document Frequency)**

---

## 📊 Model Performance

The model was evaluated using an **80/20 train-test split** with `random_state=42`.

### Test Accuracy

**99.78%**

```text
Accuracy: 0.9978291405950709
```

The classification report showed approximately **1.00 precision, recall, and F1-score** when rounded to two decimal places on the test set.

> The reported accuracy is based on the held-out test split and does not necessarily represent real-world performance on completely new emails.

---

## 🔗 URL Detection Example

Example suspicious URL:

```text
http://192.168.1.20/login/verify
```

Result:

```text
🔴 Risk: High
📊 Score: 6

⚠️ URL does not use HTTPS
⚠️ URL uses an IP address
⚠️ Contains suspicious keyword: login
```

---

## 🛠️ Technologies

| Category           | Technology            |
| ------------------ | --------------------- |
| Language           | Python                |
| Backend            | Flask                 |
| Machine Learning   | Scikit-learn          |
| Model              | LinearSVC             |
| Feature Extraction | TF-IDF                |
| Data Processing    | Pandas                |
| Model Saving       | Joblib                |
| Frontend           | HTML, CSS, JavaScript |
| API Testing        | Requests              |

---

## 📁 Project Structure

```text
PHISHING-MAIL-DETECTION-SYSTEM/
│
├── app.py
├── train_model.py
├── url_scanner.py
├── test_api.py
├── requirements.txt
├── README.md
│
├── phishing_model.pkl
├── vectorizer.pkl
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ajaypatel-git123/PHISHING-MAIL-DETECTION-SYSTEM.git
```

### 2. Open the project

```bash
cd PHISHING-MAIL-DETECTION-SYSTEM
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Flask

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

---

## 🧪 API

### 📧 Email Prediction

**Endpoint**

```text
POST /predict
```

**Request**

```json
{
  "subject": "Account Verification Required",
  "body": "Your account will be suspended unless you verify your information."
}
```

**Response**

```json
{
  "prediction": "Phishing"
}
```

### 🔗 URL Scanning

**Endpoint**

```text
POST /scan-url
```

The API analyzes the URL and returns its risk level, score, and reasons.

**Example Response**

```json
{
  "risk": "High",
  "score": 6,
  "reasons": [
    "URL does not use HTTPS",
    "URL uses an IP address",
    "Contains suspicious keyword: login"
  ]
}
```

---

## 🔐 Limitations

* The URL scanner uses rule-based detection.
* The system may produce false positives or false negatives.
* Model performance can vary on emails that differ significantly from the training data.
* The system is intended as an educational/security project and is not a replacement for enterprise email security solutions.

---

## 🚀 Future Improvements

* 📎 Attachment detection
* 🌐 Advanced URL reputation checking
* 🔍 Domain and WHOIS analysis
* 🔐 SSL certificate analysis
* 🤖 Advanced machine learning models
* 📧 Email file upload
* 📊 Detailed prediction reports
* 🧪 Testing with additional external datasets

---

## 👨‍💻 Author

**Ajay Patel**

B.Tech Computer Science (AI)

🔗 GitHub:
[https://github.com/ajaypatel-git123](https://github.com/ajaypatel-git123)

---

## ⭐ Project Goal

To build a practical phishing detection system that combines **machine learning** and **rule-based security techniques** to help identify potentially malicious emails and URLs.


from flask import Flask, request, render_template
from url_scanner import scan_url
import joblib

app = Flask(__name__, static_folder="static", static_url_path="/static")

model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan-url", methods=["POST"])
def scan_url_api():

    data = request.get_json()

    url = data["url"]

    result = scan_url(url)

    return result

@app.route("/predict", methods=["POST"])
def predict():
  data = request.get_json()

  subject = data["subject"]
  body = data["body"]

  email_text = subject + " " + body

  email_vector = vectorizer.transform([email_text])

  prediction = model.predict(email_vector)

  if prediction[0] == 1:
    result = "Phishing"
  else:
    result ="Safe"

  return {
    "prediction" : result
  }


if __name__ == "__main__":
  app.run(debug = True)

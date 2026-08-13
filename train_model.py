from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
import joblib
ceas_df = pd.read_csv("dataset/CEAS_08.csv")

# print("First 5 Rows:")
# print(ceas_df.head())

# print("\nShape:")
# print(ceas_df.shape)

# print("\nColumns:")
# print(ceas_df.columns)

# print("\nInformation:")
# ceas_df.info()

# print("\nMissing Values:")
# print(ceas_df.isnull().sum())

# print("\nDuplicate Rows:")
# print(ceas_df.duplicated().sum())

# print("\nLabel Distribution:")
# print(ceas_df["label"].value_counts())

# print("\nURLs Distribution:")
# print(ceas_df["urls"].value_counts())


# -----------------------------
# Create Clean DataFrame
# -----------------------------
 
df = ceas_df[["subject", "body", "label", "urls"]].copy()

# print(df.head())
# print(df.columns)
# print("\n print shape")
# print(df.shape)

df["subject"] = df["subject"].fillna("")


print("\nMissing Values:")
print(df.isnull().sum())

# Combine subject and body into a single text column
df["text"] = df["subject"] + " " + df["body"]

# print(df[["subject", "body", "text"]].head())



# Create TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    min_df=2
)

# Convert text into TF-IDF feature matrix
X = vectorizer.fit_transform(df["text"])

# print(type(X))
# print(X.shape)

# print(vectorizer.get_feature_names_out()[:20])

# print("Vocabulary Size:", len(vectorizer.get_feature_names_out()))

y = df["label"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# print(X_train.shape)
# print(X_test.shape)
# print(y_train.shape)
# print(y_test.shape)

# nb_model = MultinomialNB()

# nb_model.fit(X_train, y_train)

# print("Naive Bayes model trained successfully!")

# y_pred = nb_model.predict(X_test)

# # print(y_pred[:10])
# # print(y_test[:10].values)

# print("Accuracy:", accuracy_score(y_test, y_pred))

# print(classification_report(y_test, y_pred))



lr_model = LogisticRegression(random_state=42)

lr_model.fit(X_train, y_train)

y_pred_lr = lr_model.predict(X_test)

# print("Logistic Regression trained successfully!")
# print(y_pred_lr[:10])
# print(y_test[:10])

# print("Accuracy:", accuracy_score(y_test, y_pred_lr))

# print(classification_report(y_test, y_pred_lr))

svm_model = LinearSVC(random_state=42)

svm_model.fit(X_train, y_train)

y_pred_svm = svm_model.predict(X_test)

print("LinearSVC trained successfully!")

print("Accuracy:", accuracy_score(y_test, y_pred_svm))

print(classification_report(y_test, y_pred_svm))

import sklearn
import os

print("Sklearn version:", sklearn.__version__)
print("Saving model to:", os.path.abspath("phishing_model.pkl"))
print("Saving vectorizer to:", os.path.abspath("vectorizer.pkl"))

joblib.dump(svm_model, "phishing_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Model and vectorizer saved successfully!")
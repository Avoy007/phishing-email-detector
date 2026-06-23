import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
df = pd.read_csv("emails.csv")

X = df["text"]
y = df["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression())
])

# Train
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Safe", "Phishing"],
    yticklabels=["Safe", "Phishing"]
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Phishing Email Detection - Confusion Matrix")

plt.show()

# Custom Prediction
print("\n----- Email Checker -----")

email = input("Enter an email message: ")

import re

# URL Detection
urls = re.findall(r'(https?://[^\s]+|www\.[^\s]+)', email)

# Suspicious Keywords
keywords = [
    "verify",
    "login",
    "password",
    "bank",
    "account",
    "urgent",
    "click",
    "security",
    "update"
]

found_keywords = []

for word in keywords:
    if word.lower() in email.lower():
        found_keywords.append(word)

print("\nAnalysis Report")
print("----------------")

print("URLs Found:", len(urls))

if found_keywords:
    print("Suspicious Keywords:", ", ".join(found_keywords))
else:
    print("Suspicious Keywords: None")

prediction = model.predict([email])[0]

if prediction == "phishing":
    print("⚠️ Phishing Email Detected")
else:
    print("✅ Safe Email")
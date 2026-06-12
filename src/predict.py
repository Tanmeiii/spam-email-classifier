import json
import pickle

from preprocess import preprocess

# Load model
model = pickle.load(
    open("models/model.pkl", "rb")
)

vectorizer = pickle.load(
    open("models/vectorizer.pkl", "rb")
)

# Load JSON emails
with open("data/emails.json", "r") as file:
    data = json.load(file)

emails = data["emails"]

print("\n===== SPAM DETECTION RESULTS =====\n")

for email in emails:

    text = email["subject"] + " " + email["body"]

    processed = preprocess(text)

    vector = vectorizer.transform([processed])

    prediction = model.predict(vector)[0]

    label = "SPAM" if prediction == 1 else "NOT SPAM"

    print(f"ID: {email['id']}")
    print(f"Subject: {email['subject']}")
    print(f"Prediction: {label}")
    print("-" * 50)
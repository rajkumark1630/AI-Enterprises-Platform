import random
import pandas as pd
import joblib


from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score


random.seed(42)


ROOT = Path(__file__).resolve().parents[2]


MODEL_PATH = ROOT / "artifacts" / "nlp"
DATA_PATH = ROOT / "data" / "processed"


MODEL_PATH.mkdir(parents=True, exist_ok=True)
DATA_PATH.mkdir(parents=True, exist_ok=True)




# 1. Create meaningful synthetic ticket examples


ticket_templates = {
    "Billing": [
        ("My payment was deducted twice", "Refund", "High", "Negative"),
        ("I need a copy of my invoice", "Information", "Low", "Neutral"),
        ("Please refund my payment", "Refund", "High", "Negative"),
        ("My subscription amount is incorrect", "Complaint", "Medium", "Negative"),
        ("I have a question about my bill", "Information", "Low", "Neutral")
    ],


    "Technical": [
        ("The application keeps crashing", "Technical Help", "High", "Negative"),
        ("My software is not working", "Technical Help", "High", "Negative"),
        ("I need help installing the application", "Technical Help", "Medium", "Neutral"),
        ("The website is very slow", "Complaint", "Medium", "Negative"),
        ("How can I update the software", "Information", "Low", "Neutral")
    ],


    "Account": [
        ("I cannot login to my account", "Technical Help", "High", "Negative"),
        ("Please reset my account password", "Technical Help", "Medium", "Neutral"),
        ("I want to update my profile", "Information", "Low", "Neutral"),
        ("My account has been locked", "Complaint", "High", "Negative"),
        ("I want to change my registered email", "Information", "Low", "Neutral")
    ],


    "Delivery": [
        ("My order delivery is delayed", "Complaint", "High", "Negative"),
        ("Where is my shipment", "Information", "Medium", "Neutral"),
        ("I received a damaged product", "Complaint", "High", "Negative"),
        ("Please check my delivery status", "Information", "Low", "Neutral"),
        ("My order has not arrived", "Complaint", "High", "Negative")
    ]
}


records = []


for category, examples in ticket_templates.items():


    for text, intent, priority, sentiment in examples:


        for i in range(40):


            records.append({
                "ticket_text": text,
                "category": category,
                "intent": intent,
                "priority": priority,
                "sentiment": sentiment
            })


tickets = pd.DataFrame(records)


tickets.to_csv(
    DATA_PATH / "ticket_training_data.csv",
    index=False
)


print("Ticket training data created:", tickets.shape)




# 2. Train four classification models


X = tickets["ticket_text"]


X_train, X_test, indices_train, indices_test = train_test_split(
    X.index,
    X.index,
    test_size=0.2,
    random_state=42,
    stratify=tickets["category"]
)


# Use the same split for every target
X_train_text = tickets.loc[indices_train, "ticket_text"]
X_test_text = tickets.loc[indices_test, "ticket_text"]


targets = [
    "category",
    "intent",
    "priority",
    "sentiment"
]


for target in targets:


    print("\nTraining:", target)


    y_train = tickets.loc[indices_train, target]
    y_test = tickets.loc[indices_test, target]


    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2)
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                random_state=42
            )
        )
    ])


    model.fit(X_train_text, y_train)


    predictions = model.predict(X_test_text)


    accuracy = accuracy_score(
        y_test,
        predictions
    )


    print("Accuracy:", round(accuracy, 3))


    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )


    joblib.dump(
        model,
        MODEL_PATH / f"{target}_model.pkl"
    )


print("\nTICKET NLP TRAINING COMPLETED!")
print("Models saved in artifacts/nlp/")
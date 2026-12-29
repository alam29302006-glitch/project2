import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset (use CEAS_08.csv from Kaggle)
df = pd.read_csv("CEAS_08.csv")

# 2. Keep relevant columns and clean missing values
df["subject"] = df["subject"].fillna("")
df["body"] = df["body"].fillna("")
df["text"] = df["subject"] + " " + df["body"]
df = df[["text", "label"]].dropna()

# Optional: sample 20,000 rows if training is slow on your laptop
if len(df) > 20000:
    df = df.sample(20000, random_state=42)

X = df["text"]
y = df["label"].astype(int)  # 1 = Phishing/Fake, 0 = Real/Legitimate

# 3. Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Build NLP Pipeline (TF-IDF + Logistic Regression)
model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", max_features=5000, ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=1000))
])

# 5. Train
print("Training model...")
model.fit(X_train, y_train)

# 6. Evaluate
preds = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, preds):.4f}")
print(classification_report(y_test, preds))

# 7. Save model
joblib.dump(model, "phishing-model.joblib")
print("Saved phishing-model.joblib successfully!")

import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load Dataset
df = pd.read_csv("data/dataset/resume_dataset.csv")

# Features
X = df["text"]

# Labels
y = df["role"]

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# Train Model
model = LogisticRegression()

model.fit(X_vectorized, y)

# Save Model
joblib.dump(model, "model/model.pkl")
joblib.dump(vectorizer, "model/vectorizer.pkl")

print("✅ Model Trained Successfully!")
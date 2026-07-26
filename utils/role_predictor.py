import joblib

# Load trained model
model = joblib.load("model/model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")


def predict_job_role(skills):

    text = " ".join(skills)

    vector = vectorizer.transform([text])

    prediction = model.predict(vector)

    return prediction[0]
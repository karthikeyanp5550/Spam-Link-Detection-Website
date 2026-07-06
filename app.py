from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Load Dataset
data = pd.read_csv("dataset.csv")

X = data["url"]
y = data["label"]

# Convert text to vectors
vectorizer = CountVectorizer()
X_vector = vectorizer.fit_transform(X)

# Train Model
model = MultinomialNB()
model.fit(X_vector, y)


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    confidence = None

    if request.method == "POST":

        link = request.form["link"]

        # Transform URL
        test = vectorizer.transform([link])

        # Prediction
        prediction = model.predict(test)
        result = prediction[0].upper()

        # Confidence Score
        probability = model.predict_proba(test)
        confidence = round(max(probability[0]) * 100, 2)

    return render_template(
        "index.html",
        result=result,
        confidence=confidence
    )


app = app

if __name__ == "__main__":
    app.run()
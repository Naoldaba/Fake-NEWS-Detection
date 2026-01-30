from flask import Flask, render_template, request, jsonify
import joblib
import re
import string
import pandas as pd
import os

app = Flask(__name__)

# Load the model and the vectorizer
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
model_path = os.path.join(parent_dir, "Model.pkl")
vectorizer_path = os.path.join(parent_dir, "Vectorizer.pkl")

# Load model and vectorizer
Model = joblib.load(model_path)
Vectorizer = joblib.load(vectorizer_path)

@app.route('/')
def index():
    return render_template("index.html")

# Text preprocessing
def wordpre(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', ' ', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text.strip()

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()          
    text = data.get('article', '')

    if not text.strip():
        return jsonify({'prediction': "⚠️ No text provided!"})

    # Preprocess
    clean_text = wordpre(text)

    # Convert to vector (same as model training)
    text_vector = Vectorizer.transform([clean_text])

    prediction = Model.predict(text_vector)[0]

    result = "REAL NEWS" if prediction == 1 else "FAKE NEWS"
    print("prediction", prediction)

    return jsonify({'prediction': result})

if __name__ == "__main__":
    app.run(debug=True)

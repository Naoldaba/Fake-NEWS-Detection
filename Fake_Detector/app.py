from flask import Flask, render_template, request, jsonify
import joblib
import re
import string
import pandas as pd
import os
import nltk
from nltk.corpus import stopwords

app = Flask(__name__)

# Load the model and the vectorizer
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
model_path = os.path.join(parent_dir, "Model.pkl")
vectorizer_path = os.path.join(parent_dir, "Vectorizer.pkl")

stop_words = set(stopwords.words('english'))

# Load model and vectorizer
Model = joblib.load(model_path)
Vectorizer = joblib.load(vectorizer_path)

def wordpre(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub("\\W"," ",text) # remove special chars
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)
    
    return text

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()          
    text = data.get('article', '')

    if not text.strip():
        return jsonify({'prediction': "⚠️ No text provided!"})

    # Preprocess
    preprocessed_text = wordpre(text)
    preprocessed_text = preprocessed_text.lower()
    preprocessed_text = nltk.word_tokenize(preprocessed_text)
    preprocessed_text = [word for word in preprocessed_text if word not in stop_words]

    text_vector = Vectorizer.transform([" ".join(preprocessed_text)])

    prediction = Model.predict(text_vector)

    result = "REAL NEWS" if prediction == 1 else "FAKE NEWS"
    print("prediction", prediction)

    return jsonify({'prediction': result})

if __name__ == "__main__":
    app.run(debug=True)

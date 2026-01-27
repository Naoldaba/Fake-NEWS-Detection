from flask import Flask, render_template, request, jsonify
import joblib
import re
import string
import pandas as pd
import os

app = Flask(__name__)

parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
model_path = os.path.join(parent_dir, "Model.pkl")

Model = joblib.load(model_path)

@app.route('/')
def index():
    return render_template("index.html")

def wordpre(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', ' ', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()          
    text = data.get('article', '')

    text = wordpre(text)
    text = pd.Series([text])

    prediction = Model.predict(text)[0]

    if prediction == 1:
        result = "REAL NEWS"
    else:
        result = "FAKE NEWS"

    return jsonify({'prediction': result})   

if __name__ == "__main__":
    app.run(debug=True)
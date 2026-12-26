import os
import joblib

from model.preprocess import clean_text

model = joblib.load(os.path.join(os.path.dirname(__file__), 'news_model.pkl'))


def inference(data):
    probs = model.predict_proba([clean_text(data)])[0]
    return sorted(zip(model.classes_, probs), key=lambda p: p[1], reverse=True)

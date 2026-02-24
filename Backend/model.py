# model.py
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

class PhishingModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.model = LogisticRegression()

    def train(self, X, y):
        X_vec = self.vectorizer.fit_transform(X)
        self.model.fit(X_vec, y)

    def predict(self, text):
        X_vec = self.vectorizer.transform([text])
        prob = self.model.predict_proba(X_vec)[0][1]
        return prob

    def save(self):
        pickle.dump(self, open("phishing_model.pkl", "wb"))

    @staticmethod
    def load():
        return pickle.load(open("phishing_model.pkl", "rb"))
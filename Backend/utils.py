# utils.py
import re
import tldextract

suspicious_words = ["urgent", "otp", "win", "prize", "click now", "verify"]

def heuristic_score(text):
    score = 0
    for word in suspicious_words:
        if word in text.lower():
            score += 1
    return score


def check_url(url):
    ext = tldextract.extract(url)

    risk = 0

    if not url.startswith("https"):
        risk += 1

    if len(ext.domain) > 20:
        risk += 1

    if any(char.isdigit() for char in ext.domain):
        risk += 1

    return risk
# train.py
from model import PhishingModel

texts = [
    "Your account will be blocked click here now",
    "Win 1 lakh rupees claim prize immediately",
    "Update your bank password urgently",
    "Meeting at 4pm tomorrow",
    "Let's study together tonight",
    "Happy birthday bro"
]

labels = [1,1,1,0,0,0]  # 1 = phishing, 0 = safe

model = PhishingModel()
model.train(texts, labels)
model.save()

print("Model trained and saved!")
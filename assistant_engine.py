import json, os, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "learning_faq.json")
with open(DATA_FILE, encoding="utf-8") as f:
    knowledge = json.load(f)

questions = [item["question"] for item in knowledge]
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(questions)

def get_answer(user_question):
    query = vectorizer.transform([user_question])
    scores = cosine_similarity(query, matrix).flatten()
    best = scores.argmax()
    if scores[best] < 0.12:
        return ("I could not find a close match. Try asking about study planning, "
                "revision, time management, online learning, or exam preparation.")
    return knowledge[best]["answer"]

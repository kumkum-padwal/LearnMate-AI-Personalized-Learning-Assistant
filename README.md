# LearnMate – AI-Based Personalized Learning Assistant
SDG 4: Quality Education

## Run locally
1. Install Python 3.10 or later.
2. Open this folder in VS Code and open Terminal.
3. Run `python -m pip install -r requirements.txt`
4. Run `python app.py`
5. Open the local URL shown in the terminal (normally http://127.0.0.1:5000).

## How it works


A student submits a study-related question through the LearnMate web interface. The Python backend loads stored FAQs from a JSON file and uses Scikit-learn's TF-IDF Vectorizer and Cosine Similarity to compare the submitted question with available FAQ questions. It identifies the most relevant matching question and displays its stored answer. This is an FAQ-based question-matching prototype, not a generative AI chatbot.

## Before submission
- Run the app and test at least two questions.
- Capture genuine screenshots: home page, submitted question, displayed answer.
- Upload this complete folder to Google Drive or GitHub.
- Set access to anyone with the link can view.
- Paste the working share link in your report and assignment submission.

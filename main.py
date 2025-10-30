import nltk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (run once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

class CulinaryQA:
    def __init__(self, context):
        self.context = context
        self.sentences = nltk.sent_tokenize(context)
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = self.vectorizer.fit_transform(self.sentences)

    def answer_question(self, question):
        question_vector = self.vectorizer.transform([question])
        similarity_scores = cosine_similarity(question_vector, self.tfidf_matrix)
        best_sentence_index = similarity_scores.argmax()
        return self.sentences[best_sentence_index]

# Example Usage
context = """
To make a basic tomato sauce, start by sautéing diced onions and garlic in olive oil until softened.
Add crushed tomatoes, tomato paste, and a pinch of sugar.
Simmer for at least 30 minutes, stirring occasionally, until the sauce has thickened.
Season with salt, pepper, and Italian herbs to taste.
This sauce can be used as a base for pasta dishes, pizzas, or other recipes.
For a richer flavor, consider adding a splash of red wine during the simmering process.
"""

qa_system = CulinaryQA(context)

question1 = "How do you make tomato sauce?"
answer1 = qa_system.answer_question(question1)
print(f"Question: {question1}\nAnswer: {answer1}\n")

question2 = "What ingredients are needed for tomato sauce?"
answer2 = qa_system.answer_question(question2)
print(f"Question: {question2}\nAnswer: {answer2}\n")

question3 = "Can I add wine to the sauce?"
answer3 = qa_system.answer_question(question3)
print(f"Question: {question3}\nAnswer: {answer3}")
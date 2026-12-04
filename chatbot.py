
import pandas as pd
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess_text


# Step 1: Load the FAQ dataset
BASE_DIR = Path(__file__).resolve().parent

faqs = pd.read_csv(BASE_DIR / "data" / "faqs.csv")
print("CSV columns:", faqs.columns.tolist())


# Step 2: Prepare original and alternative questions
all_questions = []
faq_indices = []

for index, row in faqs.iterrows():

    # Add the original question
    all_questions.append(row["question"])
    faq_indices.append(index)

    # Add alternative questions
    alternatives = str(row["alternative_questions"])

    for alt_question in alternatives.split(";"):

        if alt_question.strip():
            all_questions.append(alt_question.strip())
            faq_indices.append(index)


# Step 3: Initialize TF-IDF vectorizer
vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(
    [preprocess_text(q) for q in all_questions]
)


# Step 4: Create the response matching function
def get_response(user_question):

    if not user_question.strip():
        return "Please enter a question.", 0.0

    # Preprocess the user's question
    cleaned_question = preprocess_text(user_question)

    # Convert the question into a TF-IDF vector
    question_vector = vectorizer.transform([cleaned_question])

    # Calculate similarity with stored questions
    similarity_scores = cosine_similarity(
        question_vector,
        faq_vectors
    ).flatten()

    # Find the most similar question
    best_question_index = similarity_scores.argmax()

    best_score = similarity_scores[best_question_index]

    # Map the matched question to its original FAQ
    best_match_index = faq_indices[best_question_index]

    # Set a minimum similarity threshold
    threshold = 0.25

    if best_score < threshold:
        return (
            "Sorry, I couldn't find a suitable answer. "
            "Please contact customer support.",
            best_score
        )

    # Return the matching FAQ answer
    answer = faqs.iloc[best_match_index]["answer"]

    return answer, best_score


# Step 5: Test the chatbot
if __name__ == "__main__":

    question = "where is my package?"

    answer, score = get_response(question)

    print("User Question:", question)
    print("Chatbot Answer:", answer)
    print("Similarity Score:", round(float(score), 2))


#  ShopAssist – E-commerce FAQ Chatbot

ShopAssist is an intelligent FAQ chatbot designed to answer common customer queries related to e-commerce services.

It helps users quickly find information about orders, delivery, payments, refunds, returns, accounts, offers, and customer support.

The chatbot uses Natural Language Processing (NLP) and Machine Learning techniques to understand user questions and identify the most relevant answers from a predefined FAQ dataset.

##  Features

- Interactive chatbot interface built with Streamlit.
- Instant responses to frequently asked questions.
- Supports alternative ways of asking the same question.
- Text preprocessing using NLTK.
- TF-IDF vectorization for question representation.
- Cosine similarity for matching user queries with FAQs.
- Handles unknown questions with a fallback response.
- Chat history and clear chat functionality.

## Technologies Used

- Python
- Streamlit
- Natural Language Processing (NLP)
- NLTK
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Project Structure


ECommerce_FAQ_Chatbot/
│
├── data/
│   └── faqs.csv
│
├── preprocess.py
├── chatbot.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

## How It Works

1. The user enters a question through the chatbot interface.
2. The input text is preprocessed by converting it to lowercase, removing unnecessary symbols, tokenizing, and removing stopwords while preserving important negative words.
3. TF-IDF converts the FAQ questions into numerical vectors.
4. Cosine similarity compares the user's question with the stored FAQ questions.
5. The chatbot selects the most similar question and retrieves its corresponding answer.
6. If the similarity score is below the defined threshold, the chatbot provides a fallback response.

## Installation and Setup

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to the project folder


cd ECommerce_FAQ_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies


pip install -r requirements.txt

### 6. Run the application


streamlit run app.py

The application will open in your browser.

##  FAQ Categories

- Orders
- Delivery
- Payments
- Refunds
- Returns
- Account
- Support
- Offers

## Matching Technique

ShopAssist uses TF-IDF (Term Frequency-Inverse Document Frequency) to represent questions numerically and cosine similarity to measure how closely a user's question matches the available FAQ questions.

A similarity threshold determines whether a suitable answer can be returned.

##  Future Improvements

- Integration with a real e-commerce database.
- AI-powered responses using Large Language Models.
- Multilingual customer support.
- Order tracking through live APIs.
- Admin interface to manage FAQs.

## Author

Developed as a Python-based NLP chatbot project.

**ShopAssist – Shopping, made simpler.**

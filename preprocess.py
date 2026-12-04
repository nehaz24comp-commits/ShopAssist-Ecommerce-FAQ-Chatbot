
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize

stop_words = set(stopwords.words("english"))


stop_words = stop_words - {"no", "not", "nor"}

def preprocess_text(text):


    text = text.lower()

    text = re.sub(r"http\S+|www\.\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    
    tokens = wordpunct_tokenize(text)


    cleaned_tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    
    return " ".join(cleaned_tokens)
if __name__ == "__main__":

    sample = "HEY!! How CAN I track MY ORDER???"

    result = preprocess_text(sample)

    print("Original Text:", sample)
    print("Processed Text:", result)
import re
import pandas as pd
import nltk
from nltk.corpus import stopwords

# Ensure NLTK stopwords are downloaded
nltk.download('stopwords', quiet=True)
STOP_WORDS = set(stopwords.words('english'))

def clean_text(text: str) -> str:
    """Cleans and normalizes resume or job description text."""
    if not isinstance(text, str):
        return ""
    
    # Lowercase text
    text = text.lower()
    
    # Remove URL links, email addresses, and non-alphanumeric special characters
    text = re.sub(r'http\S+\s*', ' ', text)
    text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', ' ', text)
    text = re.sub(r'[^a-z0-9\s#\+]', ' ', text)  # Keeps # and + for skills like C++, C#
    
    # Remove excess whitespace and standard stopwords
    words = text.split()
    cleaned_words = [word for word in words if word not in STOP_WORDS]
    
    return " ".join(cleaned_words)
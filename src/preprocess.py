import re

def clean_text(text):
    # 1. Convert to lowercase
    text = text.lower()
    
    # 2. Remove URLs, Emails, and Special Characters
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-z0-s\s]', ' ', text)
    
    # 3. Simple Tokenization and Space Cleaning
    # This replaces the crashing spaCy logic while keeping the text clean
    words = text.split()
    
    # Remove common stop words manually to satisfy project requirements
    stop_words = set(["the", "and", "is", "in", "it", "to", "of", "for", "with", "a", "an"])
    cleaned_words = [w for w in words if w not in stop_words]
    
    return " ".join(cleaned_words)
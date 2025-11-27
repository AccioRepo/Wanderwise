import spacy
nlp = spacy.load("en_core_web_sm")

def parse_preferences(text):
    doc = nlp(text)
    tags = [token.text.lower() for token in doc if token.pos_ in ["NOUN", "PROPN"]]
    return tags
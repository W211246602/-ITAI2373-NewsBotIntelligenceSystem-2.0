import re
try:
    import spacy
    _nlp = spacy.load("en_core_web_sm")
except Exception:
    _nlp = None

class TextPreprocessor:
    def __init__(self, lowercase=True, remove_punct=True):
        self.lowercase = lowercase
        self.remove_punct = remove_punct

    def clean(self, text:str)->str:
        text = text.replace('\n',' ').strip()
        if self.lowercase:
            text = text.lower()
        if self.remove_punct:
            text = re.sub(r'[^\w\s]',' ', text)
        text = re.sub(r'\s+',' ', text)
        return text.strip()

    def tokenize(self, text:str):
        return text.split()

    def lemmatize(self, tokens):
        if _nlp:
            doc = _nlp(' '.join(tokens))
            return [t.lemma_ for t in doc]
        return tokens

    def preprocess(self, text:str):
        c = self.clean(text)
        toks = self.tokenize(c)
        return self.lemmatize(toks)

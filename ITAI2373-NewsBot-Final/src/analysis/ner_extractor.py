try:
    import spacy
    NLP = spacy.load('en_core_web_sm')
except Exception:
    NLP = None
import re
class NERExtractor:
    def extract(self, text:str):
        if NLP:
            doc = NLP(text)
            ents = {}
            for e in doc.ents:
                ents.setdefault(e.label_, []).append(e.text)
            return ents
        return {'MISC': re.findall(r'([A-Z][a-z]+(?:\s[A-Z][a-z]+)*)', text)}

from src.multilingual.translator import Translator
from src.analysis.sentiment_analyzer import SentimentAnalyzer

class CrossLingualAnalyzer:
    def __init__(self):
        self.translator = Translator()
        self.senti = SentimentAnalyzer()

    def compare(self, text_by_lang):
        results = {}
        for lang, text in text_by_lang.items():
            en = text if lang=='en' else self.translator.translate(text, target_lang='en')
            results[lang] = {'sentiment': self.senti.analyze(en), 'length':len(en)}
        return results

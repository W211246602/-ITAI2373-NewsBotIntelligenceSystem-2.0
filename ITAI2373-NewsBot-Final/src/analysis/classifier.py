from src.data_processing.text_preprocessor import TextPreprocessor
from src.analysis.sentiment_analyzer import SentimentAnalyzer
from src.analysis.ner_extractor import NERExtractor
from src.language_models.summarizer import Summarizer

class NewsClassifier:
    def __init__(self):
        self.pre = TextPreprocessor()
        self.senti = SentimentAnalyzer()
        self.ner = NERExtractor()
        self.summarizer = Summarizer()
        self._labels = ['politics','business','technology','health','sports']

    def predict(self, text:str):
        l = len(self.pre.clean(text))
        idx = l % len(self._labels)
        return {'labels':[self._labels[idx]], 'confidence': round(min(0.99, l/1000),2)}

    def get_sentiment(self, text:str):
        return self.senti.analyze(text)

    def extract_entities(self, text:str):
        return self.ner.extract(text)

    def summarize(self, text:str):
        return self.summarizer.summarize(text)

from sklearn.feature_extraction.text import TfidfVectorizer
class TFIDFFeaturizer:
    def __init__(self, max_features=5000, ngram_range=(1,2)):
        self.vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=ngram_range)
    def fit(self, docs):
        self.vectorizer.fit(docs)
    def transform(self, docs):
        return self.vectorizer.transform(docs)

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation, NMF
import numpy as np

class TopicModeler:
    def __init__(self, n_topics=6, method='lda'):
        self.n_topics = n_topics
        self.method = method
        self.vectorizer = CountVectorizer(max_features=2000, stop_words='english')
        self.model = None

    def fit(self, docs):
        X = self.vectorizer.fit_transform(docs)
        if self.method=='lda':
            self.model = LatentDirichletAllocation(n_components=self.n_topics, random_state=0)
            self.model.fit(X)
        else:
            tfidf = TfidfVectorizer(max_features=2000, stop_words='english')
            X2 = tfidf.fit_transform(docs)
            self.vectorizer = tfidf
            self.model = NMF(n_components=self.n_topics, random_state=0)
            self.model.fit(X2)

    def get_article_topics(self, text):
        X = self.vectorizer.transform([text])
        if hasattr(self.model,'transform'):
            dist = self.model.transform(X)[0]
            return {f'topic_{i}': float(dist[i]) for i in range(len(dist))}
        return {}

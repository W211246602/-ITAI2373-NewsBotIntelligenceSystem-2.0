from src.conversation.intent_classifier import IntentClassifier
from src.analysis.classifier import NewsClassifier

class QueryProcessor:
    def __init__(self):
        self.intent = IntentClassifier()
        self.clf = NewsClassifier()

    def process(self, query):
        intents = self.intent.classify(query)
        top = max(intents, key=intents.get)
        if top=='get_summary':
            return {'intent':'get_summary','summary': self.clf.summarize(query)}
        if top=='get_topics':
            return {'intent':'get_topics','topics': self.clf.predict(query)}
        if top=='get_entities':
            return {'intent':'get_entities','entities': self.clf.extract_entities(query)}
        return {'intent':'unknown','response':'Could not parse query.'}

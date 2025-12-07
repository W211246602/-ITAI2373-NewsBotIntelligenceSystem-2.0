INTENTS = {
    'get_summary': ['summarize','summary','tl;dr'],
    'get_topics': ['topic','trending','topics'],
    'get_entities': ['entities','who','what']
}

class IntentClassifier:
    def classify(self, query):
        q = query.lower()
        scores = {}
        for intent, kws in INTENTS.items():
            for kw in kws:
                if kw in q:
                    scores[intent] = scores.get(intent,0)+1
        if not scores:
            return {'unknown':1.0}
        total = sum(scores.values())
        return {k:v/total for k,v in scores.items()}

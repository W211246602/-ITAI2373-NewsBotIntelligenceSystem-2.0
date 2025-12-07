try:
    from nltk.sentiment import SentimentIntensityAnalyzer
    _sia = SentimentIntensityAnalyzer()
except Exception:
    _sia = None

POS = {'good','great','positive','gain','benefit','up','increase','improve'}
NEG = {'bad','negative','loss','decline','down','problem','fall','worse'}

class SentimentAnalyzer:
    def analyze(self, text:str):
        if _sia:
            scores = _sia.polarity_scores(text)
            comp = scores.get('compound',0.0)
            label = 'positive' if comp>=0.05 else ('negative' if comp<=-0.05 else 'neutral')
            return {'label':label, 'score':comp}
        words = set(text.lower().split())
        pos = len(words & POS)
        neg = len(words & NEG)
        score = (pos-neg)/max(1,pos+neg)
        label = 'neutral'
        if score>0.1: label='positive'
        if score<-0.1: label='negative'
        return {'label':label, 'score':round(score,3)}

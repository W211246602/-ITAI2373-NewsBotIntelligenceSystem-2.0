try:
    from transformers import pipeline
    _summ = pipeline('summarization')
except Exception:
    _summ = None

class Summarizer:
    def summarize(self, text:str, max_length=120):
        if _summ:
            out = _summ(text, max_length=max_length, min_length=30, do_sample=False)
            return out[0]['summary_text']
        sents = [s.strip() for s in text.split('.') if s.strip()]
        return '. '.join(sents[:3]) + ('.' if sents else '')

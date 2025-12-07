from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0
class LanguageDetector:
    def detect(self, text):
        try:
            return detect(text)
        except Exception:
            return 'unknown'

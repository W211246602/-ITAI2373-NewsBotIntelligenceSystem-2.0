class DataValidator:
    def __init__(self, min_length=50):
        self.min_length = min_length
    def validate(self, article):
        errors = []
        if not isinstance(article, dict):
            errors.append('article must be dict')
        if not article.get('text'):
            errors.append('missing text')
        else:
            if len(article.get('text', '')) < self.min_length:
                errors.append('text too short')
        return {'valid': len(errors)==0, 'errors': errors}

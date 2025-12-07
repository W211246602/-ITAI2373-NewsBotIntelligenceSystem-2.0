from src.analysis.classifier import NewsClassifier
def test_predict_returns_label():
    clf = NewsClassifier()
    res = clf.predict('Stocks rise as markets rally.')
    assert 'labels' in res

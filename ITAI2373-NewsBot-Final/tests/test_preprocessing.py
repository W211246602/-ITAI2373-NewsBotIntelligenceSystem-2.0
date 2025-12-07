from src.data_processing.text_preprocessor import TextPreprocessor
def test_preprocess_basic():
    tp = TextPreprocessor()
    toks = tp.preprocess('This is a Test. Hello World!')
    assert isinstance(toks, list)

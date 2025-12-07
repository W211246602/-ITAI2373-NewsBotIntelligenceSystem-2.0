from flask import Flask, request, jsonify
from src.analysis.classifier import NewsClassifier
from src.analysis.topic_modeler import TopicModeler
from src.conversation.query_processor import QueryProcessor
from config.settings import DEBUG

app = Flask(__name__)
classifier = NewsClassifier()
topic_modeler = TopicModeler(n_topics=8)
query_processor = QueryProcessor()

@app.route('/')
def index():
    return jsonify({'service':'NewsBot Intelligence System 2.0','status':'ok'})

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json or {}
    text = data.get('text','')
    if not text:
        return jsonify({'error':'No text provided'}),400
    return jsonify({
        'classification': classifier.predict(text),
        'sentiment': classifier.get_sentiment(text),
        'entities': classifier.extract_entities(text),
        'topics': topic_modeler.get_article_topics(text),
        'summary': classifier.summarize(text)
    })

@app.route('/query', methods=['POST'])
def query():
    data = request.json or {}
    q = data.get('query','')
    if not q:
        return jsonify({'error':'No query provided'}),400
    return jsonify({'response': query_processor.process(q)})

if __name__ == '__main__':
    app.run(debug=DEBUG, port=5000)

from sklearn.metrics import accuracy_score, f1_score
def safe_accuracy(y_true,y_pred):
    try:
        return accuracy_score(y_true,y_pred)
    except Exception:
        return 0.0
def safe_f1(y_true,y_pred):
    try:
        return f1_score(y_true,y_pred, average='macro')
    except Exception:
        return 0.0

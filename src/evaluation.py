from sklearn.metrics import precision_score, recall_score

def evaluate_ir(true_tags, predicted_tags):
    true_binary = [1 if tag in true_tags else 0 for tag in predicted_tags]
    predicted_binary = [1] * len(predicted_tags)
    precision = precision_score(true_binary, predicted_binary, zero_division=0)
    recall = recall_score(true_binary, predicted_binary, zero_division=0)
    return precision, recall
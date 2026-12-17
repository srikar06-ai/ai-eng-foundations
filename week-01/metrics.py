results = [
    {"id": 1, "actual": 1, "pred": 1},
    {"id": 2, "actual": 0, "pred": 1},
    {"id": 3, "actual": 1, "pred": 0},
    {"id": 4, "actual": 0, "pred": 0},
]
def get_confusion_counts(results):
    if not results:
        return 0
    tp=0
    tn=0
    fp=0
    fn=0
    for row in results:
        if row['actual']==1 and row['pred']==1:
            tp+=1
        elif row['actual']==0 and row['pred']==0:
            tn+=1
        elif row['actual']==0 and row['pred']==1:
            fp+=1
        elif row['actual']==1 and row['pred']==0:
            fn+=1
        else:
            return -1
    return {
        'tp':tp,
        'tn':tn,
        'fp':fp,
        'fn':fn
    }

def get_metrics(counts):
    tp = counts["tp"]
    fp = counts["fp"]
    fn = counts["fn"]

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}



def get_accuracy(results):
    c=0
    for i in range(len(results)):
        if results[i]['actual']==results[i]['pred']:
            c+=1
    return c/len(results)

probs = [
    {"id": 1, "actual": 1, "score": 0.91},
    {"id": 2, "actual": 0, "score": 0.62},
    {"id": 3, "actual": 1, "score": 0.41},
    {"id": 4, "actual": 0, "score": 0.25},
    {"id": 5, "actual": 1, "score": 0.35},
    {"id": 6, "actual": 0, "score": 0.12},
]
def apply_threshold(probs,threshold=0.5):
    p=[]
    for row in probs:
        p.append({'id':row['id'], 'actual':row['actual'], 'pred':1 if row['score']>=threshold else 0})
    return p
for t in [0.5, 0.3]:
    preds = apply_threshold(probs, threshold=t)
    counts = get_confusion_counts(preds)
    metrics = get_metrics(counts)
    print(f"Threshold {t} -> Counts: {counts} | Metrics: {metrics}")
"""Student module (TODOs 3-5): filters detections by confidence, counts categories, and builds a CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    return [p for p in predictions if p["confidence"] >= threshold]


def count_labels(predictions):
    counts = {}
    for p in predictions:
        label = p["label"]
        counts[label] = counts.get(label, 0) + 1
    return counts


def inventory_csv(counts):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])
    for category, count in counts.items():
        writer.writerow([category, count])
    return output.getvalue()

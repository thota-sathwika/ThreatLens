import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "dataset" / "threatlens.jsonl"
MODEL_PATH = ROOT / "models" / "threatlens_nb.json"


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def fit_model(records):
    class_counts = Counter()
    word_counts = defaultdict(Counter)
    vocabulary = set()

    for record in records:
        category = record["output"]["category"]
        words = tokenize(record["input"])

        class_counts[category] += 1
        word_counts[category].update(words)
        vocabulary.update(words)

    return {
        "class_counts": dict(class_counts),
        "word_counts": {
            category: dict(counts)
            for category, counts in word_counts.items()
        },
        "vocabulary": sorted(vocabulary),
        "total_records": len(records),
    }


def predict_category(text, model):
    words = tokenize(text)
    classes = model["class_counts"]
    vocabulary = model["vocabulary"]
    vocabulary_size = max(len(vocabulary), 1)
    total_records = model["total_records"]

    scores = {}

    for category, count in classes.items():
        score = math.log(count / total_records)
        counts = model["word_counts"][category]
        total_words = sum(counts.values())

        for word in words:
            word_count = counts.get(word, 0)
            probability = (word_count + 1) / (
                total_words + vocabulary_size
            )
            score += math.log(probability)

        scores[category] = score

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    best_category, best_score = ranked[0]

    # Avoid presenting a weak prediction as a confirmed classification.
    if len(ranked) > 1 and best_score - ranked[1][1] < 0.5:
        return "ambiguous"

    return best_category


def load_dataset():
    records = []

    with DATASET.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def evaluate(records):
    correct = 0
    results = []

    # Leave-one-out evaluation: each record is tested outside its own
    # training set. This is still preliminary for a small synthetic dataset.
    for index, record in enumerate(records):
        training_records = records[:index] + records[index + 1:]
        model = fit_model(training_records)

        actual = record["output"]["category"]
        predicted = predict_category(record["input"], model)

        results.append((actual, predicted))
        correct += actual == predicted

    accuracy = correct / len(records) if records else 0

    categories = sorted({actual for actual, _ in results})
    lines = [
        "THREATLENS MODEL EVALUATION",
        "Method: Leave-one-out cross-validation",
        f"Records: {len(records)}",
        f"Accuracy: {accuracy:.2%}",
        "",
        "Per-category metrics:"
    ]

    f1_values = []

    for category in categories:
        tp = sum(a == category and p == category for a, p in results)
        fp = sum(a != category and p == category for a, p in results)
        fn = sum(a == category and p != category for a, p in results)

        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0
        f1 = (
            2 * precision * recall / (precision + recall)
            if precision + recall else 0
        )
        f1_values.append(f1)

        lines.append(
            f"{category}: precision={precision:.2f}, "
            f"recall={recall:.2f}, F1={f1:.2f}"
        )

    macro_f1 = sum(f1_values) / len(f1_values) if f1_values else 0
    lines.extend(["", f"Macro F1: {macro_f1:.2f}"])

    return "\n".join(lines)


def main():
    records = load_dataset()

    if len(records) < 2:
        raise ValueError("At least two dataset records are required.")

    evaluation = evaluate(records)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    model = fit_model(records)

    with MODEL_PATH.open("w", encoding="utf-8") as file:
        json.dump(model, file, indent=2)

    results_path = ROOT / "evaluation" / "results.txt"
    results_path.parent.mkdir(parents=True, exist_ok=True)
    results_path.write_text(evaluation, encoding="utf-8")

    print(evaluation)
    print(f"\nModel saved: {MODEL_PATH}")
    print(f"Evaluation saved: {results_path}")


if __name__ == "__main__":
    main()


_MODEL_CACHE = None


def predict_incident(text):
    """Load the trained model and predict an incident category."""
    global _MODEL_CACHE

    if _MODEL_CACHE is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. Run python scripts/train_model.py first."
            )

        with MODEL_PATH.open("r", encoding="utf-8") as file:
            _MODEL_CACHE = json.load(file)

    return predict_category(text, _MODEL_CACHE)

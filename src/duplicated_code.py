"""Exemple de duplication volontaire pour le TP."""


def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["is_empty"] = result["count"] == 0
    result["label"] = f"{result['count']} ventes, total {result['total']}"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["is_empty"] = result["count"] == 0
    result["label"] = f"{result['count']} achats, total {result['total']}"
    return result

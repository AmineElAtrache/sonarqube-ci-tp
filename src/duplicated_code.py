"""Résumés de ventes et d'achats (version refactorisée, sans duplication)."""


def _summarize(values, unit):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values) if values else 0
    result["maximum"] = max(values) if values else 0
    result["range"] = result["maximum"] - result["minimum"]
    result["is_empty"] = result["count"] == 0
    result["label"] = f"{result['count']} {unit}, total {result['total']}"
    return result


def summarize_sales(sales):
    return _summarize(sales, "ventes")


def summarize_purchases(purchases):
    return _summarize(purchases, "achats")

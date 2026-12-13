from src.duplicated_code import summarize_purchases, summarize_sales


def test_summarize_sales():
    result = summarize_sales([10, 20, 30])
    assert result["count"] == 3
    assert result["total"] == 60
    assert result["average"] == 20
    assert result["minimum"] == 10
    assert result["maximum"] == 30
    assert result["range"] == 20
    assert result["is_empty"] is False
    assert "ventes" in result["label"]


def test_summarize_purchases_empty():
    result = summarize_purchases([])
    assert result["count"] == 0
    assert result["total"] == 0
    assert result["average"] == 0
    assert result["is_empty"] is True
    assert "achats" in result["label"]

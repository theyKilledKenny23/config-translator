"""Тесты модуля src.emitter."""

from src.emitter import to_yaml


def test_single_array():
    """Один массив."""
    data = [{"name": "point", "value": [1.0, 2.0, 3.0]}]
    result = to_yaml(data)
    assert "- 1.0" in result
    assert "- 2.0" in result
    assert "- 3.0" in result


def test_multiple_arrays():
    """Несколько массивов."""
    data = [
        {"name": "frustum", "value": [0.1, 1000.0, 60.0]},
        {"name": "resolution", "value": [1920.0, 1080.0]},
    ]
    result = to_yaml(data)
    assert "- 0.1" in result
    assert "- 1000.0" in result
    assert "- 60.0" in result
    assert "- 1920.0" in result
    assert "- 1080.0" in result


def test_mixed_values():
    """Смешанные значения: числа и массивы."""
    data = [
        {"name": "width", "value": 1920.0},
        {"name": "height", "value": 1080.0},
        {"name": "resolution", "value": [1920.0, 1080.0]},
    ]
    result = to_yaml(data)
    assert "- 1920.0" in result
    assert "- 1080.0" in result
    # Числовые значения не попадают в вывод
    assert "width:" not in result
    assert "height:" not in result


def test_empty_data():
    """Пустой список объявлений."""
    result = to_yaml([])
    assert result == "[]\n"
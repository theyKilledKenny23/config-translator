"""Сериализация AST в формат YAML."""

import yaml

KEY_NAME = "name"
KEY_VALUE = "value"


def to_yaml(data):
    """Преобразует список объявлений в YAML-список."""
    result = []
    for item in data:
        if KEY_NAME in item:
            result.append({item[KEY_NAME]: item[KEY_VALUE]})
        else:
            result.append(item[KEY_VALUE])
    return yaml.dump(result, default_flow_style=False, allow_unicode=True)
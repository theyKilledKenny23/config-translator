"""Сериализация AST в формат YAML."""

import yaml

KEY_NAME = "name"
KEY_VALUE = "value"


def to_yaml(data):
    """Преобразует список объявлений в YAML-список массивов."""
    flat_list = []
    for item in data:
        if isinstance(item[KEY_VALUE], list):
            flat_list.extend(item[KEY_VALUE])
    return yaml.dump(flat_list, default_flow_style=False, allow_unicode=True)
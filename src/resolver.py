"""Модуль разрешения ссылок на константы в AST."""

REF_MARKER = "ref"
KEY_NAME = "name"
KEY_VALUE = "value"
_RESOLVING = object()


def _resolve_value(value, env, visited):
    """Рекурсивно разрешает значения, подставляя ссылки."""
    if isinstance(value, list):
        return [_resolve_value(v, env, visited) for v in value]

    if isinstance(value, tuple) and value[0] == REF_MARKER:
        name = value[1]
        if name in visited:
            raise ValueError(f"Циклическая ссылка: {name}")
        if name not in env:
            raise ValueError(f"Неопределённая константа: {name}")
        if env[name] is _RESOLVING:
            raise ValueError(f"Циклическая ссылка: {name}")
        return _resolve_value(env[name], env, visited | {name})

    return value


def resolve(ast):
    """Разрешает все ссылки в AST и возвращает список словарей."""
    env = {}
    for decl in ast:
        if decl[0] == "var":
            env[decl[1]] = _RESOLVING

    result = []
    for decl in ast:
        if decl[0] == "var":
            name = decl[1]
            resolved_val = _resolve_value(decl[2], env, set())
            env[name] = resolved_val
            result.append({KEY_NAME: name, KEY_VALUE: resolved_val})
        elif decl[0] == "value":
            resolved_val = _resolve_value(decl[1], env, set())
            result.append({KEY_VALUE: resolved_val})

    return result
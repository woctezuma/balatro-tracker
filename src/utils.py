def order_dict(dictionary: dict) -> dict:
    # Reference: https://stackoverflow.com/a/47882384/376454
    return {
        k: order_dict(v) if isinstance(v, dict) else v
        for k, v in sorted(dictionary.items())
    }


def flatten(data: dict | list, prefix: str = "") -> dict:
    flat = {}
    if isinstance(data, dict):
        for key, value in data.items():
            name = f"{prefix}.{key}" if prefix else str(key)
            flat.update(flatten(value, name))
    elif isinstance(data, list):
        for i, value in enumerate(data):
            flat.update(flatten(value, f"{prefix}[{i}]"))
    else:
        flat[prefix] = data
    return flat

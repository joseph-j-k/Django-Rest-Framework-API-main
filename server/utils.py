def flatten_dict(data, parent_key="", sep="_"):
    """Flatten nested dicts/lists into a single-level dict."""
    items = {}
    if isinstance(data, list):
        return [flatten_dict(i, parent_key, sep) for i in data]
    if not isinstance(data, dict):
        return data
    for k, v in data.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, new_key, sep))
        elif isinstance(v, list):
            items[new_key] = flatten_dict(v, "", sep)
        else:
            items[new_key] = v
    return items
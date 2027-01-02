"""Compare JSON documents using JSON Pointer paths."""
import json
import math

__version__ = "0.1.0"


def load_json(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"Duplicate key: {key}")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"Invalid JSON number: {value}")

    def finite_float(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"Number outside supported range: {value}")
        return number

    with open(path, encoding="utf-8-sig") as stream:
        return json.load(stream, object_pairs_hook=pairs, parse_constant=invalid, parse_float=finite_float)


def escape(part):
    return str(part).replace("~", "~0").replace("/", "~1")


def diff(before, after, path=""):
    """Return descriptive changes. Array indices refer to the original positions."""
    changes = []

    def walk(a, b, p):
        if type(a) is not type(b):
            changes.append({"op": "replace", "path": p, "value": b})
        elif isinstance(a, dict):
            for key in sorted(a.keys() | b.keys()):
                child = p + "/" + escape(key)
                if key not in b:
                    changes.append({"op": "remove", "path": child})
                elif key not in a:
                    changes.append({"op": "add", "path": child, "value": b[key]})
                else:
                    walk(a[key], b[key], child)
        elif isinstance(a, list):
            for i in range(min(len(a), len(b))):
                walk(a[i], b[i], p + "/" + str(i))
            for i in range(len(a) - 1, len(b) - 1, -1):
                changes.append({"op": "remove", "path": p + "/" + str(i)})
            for i in range(len(a), len(b)):
                changes.append({"op": "add", "path": p + "/" + str(i), "value": b[i]})
        elif a != b:
            changes.append({"op": "replace", "path": p, "value": b})

    walk(before, after, path)
    return changes

"""Score recorded responses against the Spanish development set. Python 3.12."""

import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import re

BASE = Path(__file__).parent


def salida_utf8():
    """Mantén UTF-8 al guardar o canalizar resultados en Windows."""
    import sys
    if not sys.stdout.isatty() and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Clave duplicada: {key}")
        result[key] = value
    return result


def decode(text):
    def invalid(value):
        raise ValueError(f"Constante JSON inválida: {value}")

    def finite(value):
        number = float(value)
        if not math.isfinite(number):
            invalid(value)
        return number

    return json.loads(text, object_pairs_hook=unique_keys, parse_constant=invalid,
                      parse_float=finite)


def load_study():
    prompt = (BASE / "prompt.txt").read_text(encoding="utf-8").strip()
    groups = decode(prompt.split("\n\n", 1)[1])
    expected = decode((BASE / "referencias.json").read_text(encoding="utf-8"))
    ids = [key for group in groups.values() for key in group]
    if len(set(ids)) != len(ids) or set(ids) != set(expected):
        raise ValueError("Revisar los identificadores del cuestionario y la referencia.")
    for key in groups["pedidos"]:
        validate_reference(key, expected[key])
    return groups, expected, sha256(prompt.encode()).hexdigest()


def baseline(text):
    """Match only a direct order in a narrow, explicit grammar."""
    match = re.fullmatch(
        r"(?:Mándame|Envíame|Confirmo|Confirma|Solicito) ([1-9]\d*) cajas? de "
        r"([A-Z]\d+) a (\d+)(?:,(\d{2}))? (?:€|euros) (?:la caja|por caja|cada una)\.?",
        text,
    )
    if not match:
        return [None, None, None, "revisar"]
    quantity, product, euros, cents = match.groups()
    price = int(euros) * 100 + int(cents or 0)
    return [product, int(quantity), price or None, "aceptar" if price else "revisar"]


def valid_order(value):
    if not isinstance(value, list) or len(value) != 4:
        return False
    product, quantity, price, action = value
    return (
        (product is None or isinstance(product, str) and bool(product.strip()))
        and all(n is None or type(n) is int and 0 < n < 2**53 for n in (quantity, price))
        and action in ("aceptar", "revisar")
    )


def validate_reference(key, target):
    """Una referencia aceptada exige los tres datos. La salida se puntúa aparte."""
    if not valid_order(target) or (target[3] == "aceptar" and None in target[:3]):
        raise ValueError(f"{key}: referencia de pedido inválida o aceptación incompleta.")


def orders(answers, expected):
    counts = dict(correctas=0, criticas=0, revisiones=0, evitables=0, invalidas=0)
    fields = [0, 0, 0]
    errors = []
    eligible = 0
    for key, target in expected.items():
        validate_reference(key, target)
        value = answers[key]
        eligible += target[3] == "aceptar"
        valid = valid_order(value)
        if valid:
            for i in range(3):
                fields[i] += value[i] == target[i]
        if valid and value[3] == "aceptar":
            counts["correctas" if value == target else "criticas"] += 1
        else:
            counts["revisiones"] += 1
            counts["invalidas"] += not valid
            counts["evitables"] += target[3] == "aceptar"
        if not valid or value != target:
            errors.append(key)
    approved = counts["correctas"] + counts["criticas"]
    return dict(**counts, total=len(expected), elegibles=eligible,
                riesgo=counts["criticas"] / approved if approved else None,
                campos=fields, diferencias=errors)


def compare(groups, expected, runs):
    results = {}
    for name, answers in runs.items():
        if not isinstance(answers, dict) or set(answers) != set(expected):
            raise ValueError(f"{name}: serie incompleta o con identificadores desconocidos.")
        general = {}
        for task, questions in groups.items():
            if task == "pedidos":
                continue
            errors = []
            for key in questions:
                value, target = answers[key], expected[key]
                if isinstance(value, str) and isinstance(target, str):
                    value, target = value.strip().casefold(), target.casefold()
                if type(value) is not type(target) or value != target:
                    errors.append(key)
            general[task] = {"aciertos": len(questions) - len(errors),
                             "total": len(questions), "diferencias": errors}
        results[name] = {"tareas": general}
        if "pedidos" in groups:
            targets = {k: expected[k] for k in groups["pedidos"]}
            results[name]["pedidos"] = orders(answers, targets)
    return results


def leaders(scores):
    if not scores:
        return []
    best = max(scores.values())
    return [name for name, score in scores.items() if score == best]


def load_runs(paths, groups, fingerprint):
    if not paths:
        raise ValueError("Faltan series.")
    runs = {}
    metadata = {}
    for path in paths:
        data = decode(path.read_text(encoding="utf-8-sig"))
        if data["prompt_sha256"] != fingerprint:
            raise ValueError(f"{path.name}: el cuestionario no coincide con la serie.")
        name = data["nombre"]
        if isinstance(name, str):
            name = name.strip()
        if not isinstance(name, str) or not name or name in runs or name == "Regla":
            raise ValueError(f"{path.name}: nombre vacío, reservado o duplicado.")
        answers = data["respuestas"]
        grouped = isinstance(answers, dict) and set(answers) == set(groups)
        if grouped:
            flat = {}
            for task, ids in groups.items():
                section = answers[task]
                if not isinstance(section, dict) or set(section) != set(ids):
                    raise ValueError(f"{name}: grupo incompleto o desconocido.")
                flat.update(section)
            answers = flat
        runs[name] = answers
        metadata[name] = {"formato": "agrupado" if grouped else "plano"}
        for field in ("coste_usd", "duracion_ms", "tokens"):
            value = data.get(field)
            if value is not None and (type(value) not in (int, float)
                                      or value < 0
                                      or field == "tokens" and type(value) is not int):
                raise ValueError(f"Medición inválida: {field}")
            metadata[name][field] = value
    return runs, metadata


def evaluate(paths):
    groups, expected, fingerprint = load_study()
    runs, metadata = load_runs(paths, groups, fingerprint)
    results = compare(groups, expected, runs)
    for name in results:
        results[name].update(metadata[name])
    order_scores = {name: result["pedidos"] for name, result in results.items()}
    messages = groups["pedidos"]
    order_scores["Regla"] = orders({k: baseline(v) for k, v in messages.items()},
                                   {k: expected[k] for k in messages})
    first = next(iter(results.values()))
    winners = {task: leaders({name: row["tareas"][task]["aciertos"]
                              for name, row in results.items()})
               for task in first["tareas"]}
    winners["pedidos"] = leaders({name: s["correctas"] for name, s in order_scores.items()
                                  if s["criticas"] == 0 and s["correctas"] > 0})
    return {"series": results, "regla": order_scores["Regla"], "mejor_muestra": winners}


def report(summary):
    for name, row in summary["series"].items():
        print(f"\n{name} · formato {row['formato']}")
        for field in ("coste_usd", "duracion_ms", "tokens"):
            if row[field] is not None:
                print(f"  {field}: {row[field]}")
        for task, item in row["tareas"].items():
            print(f"  {task}: {item['aciertos']}/{item['total']}")
    print("\nParse or Pause · pedidos")
    all_orders = {k: v["pedidos"] for k, v in summary["series"].items()}
    all_orders["Regla"] = summary["regla"]
    for name, s in all_orders.items():
        approved = s["correctas"] + s["criticas"]
        risk = f"{s['criticas']}/{approved}" if approved else "indefinido"
        print(f"  {name}: automatización correcta {s['correctas']}/{s['total']}, "
              f"errores entre aprobados {risk}, revisión {s['revisiones']}/{s['total']}")
    print("\nMejor resultado observado por tarea · piloto de desarrollo")
    for task, names in summary["mejor_muestra"].items():
        print(f"  {task}: {', '.join(names) or 'mantener revisión humana'}")


if __name__ == "__main__":
    salida_utf8()

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("series", nargs="*", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        summary = evaluate(args.series or sorted((BASE / "runs").glob("*.json")))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        report(summary)

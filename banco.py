"""Evaluación por parejas de casos y validación de una reserva externa."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from lab import BASE, baseline, compare, decode, orders, valid_order

DEV = BASE / "banco"
INSTRUCTIONS = (
    "Resuelve cada caso de forma independiente, sin herramientas ni búsquedas. "
    "Usa Python 3.12 y SQLite como referencia semántica. "
    "Devuelve únicamente un objeto JSON plano con una clave por ID. "
    "Para razonamiento, datos y Python devuelve solo el resultado entero de cada caso. "
    "Cada fragmento de Python pregunta qué entero imprime."
)
ORDER_RULES = (
    " Para pedidos, devuelve [producto, cajas, precio_caja_centimos, accion]. "
    "Código en mayúsculas, cantidad y precio unitario actual explícito en enteros positivos. "
    "Usa null para datos ausentes, contradictorios o pendientes. Conserva los demás. "
    "Respeta las correcciones explícitas. No deduzcas precios unitarios a partir de totales "
    "ni uses precios históricos, rangos o estimaciones. Usa \"aceptar\" solo en pedidos "
    "firmes con los tres campos inequívocos. Ante consultas, condiciones pendientes o "
    "dudas sobre esos campos, usa \"revisar\"."
)


def read(path):
    value = decode(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name}: se esperaba un objeto JSON.")
    return value


def load_bank(reserve=None):
    folder = reserve or DEV
    groups = read(folder / "preguntas.json")
    targets = read(folder / "referencias.json")
    pairs = {} if reserve else read(folder / "pares.json")
    required = {"razonamiento", "datos", "python"}
    if reserve:
        required.add("pedidos")
    if set(groups) != required:
        raise ValueError("Áreas incorrectas.")
    ids = set()
    for task, questions in groups.items():
        if not isinstance(questions, dict) or len(questions) != (6 if reserve else 12):
            raise ValueError(f"Número de casos incorrecto en {task}.")
        for key, question in questions.items():
            answer = targets.get(key)
            valid = valid_order(answer) if task == "pedidos" else type(answer) is int
            if key in ids or not valid or not isinstance(question, str) or not question.strip():
                raise ValueError(f"Revisar el caso {key}.")
            ids.add(key)
    if ids != set(targets):
        raise ValueError("Las referencias no coinciden con los casos.")
    if not reserve:
        seen = set()
        for pair in pairs.values():
            if (not isinstance(pair, list) or len(pair) != 2 or pair[0] == pair[1]
                    or seen.intersection(pair)
                    or not any(set(pair) <= set(group) for group in groups.values())):
                raise ValueError("Pareja incorrecta o repetida.")
            seen.update(pair)
        if seen != ids:
            raise ValueError("Cada caso debe participar en una sola pareja.")
    return groups, targets, pairs


def forms(groups, pairs):
    if not pairs:
        return {"F": INSTRUCTIONS + ORDER_RULES + "\n\n" +
                json.dumps(groups, ensure_ascii=False, indent=2)}
    result = {}
    for index, label in enumerate(("A", "B")):
        selected = {pair[(index + i) % 2] for i, pair in enumerate(pairs.values())}
        questions = {task: {k: group[k] for k in sorted(group) if k in selected}
                     for task, group in groups.items()}
        result[label] = INSTRUCTIONS + "\n\n" + json.dumps(questions, ensure_ascii=False, indent=2)
    return result


def fingerprint(prompts):
    canonical = json.dumps(prompts, sort_keys=True, ensure_ascii=False)
    return sha256(canonical.encode()).hexdigest()


def read_run(folder, prompts):
    metadata = read(folder / "ficha.json")
    if metadata.get("cuestionario") != fingerprint(prompts):
        raise ValueError(f"{folder.name}: la huella del cuestionario no coincide.")
    answers = {}
    for label, prompt in prompts.items():
        block = read(folder / f"{label}.json")
        questions = decode(prompt.split("\n\n", 1)[1])
        ids = {k for group in questions.values() for k in group}
        if set(block) != ids:
            raise ValueError(f"{folder.name}/{label}: faltan respuestas o hay IDs inesperados.")
        answers.update(block)
    return answers


def score(bank, runs):
    groups, expected, pairs = bank
    result = compare(groups, expected, runs)
    for row in result.values():
        for task, details in row["tareas"].items():
            if pairs:
                errors = set(details["diferencias"])
                relevant = [p for p in pairs.values() if p[0] in groups[task]]
                details["pares_completos"] = sum(not errors.intersection(p) for p in relevant)
                details["pares"] = len(relevant)
    if "pedidos" in groups:
        messages = groups["pedidos"]
        result["Regla"] = {"pedidos": orders(
            {k: baseline(v) for k, v in messages.items()}, {k: expected[k] for k in messages})}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reserva", type=Path, help="Carpeta externa del conjunto final")
    parser.add_argument("--formulario", choices=["A", "B", "F"])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("series", type=Path, nargs="*")
    args = parser.parse_args()
    bank = load_bank(args.reserva)
    prompts = forms(bank[0], bank[2])
    if args.formulario:
        if args.formulario not in prompts or args.series:
            parser.error("Use A/B en desarrollo o F en la reserva, sin series.")
        print(prompts[args.formulario])
        return
    if not args.series:
        print("Huella del cuestionario:", fingerprint(prompts))
        print("Formularios:", ", ".join(prompts))
        return
    runs = {}
    for folder in args.series:
        if folder.name in runs or folder.name == "Regla":
            parser.error("Nombre de serie duplicado o reservado.")
        runs[folder.name] = read_run(folder, prompts)
    results = score(bank, runs)
    if args.json:
        print(json.dumps(results, indent=2))
        return
    for name, row in results.items():
        print(name)
        for task, stats in row.get("tareas", {}).items():
            line = f"  {task}: {stats['aciertos']}/{stats['total']}"
            if "pares" in stats:
                line += f" | parejas completas: {stats['pares_completos']}/{stats['pares']}"
            print(line)
        if "pedidos" in row:
            s = row["pedidos"]
            print(f"  pedidos: {s['correctas']} aprobaciones correctas, "
                  f"{s['criticas']} incorrectas, {s['revisiones']} revisiones")


if __name__ == "__main__":
    from lab import salida_utf8
    salida_utf8()

    try:
        main()
    except (OSError, ValueError, TypeError) as error:
        raise SystemExit(str(error)) from error

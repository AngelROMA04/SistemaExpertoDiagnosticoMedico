# motor_prolog.py
import subprocess
import os
import re

BASE_DIR = os.path.dirname(__file__)

# Archivo principal de lógica Prolog
LOGIC_FILE = os.path.join(BASE_DIR, "diagnostico.pl")

def _normalizar_atom(cadena: str) -> str:
    """
    Pasa texto libre a un átomo Prolog seguro:
    - 'Dolor de cabeza'              -> dolor_de_cabeza
    - 'Fiebre > 38 °C'               -> fiebre_38_c
    - 'Saturación de O2 baja (< 94 %)' -> saturacion_de_o2_baja_94
    """
    s = cadena.strip().lower()
    # Quitar acentos
    reemplazos = (
        ("á", "a"),
        ("é", "e"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
        ("ü", "u"),
        ("ñ", "n"),
    )
    for orig, repl in reemplazos:
        s = s.replace(orig, repl)

    import re
    # Dejar solo letras, números y espacios
    s = re.sub(r"[^a-z0-9 ]", "", s)
    # Reemplazar espacios por guión bajo
    s = re.sub(r"\s+", "_", s)
    # Quitar guiones bajos al inicio/fin
    s = s.strip("_")
    return s

def _construir_goal_prolog(sintomas_atoms):
    """
    Construye el goal para SWI-Prolog:
    assertz(sintoma_paciente(rinorrea)), assertz(...), main, halt.
    """
    if not sintomas_atoms:
        # Si no hay síntomas, simplemente no hay resultados.
        return "halt"

    hechos = ",".join(
        f"assertz(sintoma_paciente({atom}))"
        for atom in sintomas_atoms
    )
    goal = f"{hechos},main,halt"
    return goal

def _construir_goal_prolog_sintomas_signos(sintomas_atoms, signos_atoms):
    """
    Construye el goal para SWI-Prolog:
    assertz(sintoma_paciente(...)), assertz(signo_paciente(...)), main, halt.
    """
    partes = []

    if sintomas_atoms:
        hechos_s = ",".join(
            f"assertz(sintoma_paciente({atom}))"
            for atom in sintomas_atoms
        )
        partes.append(hechos_s)

    if signos_atoms:
        hechos_g = ",".join(
            f"assertz(signo_paciente({atom}))"
            for atom in signos_atoms
        )
        partes.append(hechos_g)

    if not partes:
        return "halt"

    partes.append("main")
    goal = ",".join(partes)
    return goal


def ejecutar_diagnostico_por_nombres_sintomas(nombres_sintomas):
    return ejecutar_diagnostico_por_sintomas_y_signos(nombres_sintomas, [])

def ejecutar_diagnostico_por_sintomas_y_signos(nombres_sintomas, nombres_signos):
    """
    Versión extendida:
    - nombres_sintomas: lista de cadenas para síntomas
    - nombres_signos: lista de cadenas para signos

    Devuelve lista de tuplas (IdEnfermedad, ScoreFloat).
    """
    if not nombres_sintomas and not nombres_signos:
        return []

    sintomas_atoms = [_normalizar_atom(s) for s in (nombres_sintomas or [])]
    signos_atoms = [_normalizar_atom(g) for g in (nombres_signos or [])]

    goal = _construir_goal_prolog_sintomas_signos(sintomas_atoms, signos_atoms)

    cmd = [
        "swipl",
        "-q",
        "-s", LOGIC_FILE,
        "-g", goal,
        "-t", "halt"
    ]

    proc = subprocess.run(
        cmd,
        cwd=BASE_DIR,
        capture_output=True,
        text=True
    )

    if proc.returncode != 0:
        raise RuntimeError(
            f"Error al ejecutar Prolog.\n"
            f"CMD: {' '.join(cmd)}\n"
            f"STDOUT:\n{proc.stdout}\n"
            f"STDERR:\n{proc.stderr}"
        )

    salida = proc.stdout.strip().splitlines()
    resultados = []

    patron = re.compile(r"resultado\((\d+),([0-9.]+)\)\.")

    for linea in salida:
        linea = linea.strip()
        m = patron.match(linea)
        if m:
            id_enf = int(m.group(1))
            score = float(m.group(2))
            resultados.append((id_enf, score))

    return resultados
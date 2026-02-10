# dao.py}
from typing import Iterator
from contextlib import contextmanager
import mariadb
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "Roma1337")
DB_NAME = os.getenv("DB_NAME", "se_diagnostico")

@contextmanager
def db() -> Iterator[mariadb.Connection]:
    conn = mariadb.connect(
        host=DB_HOST, port=DB_PORT,
        user=DB_USER, password=DB_PASS,
        database=DB_NAME, autocommit=True
    )
    try:
        yield conn
    finally:
        conn.close()

# -------- MÉDICOS --------
def medicos_listar():
    with db() as conn:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id_medico, nombre, especialidad, cedula FROM medico ORDER BY nombre")
        return list(cur)

def medicos_crear(nombre: str, especialidad: str, cedula: str):
    with db() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO medico (nombre, especialidad, cedula) VALUES (?,?,?)",
            (nombre, especialidad, cedula)
        )
        return cur.lastrowid

def medicos_actualizar(id_medico: int, nombre: str, especialidad: str, cedula: str):
    with db() as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE medico SET nombre=?, especialidad=?, cedula=? WHERE id_medico=?",
            (nombre, especialidad, cedula, id_medico)
        )
        return cur.rowcount

def medicos_eliminar(id_medico: int):
    with db() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM medico WHERE id_medico=?", (id_medico,))
        return cur.rowcount

def medicos_buscar_por_nombre_y_cedula(nombre: str, cedula: str):
    with db() as conn:
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT id_medico, nombre, especialidad, cedula FROM medico WHERE LOWER(nombre)=LOWER(?) AND cedula=?",
            (nombre, cedula)
        )
        return cur.fetchone()

# -------- PACIENTES --------
def pacientes_crear(nombre: str, edad: int, genero: str):
    with db() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO paciente (nombre, edad, genero) VALUES (?,?,?)",
            (nombre, edad, genero)
        )
        return cur.lastrowid

def pacientes_listar():
    with db() as conn:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id_paciente, nombre, edad, genero FROM paciente ORDER BY nombre")
        return list(cur)

# -------- ENFERMEDADES / SÍNTOMAS / SIGNOS (mínimos) --------
def enfermedades_crear(nombre: str, desc: str = None):
    with db() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO enfermedad (nombre, descripcion) VALUES (?,?)", (nombre, desc))
        return cur.lastrowid

def sintomas_crear(nombre: str):
    with db() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO sintoma (nombre) VALUES (?)", (nombre,))
        return cur.lastrowid

def signos_crear(nombre: str):
    with db() as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO signo (nombre) VALUES (?)", (nombre,))
        return cur.lastrowid

# -------- DIAGNÓSTICO (mínimo) --------
def diagnostico_crear(id_paciente: int, id_medico: int, id_enfermedad: int, fecha: str, obs: str = None):
    with db() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO diagnostico (id_paciente, id_medico, id_enfermedad, fecha_diagnostico, observaciones) VALUES (?,?,?,?,?)",
            (id_paciente, id_medico, id_enfermedad, fecha, obs)
        )
        return cur.lastrowid

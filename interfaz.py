import tkinter as tk
from tkinter import ttk, messagebox
import os
from motor_prolog import ejecutar_diagnostico_por_sintomas_y_signos
from dao import (
    db,  # 🔹 para poder hacer consultas directas
    medicos_listar, medicos_crear, medicos_actualizar, medicos_eliminar,
    medicos_buscar_por_nombre_y_cedula,
    pacientes_crear, pacientes_listar
)

# ---------- Ventana principal ----------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Diagnóstico Médico")
        self.geometry("800x500")
        self.configure(bg="#E8F0FE")
        self.resizable(False, False)
        self.current_user = None
        Login(self)

# ---------- Interfaz Login ----------
class Login(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(expand=True)

        ttk.Label(self, text="🩺 Sistema de Diagnóstico Médico", font=("Segoe UI", 18, "bold")).pack(pady=30)
        ttk.Label(self, text="Usuario (admin o nombre del médico):").pack(pady=5)
        self.username = ttk.Entry(self)
        self.username.pack()

        ttk.Label(self, text="Contraseña (admin o cédula del médico):").pack(pady=5)
        self.password = ttk.Entry(self, show="*")
        self.password.pack()

        ttk.Button(self, text="Iniciar sesión", command=self.login).pack(pady=20)

    def login(self):
        user = self.username.get().strip()
        pwd = self.password.get().strip()

        # Admin
        if user == "admin" and pwd == "1234":
            self.parent.current_user = {"role": "admin", "username": "admin"}
            self.destroy()
            MainMenu(self.parent)
            return

        # Médico (DB)
        try:
            m = medicos_buscar_por_nombre_y_cedula(user, pwd)
        except Exception as e:
            messagebox.showerror("DB", f"Error de conexión o consulta:\n{e}")
            return

        if m:
            self.parent.current_user = {"role": "medico", "nombre": m["nombre"], "cedula": str(m["cedula"])}
            self.destroy()
            MainMenu(self.parent)
            return

        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

# ---------- Menú principal ----------
class MainMenu(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(expand=True, fill="both")

        usuario = parent.current_user or {}
        rol = usuario.get("role", "invitado")

        ttk.Label(self, text=f"Menú principal - {rol.upper()}", font=("Segoe UI", 16, "bold")).pack(pady=20)

        ttk.Button(self, text="👤 Pacientes", command=self.open_pacientes).pack(pady=10)
        # Solo mostrar botón de Médicos si es admin
        if rol == "admin":
            ttk.Button(self, text="🩺 Médicos", command=self.open_medicos).pack(pady=10)
        else:
            ttk.Label(self, text="(Gestión de Médicos solo disponible para admin)", foreground="gray").pack(pady=5)

        ttk.Button(self, text="🧬 Diagnóstico", command=self.open_diagnostico).pack(pady=10)
        ttk.Button(self, text="📜 Historial", command=self.open_historial).pack(pady=10)
        ttk.Button(self, text="🚪 Cerrar sesión", command=self.logout).pack(pady=10)

    def open_pacientes(self):
        self.destroy()
        CRUDPacientes(self.parent)

    def open_medicos(self):
        self.destroy()
        CRUDMedicos(self.parent)

    def open_diagnostico(self):
        self.destroy()
        Diagnostico(self.parent)

    def open_historial(self):
        self.destroy()
        Historial(self.parent)

    def logout(self):
        self.parent.current_user = None
        self.destroy()
        Login(self.parent)

# ---------- CRUD de Pacientes ----------
class CRUDPacientes(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(expand=True, fill="both")
        ttk.Label(self, text="Gestión de Pacientes", font=("Segoe UI", 14, "bold")).pack(pady=10)

        frame = ttk.Frame(self)
        frame.pack(pady=10)

        ttk.Label(frame, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        ttk.Label(frame, text="Edad:").grid(row=1, column=0, padx=5, pady=5)
        ttk.Label(frame, text="Género:").grid(row=2, column=0, padx=5, pady=5)

        self.nombre = ttk.Entry(frame)
        self.edad = ttk.Entry(frame)
        self.genero = ttk.Combobox(frame, values=["Masculino", "Femenino", "Otro"], state='readonly', width=17)

        self.nombre.grid(row=0, column=1)
        self.edad.grid(row=1, column=1)
        self.genero.grid(row=2, column=1)

        ttk.Button(self, text="Guardar Paciente", command=self.guardar_paciente).pack(pady=10)
        ttk.Button(self, text="⬅ Volver", command=lambda: self.volver(parent)).pack(pady=10)

    def guardar_paciente(self):
        nombre = self.nombre.get().strip()
        edad = self.edad.get().strip()
        genero = self.genero.get().strip()

        if not nombre:
            messagebox.showwarning("Validación", "El nombre no puede estar vacío.")
            return
        if not edad.isdigit():
            messagebox.showwarning("Validación", "La edad debe ser un número.")
            return
        if genero not in ("Masculino", "Femenino", "Otro"):
            messagebox.showwarning("Validación", "Seleccione el género.")
            return

        try:
            pacientes_crear(nombre, int(edad), genero)
            messagebox.showinfo("Guardado", f"Paciente {nombre} registrado correctamente.")
        except Exception as e:
            messagebox.showerror("DB", f"No se pudo guardar el paciente:\n{e}")
            return

        # limpiar campos
        self.nombre.delete(0, tk.END)
        self.edad.delete(0, tk.END)
        self.genero.set("")

    def volver(self, parent):
        self.destroy()
        MainMenu(parent)

# ---------- CRUD de Médicos ----------
class CRUDMedicos(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(expand=True, fill="both")
        ttk.Label(self, text="Gestión de Médicos", font=("Segoe UI", 14, "bold")).pack(pady=10)

        # Treeview para listar médicos
        cols = ("id", "nombre", "especialidad", "cedula")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=8)
        # Columna oculta id
        self.tree.heading("id", text="")
        self.tree.column("id", width=0, stretch=False)
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("especialidad", text="Especialidad")
        self.tree.heading("cedula", text="Cédula")
        self.tree.pack(padx=10, pady=10, fill="x")

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=5)

        ttk.Button(btn_frame, text="➕ Nuevo Médico", command=self.nuevo_medico).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="✏️ Editar Selección", command=self.editar_medico).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="🗑️ Eliminar Selección", command=self.eliminar_medico).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="⬅ Volver", command=lambda: self.volver(parent)).grid(row=0, column=3, padx=5)

        self.refresh_medicos_view()

    def refresh_medicos_view(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            medicos = medicos_listar()
        except Exception as e:
            messagebox.showerror("DB", f"No se pudieron cargar los médicos:\n{e}")
            return
        for m in medicos:
            self.tree.insert("", tk.END, values=(m["id_medico"], m.get("nombre", ""), m.get("especialidad", ""), str(m.get("cedula", ""))))

    def nuevo_medico(self):
        self._open_medico_editor()

    def editar_medico(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione un médico para editar.")
            return
        values = self.tree.item(sel[0], "values")
        id_medico, nombre, especialidad, cedula = values
        self._open_medico_editor(existing={"id_medico": int(id_medico), "nombre": nombre, "especialidad": especialidad, "cedula": cedula})

    def eliminar_medico(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione un médico para eliminar.")
            return
        values = self.tree.item(sel[0], "values")
        id_medico, nombre, especialidad, cedula = values
        if messagebox.askyesno("Confirmar", f"Eliminar médico {nombre} (cédula {cedula})?"):
            try:
                medicos_eliminar(int(id_medico))
            except Exception as e:
                messagebox.showerror("DB", f"No se pudo eliminar:\n{e}")
                return
            self.refresh_medicos_view()
            messagebox.showinfo("Eliminado", "Médico eliminado correctamente.")

    def _open_medico_editor(self, existing=None):
        win = tk.Toplevel(self)
        win.title("Nuevo Médico" if existing is None else "Editar Médico")
        win.geometry("420x220")
        win.transient(self)
        win.grab_set()

        ttk.Label(win, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        entry_nombre = ttk.Entry(win, width=40)
        entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(win, text="Especialidad:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        entry_esp = ttk.Entry(win, width=40)
        entry_esp.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(win, text="Cédula:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
        entry_ced = ttk.Entry(win, width=40)
        entry_ced.grid(row=2, column=1, padx=5, pady=5)

        id_medico = None
        if existing:
            id_medico = existing["id_medico"]
            entry_nombre.insert(0, existing["nombre"])
            entry_esp.insert(0, existing["especialidad"])
            entry_ced.insert(0, existing["cedula"])

        def guardar():
            nombre = entry_nombre.get().strip()
            esp = entry_esp.get().strip()
            ced = entry_ced.get().strip()

            if not nombre:
                messagebox.showwarning("Validación", "El nombre del médico es requerido.")
                return
            if not esp:
                messagebox.showwarning("Validación", "La especialidad es requerida.")
                return
            if not ced.isdigit():
                messagebox.showwarning("Validación", "La cédula debe contener solo números.")
                return

            try:
                if id_medico is None:
                    medicos_crear(nombre, esp, ced)
                else:
                    medicos_actualizar(int(id_medico), nombre, esp, ced)
            except Exception as e:
                messagebox.showerror("DB", f"No se pudo guardar:\n{e}")
                return

            self.refresh_medicos_view()
            messagebox.showinfo("Guardado", "Médico guardado correctamente.")
            win.destroy()

        ttk.Button(win, text="Guardar", command=guardar).grid(row=3, column=0, columnspan=2, pady=10)

    def volver(self, parent):
        self.destroy()
        MainMenu(parent)

# ---------- Módulo Diagnóstico ----------
class Diagnostico(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(expand=True, fill="both")

        ttk.Label(self, text="Motor de Diagnóstico", font=("Segoe UI", 14, "bold")).pack(pady=10)

        form = ttk.Frame(self)
        form.pack(pady=10)

        # Paciente (opcional pero útil)
        ttk.Label(form, text="Paciente:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.cbo_paciente = ttk.Combobox(form, state="readonly", width=40)
        self.cbo_paciente.grid(row=0, column=1, padx=5, pady=5)
        self._cargar_pacientes()

        # Entrada de síntomas
        ttk.Label(form, text="Síntomas (separados por comas):").grid(row=1, column=0, sticky="ne", padx=5, pady=5)
        self.txt_sintomas = tk.Text(form, width=60, height=4)
        self.txt_sintomas.grid(row=1, column=1, padx=5, pady=5)

        # Entrada de signos
        ttk.Label(form, text="Signos (separados por comas):").grid(row=2, column=0, sticky="ne", padx=5, pady=5)
        self.txt_signos = tk.Text(form, width=60, height=4)
        self.txt_signos.grid(row=2, column=1, padx=5, pady=5)

        # Botones
        buttons = ttk.Frame(self)
        buttons.pack(pady=10)
        ttk.Button(buttons, text="Calcular diagnóstico", command=self.procesar).grid(row=0, column=0, padx=5)
        ttk.Button(buttons, text="⬅ Volver", command=lambda: self.volver(parent)).grid(row=0, column=1, padx=5)

        # Resultados
        ttk.Label(self, text="Resultados (ordenados por probabilidad):").pack(pady=5)
        self.tree = ttk.Treeview(self, columns=("enf", "score", "detalle"), show="headings", height=8)
        self.tree.heading("enf", text="Enfermedad")
        self.tree.heading("score", text="Coincidencia (%)")
        self.tree.heading("detalle", text="Detalle coincidencias")
        self.tree.column("enf", width=220)
        self.tree.column("score", width=110, anchor="center")
        self.tree.column("detalle", width=420)
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

    def _cargar_pacientes(self):
        try:
            pacientes = pacientes_listar()
        except Exception as e:
            messagebox.showerror("DB", f"No se pudieron cargar pacientes:\n{e}")
            pacientes = []

        self._pacientes_por_nombre = {}
        nombres = []
        for p in pacientes:
            label = f"{p['id_paciente']} - {p['nombre']} ({p['edad']} años)"
            nombres.append(label)
            self._pacientes_por_nombre[label] = p["id_paciente"]
        if nombres:
            self.cbo_paciente["values"] = nombres
            self.cbo_paciente.current(0)

    def procesar(self):
        # 1) Leer síntomas y signos de los textboxes
        sintomas_str = self.txt_sintomas.get("1.0", "end").strip()
        signos_str = self.txt_signos.get("1.0", "end").strip()

        nombres_sintomas = [s.strip() for s in sintomas_str.split(",") if s.strip()]
        nombres_signos = [g.strip() for g in signos_str.split(",") if g.strip()]

        if not nombres_sintomas and not nombres_signos:
            messagebox.showwarning("Atención", "Ingrese al menos un síntoma o un signo.")
            return

        # 2) Ejecutar motor Prolog (síntomas + signos)
        try:
            resultados = ejecutar_diagnostico_por_sintomas_y_signos(
                nombres_sintomas,
                nombres_signos
            )
        except Exception as e:
            messagebox.showerror("Error", f"Error al ejecutar Prolog:\n{e}")
            return

        if not resultados:
            messagebox.showinfo("Diagnóstico", "No se encontraron enfermedades compatibles.")
            return

        # 3) Ordenar por score descendente
        resultados.sort(key=lambda x: x[1], reverse=True)

        # 4) Traducir ID -> nombre desde la BD y mostrar en TreeView y messagebox
        #    Limpia tabla
        for row in self.tree.get_children():
            self.tree.delete(row)

        resumen_lineas = []
        with db() as conn:
            cur = conn.cursor()
            for id_enf, score in resultados:
                cur.execute("SELECT nombre FROM enfermedad WHERE id_enfermedad = ?", (id_enf,))
                row = cur.fetchone()
                nombre = row[0] if row else f"ID {id_enf}"
                porcentaje = score * 100.0

                detalle = f"Score combinado síntomas+signos = {porcentaje:.1f}%"
                self.tree.insert("", "end", values=(nombre, f"{porcentaje:.1f} %", detalle))

                resumen_lineas.append(f"{nombre}: {porcentaje:.1f}% de coincidencia")

        messagebox.showinfo("Diagnóstico aproximado", "\n".join(resumen_lineas))


    def _calcular_puntajes_desde_bd(self, sintomas_pac, signos_pac):
        """
        Lee de la BD:
        - enfermedades
        - sus síntomas/signos asociados
        Calcula un score por enfermedad basado en coincidencias.
        """
        with db() as conn:
            cur = conn.cursor(dictionary=True)

            # Síntomas por enfermedad
            cur.execute("""
                SELECT e.id_enfermedad, e.nombre AS enfermedad, s.nombre AS sintoma
                FROM enfermedad e
                JOIN enfermedad_sintoma es ON e.id_enfermedad = es.id_enfermedad
                JOIN sintoma s ON s.id_sintoma = es.id_sintoma
            """)
            filas_sint = list(cur)

            # Signos por enfermedad
            cur.execute("""
                SELECT e.id_enfermedad, e.nombre AS enfermedad, g.nombre AS signo
                FROM enfermedad e
                JOIN enfermedad_signo esg ON e.id_enfermedad = esg.id_enfermedad
                JOIN signo g ON g.id_signo = esg.id_signo
            """)
            filas_sign = list(cur)

        # Construir estructura: { id_enf: {nombre, sintomas:set, signos:set} }
        enf = {}
        for row in filas_sint:
            e_id = row["id_enfermedad"]
            item = enf.setdefault(e_id, {"id": e_id, "nombre": row["enfermedad"], "sintomas": set(), "signos": set()})
            item["sintomas"].add(row["sintoma"].strip().lower())

        for row in filas_sign:
            e_id = row["id_enfermedad"]
            item = enf.setdefault(e_id, {"id": e_id, "nombre": row["enfermedad"], "sintomas": set(), "signos": set()})
            item["signos"].add(row["signo"].strip().lower())

        resultados = []
        set_sint_pac = set(sintomas_pac)
        set_sign_pac = set(signos_pac)

        for e in enf.values():
            s_enf = e["sintomas"]
            g_enf = e["signos"]

            # Coincidencias simples por texto (se pueden mejorar con sinónimos)
            match_s = s_enf & set_sint_pac
            match_g = g_enf & set_sign_pac

            total_s = len(s_enf)
            total_g = len(g_enf)

            if total_s == 0 and total_g == 0:
                continue

            # Peso: signos valen el doble que síntomas (puedes ajustar)
            peso_signos = 2.0
            num_match_total = len(match_s) + peso_signos * len(match_g)
            num_total_posible = total_s + peso_signos * total_g

            if num_match_total == 0:
                continue

            score = num_match_total / num_total_posible

            detalle = []
            if match_s:
                detalle.append("Síntomas: " + ", ".join(sorted(match_s)))
            if match_g:
                detalle.append("Signos: " + ", ".join(sorted(match_g)))
            detalle_str = " | ".join(detalle)

            resultados.append({
                "id_enfermedad": e["id"],
                "nombre": e["nombre"],
                "score": score,
                "detalle": detalle_str
            })

        # Ordenar de mayor a menor score
        resultados.sort(key=lambda r: r["score"], reverse=True)
        return resultados

    def volver(self, parent):
        self.destroy()
        MainMenu(parent)

# ---------- Historial ----------
class Historial(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(expand=True, fill="both")
        ttk.Label(self, text="Historial Médico", font=("Segoe UI", 14, "bold")).pack(pady=10)

        try:
            pacientes = pacientes_listar()
        except Exception as e:
            messagebox.showerror("DB", f"No se pudo cargar el historial:\n{e}")
            ttk.Button(self, text="⬅ Volver", command=lambda: self.volver(parent)).pack(pady=10)
            return

        if not pacientes:
            ttk.Label(self, text="No hay registros aún.").pack(pady=20)
        else:
            text = tk.Text(self, width=80, height=20)
            text.pack(pady=10)
            for p in pacientes:
                text.insert("end", f"{p.get('nombre')} - {p.get('edad')} años - {p.get('genero')}\n")
            text.config(state="disabled")
        ttk.Button(self, text="⬅ Volver", command=lambda: self.volver(parent)).pack(pady=10)

    def volver(self, parent):
        self.destroy()
        MainMenu(parent)

# ---------- Ejecutar ----------
if __name__ == "__main__":
    app = App()
    app.mainloop()

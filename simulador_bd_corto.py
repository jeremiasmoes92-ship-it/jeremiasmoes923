import json
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog

TIPOS = {"INT": int, "FLOAT": float, "TEXT": str}

# Base de datos en memoria: {tabla: {"cols": [[nombre, tipo], ...], "filas": [[...], ...]}}
# La primera columna es la llave primaria (no se puede repetir).
datos = {"alumnos": {
    "cols": [["id", "INT"], ["nombre", "TEXT"], ["carrera", "TEXT"], ["promedio", "FLOAT"]],
    "filas": [[1, "Ana", "Sistemas", 9.5], [2, "Luis", "Industrial", 8.2], [3, "Eva", "Civil", 9.1]]}}
entradas = []


def convertir(v, tipo, pk=False):
    v = v.strip()
    if v == "":
        if pk:
            raise ValueError("La primera columna (llave primaria) es obligatoria")
        return None
    try:
        return TIPOS[tipo](v)
    except ValueError:
        raise ValueError(f"'{v}' no es válido para el tipo {tipo}")


def actual():
    return datos[combo.get()]


def mostrar():
    t = actual()
    f = busq.get().lower()
    tree.delete(*tree.get_children())
    for i, fila in enumerate(t["filas"]):
        texto = " ".join("" if x is None else str(x) for x in fila).lower()
        if f in texto:
            tree.insert("", "end", iid=str(i), values=["" if x is None else x for x in fila])


def sugerir_id():
    t = actual()
    entradas[0].delete(0, "end")
    if t["cols"][0][1] == "INT":
        entradas[0].insert(0, max((r[0] for r in t["filas"]), default=0) + 1)
    entradas[1 if len(entradas) > 1 else 0].focus()


def cambiar_tabla(_=None):
    t = actual()
    nombres = [c[0] for c in t["cols"]]
    tree["columns"] = nombres
    for n in nombres:
        tree.heading(n, text=n)
        tree.column(n, width=130, anchor="w")
    for w in form.winfo_children():
        w.destroy()
    entradas.clear()
    for i, (n, tp) in enumerate(t["cols"]):
        ttk.Label(form, text=f"{n} ({tp})").grid(row=0, column=i, padx=3)
        e = ttk.Entry(form, width=16)
        e.grid(row=1, column=i, padx=3, pady=3)
        e.bind("<Return>", agregar)
        entradas.append(e)
    ttk.Button(form, text="Agregar", command=agregar).grid(row=1, column=len(entradas), padx=6)
    sugerir_id()
    mostrar()


def agregar(_=None):
    t = actual()
    try:
        fila = [convertir(e.get(), tp, i == 0) for i, (e, (n, tp)) in enumerate(zip(entradas, t["cols"]))]
    except ValueError as err:
        return messagebox.showerror("Error", err)
    if any(r[0] == fila[0] for r in t["filas"]):
        return messagebox.showerror("Error", f"Ya existe {t['cols'][0][0]} = {fila[0]}")
    t["filas"].append(fila)
    for e in entradas:
        e.delete(0, "end")
    sugerir_id()
    mostrar()


def eliminar(_=None):
    sel = tree.selection()
    if not sel:
        return messagebox.showinfo("Eliminar", "Selecciona una o más filas de la tabla")
    if messagebox.askyesno("Eliminar", f"¿Eliminar {len(sel)} fila(s)?"):
        t = actual()
        for i in sorted(map(int, sel), reverse=True):
            del t["filas"][i]
        sugerir_id()
        mostrar()


def editar(ev):
    """Doble clic en una celda para editarla directamente."""
    if tree.identify_region(ev.x, ev.y) != "cell":
        return
    iid, c = tree.identify_row(ev.y), tree.identify_column(ev.x)
    col = int(c[1:]) - 1
    x, y, w, h = tree.bbox(iid, c)
    t = actual()
    fila = t["filas"][int(iid)]
    e = ttk.Entry(tree)
    e.place(x=x, y=y, width=w, height=h)
    e.insert(0, "" if fila[col] is None else fila[col])
    e.focus()
    e.select_range(0, "end")

    def cerrar(_=None):
        try:
            e.destroy()
        except tk.TclError:
            pass

    def guardar_celda(_=None):
        try:
            v = convertir(e.get(), t["cols"][col][1], col == 0)
            if col == 0 and any(r[0] == v for r in t["filas"] if r is not fila):
                raise ValueError(f"Ya existe {t['cols'][0][0]} = {v}")
        except ValueError as err:
            return messagebox.showerror("Error", err)
        fila[col] = v
        cerrar()
        mostrar()

    e.bind("<Return>", guardar_celda)
    e.bind("<Escape>", cerrar)
    e.bind("<FocusOut>", cerrar)


def nueva_tabla():
    nombre = simpledialog.askstring("Nueva tabla", "Nombre de la tabla:")
    if not nombre:
        return
    nombre = nombre.strip()
    if nombre in datos:
        return messagebox.showerror("Error", "Esa tabla ya existe")
    txt = simpledialog.askstring(
        "Columnas", "Columnas separadas por coma (tipos: INT, FLOAT, TEXT).\n"
        "La primera es la llave primaria.\nEjemplo: id INT, producto TEXT, precio FLOAT")
    if not txt:
        return
    try:
        cols = []
        for p in txt.split(","):
            n, tp = p.split()
            tp = tp.upper()
            if tp not in TIPOS or n in [c[0] for c in cols]:
                raise ValueError
            cols.append([n, tp])
    except ValueError:
        return messagebox.showerror("Error", "Formato inválido. Ejemplo: id INT, nombre TEXT, precio FLOAT")
    datos[nombre] = {"cols": cols, "filas": []}
    combo["values"] = list(datos)
    combo.set(nombre)
    cambiar_tabla()


def borrar_tabla():
    if len(datos) == 1:
        return messagebox.showinfo("Aviso", "Debe quedar al menos una tabla")
    if messagebox.askyesno("Eliminar tabla", f"¿Eliminar la tabla '{combo.get()}' completa?"):
        del datos[combo.get()]
        combo["values"] = list(datos)
        combo.set(list(datos)[0])
        cambiar_tabla()


def guardar():
    ruta = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
    if ruta:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)


def cargar():
    ruta = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
    if ruta:
        try:
            with open(ruta, encoding="utf-8") as f:
                nuevo = json.load(f)
            if not nuevo:
                raise ValueError("archivo vacío")
        except Exception as err:
            return messagebox.showerror("Error", f"No se pudo cargar: {err}")
        datos.clear()
        datos.update(nuevo)
        combo["values"] = list(datos)
        combo.set(list(datos)[0])
        cambiar_tabla()


# ----------------------------- Interfaz -----------------------------
root = tk.Tk()
root.title("Simulador de Base de Datos")
root.geometry("900x560")

top = ttk.Frame(root, padding=6)
top.pack(fill="x")
ttk.Label(top, text="Tabla:").pack(side="left")
combo = ttk.Combobox(top, values=list(datos), state="readonly", width=16)
combo.pack(side="left", padx=4)
combo.bind("<<ComboboxSelected>>", cambiar_tabla)
for txt, cmd in [("Nueva tabla", nueva_tabla), ("Eliminar tabla", borrar_tabla),
                 ("Guardar", guardar), ("Cargar", cargar)]:
    ttk.Button(top, text=txt, command=cmd).pack(side="left", padx=2)
busq = tk.StringVar()
busq.trace_add("write", lambda *a: mostrar())
ttk.Entry(top, textvariable=busq, width=18).pack(side="right")
ttk.Label(top, text="Buscar:").pack(side="right", padx=4)

form = ttk.LabelFrame(root, text="Nuevo registro (llena las casillas y pulsa Enter o Agregar)", padding=6)
form.pack(fill="x", padx=6)

marco = ttk.Frame(root)
marco.pack(fill="both", expand=True, padx=6, pady=6)
tree = ttk.Treeview(marco, show="headings", selectmode="extended")
sb = ttk.Scrollbar(marco, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=sb.set)
sb.pack(side="right", fill="y")
tree.pack(fill="both", expand=True)
tree.bind("<Double-1>", editar)
tree.bind("<Delete>", eliminar)

pie = ttk.Frame(root, padding=(6, 0, 6, 6))
pie.pack(fill="x")
ttk.Button(pie, text="Eliminar fila seleccionada", command=eliminar).pack(side="left")
ttk.Label(pie, text="  Doble clic en una celda para editarla.", foreground="#555").pack(side="left")

combo.set("alumnos")
cambiar_tabla()
root.mainloop()

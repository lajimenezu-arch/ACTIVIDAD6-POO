import os
import tkinter as tk
from tkinter import messagebox, scrolledtext


class Contacto:
    """Representa un contacto de amigo."""

    SEPARADOR = "!"

    def __init__(self, nombre: str, numero: str):
        self.nombre = nombre.strip()
        self.numero = numero.strip()

    def a_linea(self) -> str:
        return f"{self.nombre}{self.SEPARADOR}{self.numero}"

    @classmethod
    def desde_linea(cls, linea: str) -> "Contacto | None":
        linea = linea.strip()
        if not linea or cls.SEPARADOR not in linea:
            return None
        nombre, numero = linea.split(cls.SEPARADOR, 1)
        return cls(nombre, numero)


class GestorContactos:
    """Gestiona las operaciones CRUD sobre friendsContact.txt."""

    def __init__(self, ruta_archivo: str = "friendsContact.txt"):
        self.ruta_archivo = ruta_archivo
        self._asegurar_archivo()

    def _asegurar_archivo(self) -> None:
        if not os.path.exists(self.ruta_archivo):
            with open(self.ruta_archivo, "w", encoding="utf-8"):
                pass

    def _leer_contactos(self) -> list[Contacto]:
        self._asegurar_archivo()
        contactos: list[Contacto] = []
        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                contacto = Contacto.desde_linea(linea)
                if contacto:
                    contactos.append(contacto)
        return contactos

    def _guardar_contactos(self, contactos: list[Contacto]) -> None:
        with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
            for contacto in contactos:
                archivo.write(f"{contacto.a_linea()}\n")

    def crear(self, nombre: str, numero: str) -> tuple[bool, str]:
        """Create: agrega un nuevo contacto si no existe."""
        nuevo = Contacto(nombre, numero)
        if not nuevo.nombre or not nuevo.numero:
            return False, "Debes completar el nombre y el número."

        for existente in self._leer_contactos():
            if existente.nombre.lower() == nuevo.nombre.lower():
                return False, f"El contacto '{nuevo.nombre}' ya existe."
            if existente.numero == nuevo.numero:
                return False, f"El número '{nuevo.numero}' ya está registrado."

        with open(self.ruta_archivo, "a", encoding="utf-8") as archivo:
            archivo.write(f"{nuevo.a_linea()}\n")

        return True, f"Contacto '{nuevo.nombre}' agregado a {self.ruta_archivo}."

    def leer_todos(self) -> list[Contacto]:
        """Read: devuelve todos los contactos almacenados."""
        return self._leer_contactos()

    def buscar_por_nombre(self, nombre: str) -> Contacto | None:
        """Busca un contacto por nombre exacto (sin importar mayúsculas)."""
        objetivo = nombre.strip().lower()
        for contacto in self._leer_contactos():
            if contacto.nombre.lower() == objetivo:
                return contacto
        return None

    def actualizar(self, nombre: str, nuevo_numero: str) -> tuple[bool, str]:
        """Update: modifica el número de un contacto existente."""
        nombre_limpio = nombre.strip()
        numero_limpio = nuevo_numero.strip()

        if not nombre_limpio or not numero_limpio:
            return False, "Ingresa el nombre del contacto y el nuevo número."

        contactos = self._leer_contactos()
        actualizado = False

        for contacto in contactos:
            if contacto.nombre.lower() == nombre_limpio.lower():
                contacto.numero = numero_limpio
                actualizado = True
                break

        if not actualizado:
            return False, f"No se encontró el contacto '{nombre_limpio}'."

        self._guardar_contactos(contactos)
        return True, f"Número de '{nombre_limpio}' actualizado."

    def eliminar(self, nombre: str) -> tuple[bool, str]:
        """Delete: elimina un contacto del archivo por su nombre."""
        nombre_limpio = nombre.strip()
        if not nombre_limpio:
            return False, "Ingresa el nombre del contacto a eliminar."

        contactos = self._leer_contactos()
        restantes = [
            c for c in contactos if c.nombre.lower() != nombre_limpio.lower()
        ]

        if len(restantes) == len(contactos):
            return False, f"No se encontró el contacto '{nombre_limpio}'."

        self._guardar_contactos(restantes)
        return True, f"Contacto '{nombre_limpio}' eliminado."


class VentanaCRUD:
    """Interfaz gráfica con formulario y botones Create, Read, Update y Delete."""

    def __init__(self, root: tk.Tk, gestor: GestorContactos):
        self.root = root
        self.gestor = gestor
        self.root.title("Gestión de Contactos - POO Python")
        self.root.geometry("480x430")

        self._armar_formulario()
        self.mostrar_contactos()

    def _armar_formulario(self) -> None:
        marco_campos = tk.Frame(self.root, padx=14, pady=12)
        marco_campos.pack(fill=tk.X)

        tk.Label(marco_campos, text="Nombre:").grid(row=0, column=0, sticky="w", pady=5)
        self.entrada_nombre = tk.Entry(marco_campos, width=34)
        self.entrada_nombre.grid(row=0, column=1, padx=8, pady=5)

        tk.Label(marco_campos, text="Número:").grid(row=1, column=0, sticky="w", pady=5)
        self.entrada_numero = tk.Entry(marco_campos, width=34)
        self.entrada_numero.grid(row=1, column=1, padx=8, pady=5)

        marco_botones = tk.Frame(self.root, padx=14, pady=6)
        marco_botones.pack()

        tk.Button(
            marco_botones, text="Create", width=10, command=self.accion_create
        ).grid(row=0, column=0, padx=4)
        tk.Button(
            marco_botones, text="Read", width=10, command=self.accion_read
        ).grid(row=0, column=1, padx=4)
        tk.Button(
            marco_botones, text="Update", width=10, command=self.accion_update
        ).grid(row=0, column=2, padx=4)
        tk.Button(
            marco_botones, text="Delete", width=10, command=self.accion_delete
        ).grid(row=0, column=3, padx=4)

        marco_salida = tk.Frame(self.root, padx=14, pady=8)
        marco_salida.pack(fill=tk.BOTH, expand=True)

        tk.Label(marco_salida, text="Contenido de friendsContact.txt:").pack(anchor="w")
        self.area_contactos = scrolledtext.ScrolledText(
            marco_salida, height=12, state=tk.DISABLED
        )
        self.area_contactos.pack(fill=tk.BOTH, expand=True, pady=5)

    def mostrar_contactos(self) -> None:
        contactos = self.gestor.leer_todos()
        self.area_contactos.config(state=tk.NORMAL)
        self.area_contactos.delete("1.0", tk.END)

        if not contactos:
            self.area_contactos.insert(tk.END, "(Sin registros en friendsContact.txt)\n")
        else:
            for c in contactos:
                self.area_contactos.insert(
                    tk.END, f"Nombre: {c.nombre}  |  Número: {c.numero}\n"
                )

        self.area_contactos.config(state=tk.DISABLED)

    def _limpiar_campos(self) -> None:
        self.entrada_nombre.delete(0, tk.END)
        self.entrada_numero.delete(0, tk.END)

    def accion_create(self) -> None:
        exito, mensaje = self.gestor.crear(
            self.entrada_nombre.get(), self.entrada_numero.get()
        )
        if exito:
            messagebox.showinfo("Create", mensaje)
            self._limpiar_campos()
            self.mostrar_contactos()
        else:
            messagebox.showwarning("Create", mensaje)

    def accion_read(self) -> None:
        nombre = self.entrada_nombre.get().strip()
        self.mostrar_contactos()

        if nombre:
            encontrado = self.gestor.buscar_por_nombre(nombre)
            if encontrado:
                self.entrada_numero.delete(0, tk.END)
                self.entrada_numero.insert(0, encontrado.numero)
                messagebox.showinfo(
                    "Read",
                    f"Contacto encontrado:\nNombre: {encontrado.nombre}\nNúmero: {encontrado.numero}",
                )
            else:
                messagebox.showwarning(
                    "Read", f"No se encontró '{nombre}' en el archivo."
                )

    def accion_update(self) -> None:
        exito, mensaje = self.gestor.actualizar(
            self.entrada_nombre.get(), self.entrada_numero.get()
        )
        if exito:
            messagebox.showinfo("Update", mensaje)
            self._limpiar_campos()
            self.mostrar_contactos()
        else:
            messagebox.showwarning("Update", mensaje)

    def accion_delete(self) -> None:
        exito, mensaje = self.gestor.eliminar(self.entrada_nombre.get())
        if exito:
            messagebox.showinfo("Delete", mensaje)
            self._limpiar_campos()
            self.mostrar_contactos()
        else:
            messagebox.showwarning("Delete", mensaje)


if __name__ == "__main__":
    raiz = tk.Tk()
    gestor = GestorContactos("friendsContact.txt")
    aplicacion = VentanaCRUD(raiz, gestor)
    raiz.mainloop()

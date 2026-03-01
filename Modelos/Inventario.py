import json
import os
from Modelos.Productos import Producto

class Inventario:
    def __init__(self, ruta_archivo="registros/inventario.txt"):
        self.ruta_archivo = ruta_archivo
        self.productos = {}  # dict: id -> Producto
        self._cargar_desde_archivo()

    def _crear_directorio_si_no_existe(self):
        directorio = os.path.dirname(self.ruta_archivo)
        if directorio and not os.path.exists(directorio):
            os.makedirs(directorio)

    def _cargar_desde_archivo(self):
        self._crear_directorio_si_no_existe()
        try:
            if not os.path.exists(self.ruta_archivo):
                print(f" Archivo '{self.ruta_archivo}' no existe. Se creará al guardar.")
                return

            with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.productos = {
                pid: Producto.from_dict(pdata) for pid, pdata in data.items()
            }
            print(f" Cargados {len(self.productos)} productos desde '{self.ruta_archivo}'.")
        except FileNotFoundError:
            print(f"️ Archivo '{self.ruta_archivo}' no encontrado.")
        except json.JSONDecodeError as e:
            print(f" Error al leer '{self.ruta_archivo}': formato JSON inválido. ({e})")
        except Exception as e:
            print(f" Error al cargar inventario: {e}")

    def _guardar_en_archivo(self):
        self._crear_directorio_si_no_existe()
        try:
            data = {pid: prod.to_dict() for pid, prod in self.productos.items()}
            with open(self.ruta_archivo, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print(f" Inventario guardado en '{self.ruta_archivo}'.")
        except PermissionError:
            print(f" No se tiene permiso para escribir en '{self.ruta_archivo}'.")
        except OSError as e:
            print(f" Error de E/S al guardar: {e}")
        except Exception as e:
            print(f" Error inesperado al guardar: {e}")

    # Métodos requeridos
    def añadir(self, producto: Producto):
        if producto.id in self.productos:
            raise ValueError(f"Ya existe un producto con ID '{producto.id}'.")
        self.productos[producto.id] = producto
        self._guardar_en_archivo()

    def eliminar(self, id_producto: str):
        if id_producto not in self.productos:
            raise ValueError(f"No se encontró producto con ID '{id_producto}'.")
        del self.productos[id_producto]
        self._guardar_en_archivo()

    def actualizar(self, id_producto: str, cantidad=None, precio=None):
        if id_producto not in self.productos:
            raise ValueError(f"No se encontró producto con ID '{id_producto}'.")
        prod = self.productos[id_producto]
        if cantidad is not None:
            prod.cantidad = cantidad
        if precio is not None:
            prod.precio = precio
        self._guardar_en_archivo()

    def buscar_por_nombre(self, nombre: str):
        nombre = nombre.lower()
        return [p for p in self.productos.values() if nombre in p.nombre.lower()]

    def mostrar_todos(self):
        return list(self.productos.values())

    # Para compatibilidad con main.py
    def obtener_todos(self):
        return self.mostrar_todos()
from Modelos.Inventario import Inventario

class GestionInventario:
    def __init__(self):
        self.inventario = Inventario()

    def añadir_producto(self, id_prod, nombre, cantidad, precio):
        from Modelos.Productos import Producto
        prod = Producto(id_prod, nombre, cantidad, precio)
        self.inventario.añadir(prod)

    def eliminar_producto(self, id_prod):
        self.inventario.eliminar(id_prod)

    def actualizar_producto(self, id_prod, cantidad=None, precio=None):
        self.inventario.actualizar(id_prod, cantidad, precio)

    def buscar_productos(self, nombre):
        return self.inventario.buscar_por_nombre(nombre)

    def listar_productos(self):
        return self.inventario.mostrar_todos()
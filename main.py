from Servicios.gestion_inventario import GestionInventario

def mostrar_menu():
    print("\n" + "="*50)
    print("           Gestión de Inventario (POO)")
    print("="*50)
    print("1. Añadir producto")
    print("2. Eliminar producto por ID")
    print("3. Actualizar producto (cantidad/precio)")
    print("4. Buscar productos por nombre")
    print("5. Mostrar todos los productos")
    print("6. Salir")
    print("="*50)

def main():
    gestion = GestionInventario()
    print(" Sistema iniciado. Cargando inventario...")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                id_p = input("ID: ").strip()
                nombre = input("Nombre: ").strip()
                cant = int(input("Cantidad: "))
                prec = float(input("Precio: $"))
                gestion.añadir_producto(id_p, nombre, cant, prec)
                print(" Producto añadido.")

            elif opcion == "2":
                id_p = input("ID del producto a eliminar: ").strip()
                gestion.eliminar_producto(id_p)
                print(" Producto eliminado.")

            elif opcion == "3":
                id_p = input("ID del producto: ").strip()
                cant = input("Nueva cantidad (Enter para omitir): ").strip()
                prec = input("Nuevo precio (Enter para omitir): ").strip()
                cantidad = int(cant) if cant else None
                precio = float(prec) if prec else None
                gestion.actualizar_producto(id_p, cantidad, precio)
                print(" Producto actualizado.")

            elif opcion == "4":
                nombre = input("Nombre a buscar: ").strip()
                resultados = gestion.buscar_productos(nombre)
                if resultados:
                    print(f"\n🔍 {len(resultados)} resultado(s):")
                    for p in resultados:
                        print(f"  • {p}")
                else:
                    print(" No se encontraron productos.")

            elif opcion == "5":
                productos = gestion.listar_productos()
                if productos:
                    print(f"\n Total: {len(productos)} productos")
                    for p in productos:
                        print(f"  • {p}")
                else:
                    print(" Inventario vacío.")

            elif opcion == "6":
                print(" ¡Hasta luego!")
                break

            else:
                print(" Opción inválida.")

        except ValueError as ve:
            print(f" Entrada inválida: {ve}")
        except Exception as e:
            print(f" Error: {e}")

if __name__ == "__main__":
    main()
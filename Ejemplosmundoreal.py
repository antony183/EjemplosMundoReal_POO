# Sistema de Tienda - Ejemplo del Mundo Real usando POO

# Clase Producto
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # Método para reducir el stock cuando se realiza una compra
    def reducir_stock(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        else:
            return False


# Clase Cliente
class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.total_compras = 0

    # Método para comprar un producto
    def comprar(self, producto, cantidad):
        if producto.reducir_stock(cantidad):
            costo = producto.precio * cantidad
            self.total_compras += costo
            print(f"{self.nombre} compró {cantidad} {producto.nombre}(s) por ${costo}")
        else:
            print("No hay suficiente stock disponible")


# Creación de objetos (instancias)
producto1 = Producto("Cuaderno", 2.50, 10)
cliente1 = Cliente("Antony")

# Interacción entre objetos
cliente1.comprar(producto1, 3)

print(f"Stock restante de {producto1.nombre}: {producto1.stock}")
print(f"Total gastado por {cliente1.nombre}: ${cliente1.total_compras}")

class Producto:
    def __init__(self, nombre, categoria, precio, disponible=True):
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self.disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = valor

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self._precio = valor

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Categoría: {self._categoria} | Precio: ${self.precio:.2f} | Disponible: {self.disponible}"
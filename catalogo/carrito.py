class Carrito:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        carrito = self.session.get('carrito')
        if not carrito:
            # Si no hay carrito en la sesión, inicializamos un diccionario vacío
            carrito = self.session['carrito'] = {}
        self.carrito = carrito

    def agregar(self, producto):
        producto_id = str(producto.id)
        if producto_id not in self.carrito.keys():
            # Si el producto no está, lo agregamos con cantidad 1
            self.carrito[producto_id] = {
                "producto_id": producto.id,
                "nombre": producto.nombre,
                "precio": str(producto.precio), # Se guarda como string para serializar en sesión
                "cantidad": 1,
                "subtotal": str(producto.precio)
            }
        else:
            # Si ya está, incrementamos la cantidad y actualizamos subtotal
            self.carrito[producto_id]["cantidad"] += 1
            self.carrito[producto_id]["subtotal"] = str(float(self.carrito[producto_id]["precio"]) * self.carrito[producto_id]["cantidad"])
        self.guardar_carrito()

    def guardar_carrito(self):
        self.session["carrito"] = self.carrito
        self.session.modified = True

    def eliminar(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.carrito:
            del self.carrito[producto_id]
            self.guardar_carrito()

    def restar(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.carrito.keys():
            self.carrito[producto_id]["cantidad"] -= 1
            self.carrito[producto_id]["subtotal"] = str(float(self.carrito[producto_id]["precio"]) * self.carrito[producto_id]["cantidad"])
            if self.carrito[producto_id]["cantidad"] <= 0:
                self.eliminar(producto)
            else:
                self.guardar_carrito()

    def limpiar(self):
        self.session["carrito"] = {}
        self.session.modified = True

    def obtener_total(self):
        total = 0
        for item in self.carrito.values():
            total += float(item["subtotal"])
        return total
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista en memoria que simula la base de datos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 800.00, "stock": 10},
    {"id": 2, "nombre": "Mouse", "precio": 25.50, "stock": 50},
]

@app.route("/")
def lista():
    return render_template("lista.html", productos=productos)

@app.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        precio = request.form.get("precio", "0")
        stock = request.form.get("stock", "0")

        if not nombre:
            return render_template("formulario.html", accion="Crear", error="El nombre es obligatorio")

        nuevo_id = max([p["id"] for p in productos], default=0) + 1
        productos.append({
            "id": nuevo_id,
            "nombre": nombre,
            "precio": float(precio),
            "stock": int(stock)
        })
        return redirect(url_for("lista"))

    return render_template("formulario.html", accion="Crear")

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    producto = next((p for p in productos if p["id"] == id), None)
    if not producto:
        return "Producto no encontrado", 404

    if request.method == "POST":
        producto["nombre"] = request.form.get("nombre", producto["nombre"]).strip()
        producto["precio"] = float(request.form.get("precio", producto["precio"]))
        producto["stock"] = int(request.form.get("stock", producto["stock"]))
        return redirect(url_for("lista"))

    return render_template("formulario.html", accion="Editar", producto=producto)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    global productos
    productos = [p for p in productos if p["id"] != id]
    return redirect(url_for("lista"))

if __name__ == "__main__":
    app.run(debug=True)
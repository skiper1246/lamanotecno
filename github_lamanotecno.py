from flask import Flask, render_template, request, redirect, url_for, session
import uuid
from datetime import datetime

app = Flask(__name__)
app.secret_key = "clave-secreta-la-mano-tecno"

PRODUCTOS = [
    {
        "id": 1,
        "imagen": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=800&q=85",
        "nombre": "Laptop Gamer ASUS TUF F15 Core i7 16GB RAM 512GB SSD RTX 4050",
        "marca": "ASUS",
        "categoria": "Laptops",
        "precio_regular": 4599.00,
        "precio_oferta": 3899.00,
        "descuento": "-15%",
        "stock": 7,
        "badge": "OFERTA TECH",
        "entrega": "Envío asegurado hoy / Retiro en tienda",
    },
    {
        "id": 2,
        "imagen": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=800&q=85",
        "nombre": "Monitor Curvo MSI 27\" Full HD 180Hz 1ms IPS",
        "marca": "MSI",
        "categoria": "Monitores",
        "precio_regular": 949.00,
        "precio_oferta": 769.00,
        "descuento": "-19%",
        "stock": 12,
        "badge": "TOP GAMER",
        "entrega": "Delivery hoy / Retiro en 1h",
    },
    {
        "id": 3,
        "imagen": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=800&q=85",
        "nombre": "Teclado Mecánico Logitech G413 SE Retroiluminado",
        "marca": "Logitech",
        "categoria": "Periféricos",
        "precio_regular": 329.00,
        "precio_oferta": 249.00,
        "descuento": "-24%",
        "stock": 20,
        "badge": "EXCLUSIVO WEB",
        "entrega": "Delivery express / Retiro en 1h",
    },
    {
        "id": 5,
        "imagen": "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=800&q=85",
        "nombre": "Mouse Inalámbrico Logitech G305 Lightspeed 12000 DPI",
        "marca": "Logitech",
        "categoria": "Periféricos",
        "precio_regular": 219.00,
        "precio_oferta": 165.00,
        "descuento": "-25%",
        "stock": 24,
        "badge": "OFERTA TECH",
        "entrega": "Delivery hoy / Retiro en 1h",
    },
    {
        "id": 6,
        "imagen": "https://images.unsplash.com/photo-1606904825846-647eb07f5be2?auto=format&fit=crop&w=800&q=85",
        "nombre": "Router Wi-Fi 6 TP-Link Archer AX55 Doble Banda Gigabit",
        "marca": "TP-Link",
        "categoria": "Redes y Conectividad",
        "precio_regular": 389.00,
        "precio_oferta": 299.00,
        "descuento": "-23%",
        "stock": 15,
        "badge": "INTERNET",
        "entrega": "Delivery hoy / Retiro en 2h",
    },
    {
        "id": 7,
        "imagen": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?auto=format&fit=crop&w=800&q=85",
        "nombre": "Mouse Gamer Razer DeathAdder Essential 6400 DPI",
        "marca": "Razer",
        "categoria": "Periféricos",
        "precio_regular": 129.00,
        "precio_oferta": 99.00,
        "descuento": "-23%",
        "stock": 18,
        "badge": "GAMER",
        "entrega": "Delivery hoy / Retiro en 1h",
    },
    {
        "id": 8,
        "imagen": "https://images.unsplash.com/photo-1595225476474-87563907a212?auto=format&fit=crop&w=800&q=85",
        "nombre": "Teclado Gamer Mecánico HyperX Alloy Origins RGB",
        "marca": "HyperX",
        "categoria": "Periféricos",
        "precio_regular": 499.00,
        "precio_oferta": 399.00,
        "descuento": "-20%",
        "stock": 10,
        "badge": "RGB GAMER",
        "entrega": "Delivery hoy / Retiro en 1h",
    },
]

SEDES = [
    {
        "nombre": "La Mano Tecno — Tienda Central",
        "direccion": "Av. Principal / Zona Céntrica",
        "horario": "Lun a Sáb 09:00 - 21:00",
        "lat": -17.6394,
        "lng": -71.3375,
        "cobertura": "Soporte técnico, retiro inmediato y delivery express",
    },
    {
        "nombre": "La Mano Tecno — Punto Norte",
        "direccion": "Av. Circunvalación / Sector Norte",
        "horario": "Lun a Sáb 09:30 - 20:30",
        "lat": -17.6180,
        "lng": -71.3120,
        "cobertura": "Retiro en tienda y cobertura de reparto norte",
    },
]


def obtener_carrito():
    return session.setdefault("carrito", {})


def obtener_modalidad():
    return session.setdefault("modalidad", "Delivery")


@app.route("/")
def index():
    consulta = request.args.get("q", "").strip().lower()
    categoria = request.args.get("categoria", "Todas")
    orden = request.args.get("orden", "relevancia")

    categorias = ["Todas"] + sorted({p["categoria"] for p in PRODUCTOS})
    filtrados = []

    for prod in PRODUCTOS:
        texto = f"{prod['nombre']} {prod['marca']} {prod['categoria']}".lower()
        coincide_texto = not consulta or consulta in texto
        coincide_cat = categoria == "Todas" or prod["categoria"] == categoria
        if coincide_texto and coincide_cat:
            filtrados.append(prod)

    if orden == "menor_precio":
        filtrados.sort(key=lambda x: x["precio_oferta"])
    elif orden == "mayor_precio":
        filtrados.sort(key=lambda x: x["precio_oferta"], reverse=True)

    carrito = obtener_carrito()
    total_items = sum(item["cantidad"] for item in carrito.values())

    return render_template(
        "index.html",
        productos=filtrados,
        categorias=categorias,
        categoria_activa=categoria,
        consulta=consulta,
        orden=orden,
        modalidad=obtener_modalidad(),
        sedes=SEDES,
        total_items=total_items,
    )


@app.route("/modalidad", methods=["POST"])
def cambiar_modalidad():
    nueva = request.form.get("modalidad", "Delivery")
    if nueva in ("Delivery", "Retiro en tienda"):
        session["modalidad"] = nueva
        session.modified = True
    return redirect(url_for("index"))


@app.route("/agregar/<int:producto_id>", methods=["POST"])
def agregar(producto_id):
    producto = next((p for p in PRODUCTOS if p["id"] == producto_id), None)
    if not producto:
        return redirect(url_for("index"))

    carrito = obtener_carrito()
    clave = str(producto_id)

    if clave not in carrito:
        carrito[clave] = {
            "id": producto["id"],
            "nombre": producto["nombre"],
            "marca": producto["marca"],
            "precio": producto["precio_oferta"],
            "cantidad": 0,
        }

    if carrito[clave]["cantidad"] < producto["stock"]:
        carrito[clave]["cantidad"] += 1

    session.modified = True
    return redirect(request.referrer or url_for("index"))


@app.route("/carrito")
def ver_carrito():
    carrito = obtener_carrito()
    items = list(carrito.values())
    subtotal = sum(item["precio"] * item["cantidad"] for item in items)
    modalidad = obtener_modalidad()

    if subtotal == 0 or modalidad == "Retiro en tienda" or subtotal >= 250:
        envio = 0.0
    else:
        envio = 15.0

    total = subtotal + envio
    total_items = sum(item["cantidad"] for item in items)

    return render_template(
        "carrito.html",
        items=items,
        subtotal=subtotal,
        envio=envio,
        total=total,
        modalidad=modalidad,
        total_items=total_items,
    )


@app.route("/vaciar", methods=["POST"])
def vaciar_carrito():
    session["carrito"] = {}
    session.modified = True
    return redirect(url_for("ver_carrito"))



@app.route("/comprar", methods=["GET", "POST"])
def comprar():
    carrito = obtener_carrito()
    items = list(carrito.values())
    if not items:
        return redirect(url_for("ver_carrito"))

    subtotal = sum(item["precio"] * item["cantidad"] for item in items)
    modalidad = obtener_modalidad()
    envio = 0.0 if modalidad == "Retiro en tienda" or subtotal >= 250 else 15.0
    total = subtotal + envio

    if request.method == "GET":
        return render_template(
            "pago.html",
            items=items,
            subtotal=subtotal,
            envio=envio,
            total=total,
            modalidad=modalidad,
            total_items=sum(item["cantidad"] for item in items),
        )

    metodo_pago = request.form.get("metodo_pago", "")
    metodos_validos = ("Yape", "Tarjeta de crédito", "Pago en efectivo", "Tarjeta BCP")
    if metodo_pago not in metodos_validos:
        return redirect(url_for("comprar"))

    tipo_comprobante = request.form.get("tipo_comprobante", "")
    if tipo_comprobante == "Boleta simple":
        nombre_cliente = request.form.get("nombre_cliente", "").strip()
        documento = request.form.get("dni", "").strip()
    elif tipo_comprobante == "Factura":
        nombre_cliente = request.form.get("razon_social", "").strip()
        documento = request.form.get("ruc", "").strip()
    else:
        return redirect(url_for("comprar"))
    if not nombre_cliente or not documento:
        return redirect(url_for("comprar"))

    session["ultima_compra"] = {
        "codigo": uuid.uuid4().hex[:8].upper(),
        "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "total": total,
        "cantidad": sum(item["cantidad"] for item in items),
        "modalidad": modalidad,
        "metodo_pago": metodo_pago,
        "tipo_comprobante": tipo_comprobante,
        "nombre_cliente": nombre_cliente,
        "documento": documento,
        "subtotal": subtotal,
        "envio": envio,
        "productos": items,
    }
    session["carrito"] = {}
    session.modified = True
    return redirect(url_for("compra_exitosa"))


@app.route("/compra-exitosa")
def compra_exitosa():
    compra = session.pop("ultima_compra", None)
    if not compra:
        return redirect(url_for("index"))
    return render_template(
        "compra_exitosa.html",
        compra=compra,
        total_items=0,
        modalidad=obtener_modalidad(),
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

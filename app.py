from flask import Flask, render_template, request


app = Flask(__name__)

SERVICES = [
    {
        "number": "01",
        "title": "Logística integral",
        "description": "Coordinación de tiempos, proveedores y necesidades para que cada pieza llegue al lugar indicado.",
        "tag": "PLANIFICACIÓN",
        "symbol": "↗",
    },
    {
        "number": "02",
        "title": "Producción de eventos",
        "description": "Acompañamiento en la preparación y operación de encuentros sociales y empresariales.",
        "tag": "PRODUCCIÓN",
        "symbol": "✳",
    },
    {
        "number": "03",
        "title": "Montaje y coordinación",
        "description": "Organización del montaje y coordinación en sitio para que el evento fluya de principio a fin.",
        "tag": "OPERACIÓN",
        "symbol": "▤",
    },
]


@app.get("/")
def home():
    return render_template("index.html", services=SERVICES, sent=False)


@app.post("/contacto")
def contact():
    # Esta primera versión deja la solicitud lista para conectar con el canal
    # de contacto que DAV elija (correo o WhatsApp), sin fingir que fue enviada.
    form_data = {
        "nombre": request.form.get("nombre", "").strip(),
        "correo": request.form.get("correo", "").strip(),
        "tipo_evento": request.form.get("tipo_evento", "").strip(),
        "mensaje": request.form.get("mensaje", "").strip(),
    }
    if not all(form_data.values()):
        return render_template("index.html", services=SERVICES, sent=False,
                               error="Completa todos los campos para preparar tu solicitud."), 400
    return render_template("index.html", services=SERVICES, sent=True)


if __name__ == "__main__":
    app.run(debug=True)

from urllib.parse import quote

from flask import Flask, redirect, render_template, request


app = Flask(__name__)

BUSINESS = {
    "phone_display": "320 757 5457",
    "phone_link": "+573207575457",
    "whatsapp_url": "https://wa.me/573207575457",
    "instagram_url": "https://www.instagram.com/djdavlogistica/",
    "instagram_handle": "@djdavlogistica",
}

SERVICES = [
    {
        "number": "01",
        "title": "Sonido Line Array e iluminación",
        "description": "Sonido e iluminación para acompañar y ambientar cada evento.",
        "tag": "SONIDO · ILUMINACIÓN",
        "symbol": "♫",
    },
    {
        "number": "02",
        "title": "Pantallas LED",
        "description": "Pantallas LED para llevar imágenes y contenido al centro de la experiencia.",
        "tag": "PANTALLAS",
        "symbol": "▣",
    },
    {
        "number": "03",
        "title": "Pistas LED",
        "description": "Pistas iluminadas para convertir la celebración en el centro de la fiesta.",
        "tag": "PISTAS",
        "symbol": "✦",
    },
    {
        "number": "04",
        "title": "Plataforma 360",
        "description": "Videos dinámicos para capturar y compartir momentos desde todos los ángulos.",
        "tag": "EXPERIENCIAS",
        "symbol": "◉",
    },
    {
        "number": "05",
        "title": "Efectos visuales",
        "description": "Efectos para sumar energía y darle un toque especial a cada momento.",
        "tag": "EFECTOS",
        "symbol": "✳",
    },
]


@app.get("/")
def home():
    return render_template("index.html", services=SERVICES, business=BUSINESS, sent=False)


@app.post("/contacto")
def contact():
    # Prepara el mensaje y abre WhatsApp; la persona confirma el envío allí.
    form_data = {
        "nombre": request.form.get("nombre", "").strip(),
        "correo": request.form.get("correo", "").strip(),
        "mensaje": request.form.get("mensaje", "").strip(),
    }
    event_types = request.form.getlist("tipos_evento")
    services = request.form.getlist("servicios")
    if not all(form_data.values()) or not event_types:
        return render_template("index.html", services=SERVICES, business=BUSINESS, sent=False,
                               error="Completa todos los campos para preparar tu solicitud."), 400
    message = "\n".join([
        "Hola DAV, quiero solicitar una cotización.",
        f"Nombre: {form_data['nombre']}",
        f"Correo: {form_data['correo']}",
        f"Tipo de evento: {', '.join(event_types)}",
        f"Servicios: {', '.join(services) if services else 'Por definir'}",
        f"Detalles: {form_data['mensaje']}",
    ])
    return redirect(f"{BUSINESS['whatsapp_url']}?text={quote(message)}")


if __name__ == "__main__":
    app.run(debug=True)

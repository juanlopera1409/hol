# DAV Logística y Eventos

Sitio web inicial hecho con Python y Flask.

## Ejecutar en Windows

1. Abre PowerShell en esta carpeta.
2. Crea y activa un entorno virtual:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instala Flask y ejecuta el sitio:

   ```powershell
   pip install -r requirements.txt
   py app.py
   ```

4. Abre http://127.0.0.1:5000 en el navegador.

El formulario valida los datos y abre WhatsApp con el tipo de evento, servicios y detalles ya escritos. La persona revisa el mensaje y pulsa Enviar en WhatsApp. Durante las pruebas, el destino es **313 777 6797**; cámbialo en `BUSINESS["whatsapp_url"]` en `app.py` antes de publicar el sitio oficialmente.

## Publicar en internet con Render

1. Sube esta carpeta a un repositorio de GitHub.
2. En Render, crea un **Web Service** y conecta ese repositorio.
3. Configura estos comandos:

   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

4. Cuando termine la publicación, Render te dará un enlace público `onrender.com` para compartir.

En el plan gratuito, la web puede tardar un poco en abrir después de un periodo sin visitas.

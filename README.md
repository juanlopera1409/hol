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

El formulario ya valida los datos y muestra una confirmación visual. Para recibir solicitudes de verdad, falta conectarlo al correo o WhatsApp oficial de DAV.

## Publicar en internet con Render

1. Sube esta carpeta a un repositorio de GitHub.
2. En Render, crea un **Web Service** y conecta ese repositorio.
3. Configura estos comandos:

   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

4. Cuando termine la publicación, Render te dará un enlace público `onrender.com` para compartir.

En el plan gratuito, la web puede tardar un poco en abrir después de un periodo sin visitas. Antes de promocionarla, conecta el formulario al correo o WhatsApp oficial: hoy solo muestra una confirmación y no entrega los mensajes.

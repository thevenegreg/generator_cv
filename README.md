# Generador de CVs ATS-Optimizado

Una aplicación web construida con Django diseñada para ayudar a los usuarios a crear, analizar y optimizar sus currículums para los Sistemas de Seguimiento de Candidatos (ATS, por sus siglas en inglés). La herramienta proporciona análisis de palabras clave en tiempo real, sugerencias de mejora y permite exportar el CV final en formatos compatibles como PDF y Word.

## ✨ Características Principales

- **Formulario Interactivo**: Un formulario completo y fácil de usar para introducir todos los detalles del CV.
- **Análisis ATS en Tiempo Real**: Analiza automáticamente el resumen profesional, la experiencia y las habilidades para identificar palabras clave relevantes para ATS.
- **Puntuación y Sugerencias**: Proporciona una puntuación de optimización ATS y sugerencias prácticas para mejorar el contenido del CV.
- **Vista Previa en Vivo**: Muestra una previsualización del CV con un formato limpio y profesional.
- **Exportación Múltiple**: Permite exportar el CV generado a formatos **PDF** y **Word (.doc)** directamente desde el navegador.
- **Modo Oscuro/Claro**: Incluye un interruptor de tema para una mejor experiencia de usuario.
- **Diseño Responsivo**: Interfaz adaptable a dispositivos móviles y de escritorio gracias a Tailwind CSS.

## 🚀 Stack Tecnológico

- **Backend**: Python, Django
- **Frontend**: HTML, Tailwind CSS, JavaScript
- **Librerías JavaScript**:
  - [jsPDF](https://github.com/parallax/jsPDF) para la generación de PDF.
  - [html2canvas](https://html2canvas.hertzen.com/) para renderizar el HTML en un canvas.
  - [FileSaver.js](https://github.com/eligrey/FileSaver.js/) para guardar archivos en el cliente.
- **Iconos**: Font Awesome

## 📂 Estructura del Proyecto

```
cv_generator/
├── cv_generator/         # Directorio principal del proyecto Django
│   ├── settings.py
│   └── urls.py
├── generator/            # Aplicación principal del generador de CVs
│   ├── migrations/
│   ├── models.py         # Archivo de modelos de Django (actualmente vacío).
│   ├── views.py          # Lógica de las vistas (formularios, API, previsualización).
│   ├── urls.py           # Rutas URL específicas de la aplicación.
│   ├── templates/generator/
│   │   ├── base.html     # Plantilla base con cabecera, pie de página y tema.
│   │   ├── index.html    # Página de inicio.
│   │   ├── cv_form.html  # Formulario para crear el CV.
│   │   └── cv_preview.html # Página de previsualización del CV.
│   └── static/generator/
│       └── js/
│           └── script.js # Scripts adicionales (actualmente para tooltips).
└── manage.py
```

## ⚙️ Instalación y Puesta en Marcha

Sigue estos pasos para ejecutar el proyecto en tu entorno local.

1.  **Clona el repositorio:**
    ```bash
    git clone <URL-DEL-REPOSITORIO>
    cd cv_generator
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # macOS / Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install Django
    ```

4.  **Aplica las migraciones de la base de datos:**
    ```bash
    python manage.py migrate
    ```

5.  **Inicia el servidor de desarrollo:**
    ```bash
    python manage.py runserver
    ```

6.  Abre tu navegador y visita `http://127.0.0.1:8000/`.

##  usage Uso de la Aplicación

1.  Navega a la página **"Crear CV"**.
2.  Rellena el formulario con tu información personal, profesional y académica.
3.  Al salir de los campos de texto "Resumen Profesional", "Experiencia Laboral" y "Habilidades", el contenido se analizará automáticamente.
4.  Revisa la puntuación ATS y las sugerencias para optimizar tu CV.
5.  Haz clic en **"Vista Previa"** para ver el resultado final.
6.  Desde la página de previsualización, puedes usar los botones para **"Exportar a PDF"** o **"Exportar a Word"**.

## 🔌 Documentación de la API

El proyecto incluye un endpoint de API para el análisis de texto.

### `POST /analyze_keywords/`

Analiza un bloque de texto en busca de una lista predefinida de palabras clave ATS.

**Cuerpo de la Petición (Request Body):**
```json
{
  "text": "Texto a analizar, como un resumen profesional o una lista de habilidades."
}
```

**Respuesta Exitosa (Success Response):**
```json
{
  "score": 8,
  "keywords": ["python", "django", "liderazgo"],
  "suggestions": ["Tu texto es bastante breve. Considera añadir más detalles."]
}
```

## 🔮 Posibles Mejoras Futuras

- **Integración con Base de Datos**: Implementar un modelo de datos (ej. `CVData`) y la lógica necesaria para permitir guardar, cargar y editar CVs.
- **Cuentas de Usuario**: Añadir autenticación para que los usuarios puedan gestionar sus propios CVs.
- **Palabras Clave Dinámicas**: Permitir al usuario pegar una descripción de trabajo para extraer palabras clave relevantes y analizar el CV en base a ellas.
- **Múltiples Plantillas**: Ofrecer diferentes plantillas de diseño para el CV.
- **Generación de Archivos en Backend**: Mover la lógica de exportación a PDF/Word al backend para mayor robustez y control, utilizando librerías como `ReportLab` o `python-docx`.

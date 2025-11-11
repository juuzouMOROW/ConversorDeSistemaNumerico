# 🔢 Conversor de Sistemas Numéricos - Django

## 📘 Descripción del Proyecto

Aplicación web desarrollada en **Django** para convertir números binarios a los sistemas **decimal**, **octal** y **hexadecimal**. Este proyecto fue creado como trabajo académico para la materia de **Arquitectura de Computadoras**.

## 👥 Información del Grupo

**Integrantes:**

* Ingris Gissell Samayoa - 202310010702
* Hadith Gissel Reyes Sierra - 202310110397
* Yudith Skarlet Rodríguez Mejía - 201330060004
* Roberto Carlos Morales Ordóñez - 202310110239
* Héctor David Bonilla Osorto - 202320110097
* Rony Josué Caballero Pineda - 201810080073
* Manuel Enrique Castro - 202130010208

**Clase:** Arquitectura de Computadoras - Tercer Parcial
**Universidad:** UTH - Universidad Tecnológica de Honduras

---

## ⚙️ Características

* Conversión de **binario a decimal**, **octal** y **hexadecimal**.
* Validación de entrada (solo caracteres 0 y 1).
* Interfaz moderna con modo oscuro.
* Diseño responsivo y accesible.
* Validación en tiempo real.
* Resultados claros y organizados.

---

## 🧠 Tecnologías Utilizadas

* **Backend:** Django 5.2.8
* **Frontend:** HTML5, CSS3, Bootstrap 5.3.2
* **Lenguaje:** Python 3.8+
* **Base de datos:** SQLite3
* **Iconos:** FontAwesome 6.0.0

---

## 📁 Estructura del Proyecto

```
proyecto_conversor/
├── conversiones/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── conversor/
│   ├── static/
│   │   └── css/
│   │       └── estilos.css
│   ├── templates/
│   │   └── conversor/
│   │       └── index.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── logica_conversion.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Instalación y Configuración

### 🔹 Prerrequisitos

* Python 3.8 o superior.
* pip (gestor de paquetes de Python).

### 🔹 Pasos de Instalación

1. **Clonar o descargar el proyecto:**

   ```bash
   cd proyecto_conversor
   ```

2. **Crear entorno virtual:**

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar dependencias:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Aplicar migraciones:**

   ```bash
   python manage.py migrate
   ```

5. **Ejecutar el servidor:**

   ```bash
   python manage.py runserver
   ```

6. **Abrir en el navegador:**

   ```
   http://127.0.0.1:8000/
   ```

---

## 📊 Uso de la Aplicación

1. Ingresar un **número binario** (solo caracteres 0 y 1).
2. Presionar el botón **"Convertir"**.
3. Visualizar los resultados en:
   * **Decimal**
   * **Octal**
   * **Hexadecimal**

---

## 🧩 Características Técnicas

### 🔸 Validaciones

* Solo caracteres 0 y 1.
* Campo obligatorio.
* Mensajes de error específicos.
* Validación en frontend y backend.

### 🔸 Métodos de Conversión

* **Binario a Decimal:** `int(binario, 2)`
* **Binario a Octal:** `oct()`
* **Binario a Hexadecimal:** `hex()`

### 🔸 Seguridad

* Protección **CSRF**.
* Validación en servidor.
* Escapado de HTML automático.

---

## 🔧 Comandos Útiles

### Crear superusuario:

```bash
python manage.py createsuperuser
```

### Verificar funcionamiento:

```bash
python manage.py check
```

### Crear migraciones:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 🚨 Solución de Problemas Comunes

### ❗ Error: `ModuleNotFoundError`

**Solución:**

```bash
pip install -r requirements.txt
```

### ❗ Error: Puerto 8000 ocupado

**Solución:**

```bash
python manage.py runserver 8001
```

### ❗ Error: Migraciones pendientes

**Solución:**

```bash
python manage.py migrate
```

---

## 📝 Notas Importantes

* Verifica la **versión de Python** (3.8+).
* Comprueba que las **dependencias** se instalaron correctamente.
* Asegúrate de ejecutar los comandos en el **directorio correcto**.
* Revisa que el **puerto 8000** esté libre.

---
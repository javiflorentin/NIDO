# NIDO - Agenda infantil

Proyecto realizado para Programación Orientada a Objetos / Desarrollo de Software.

## Descripción

NIDO es una aplicación de escritorio hecha con Python y wxPython.

Permite:

- Cargar datos básicos del niño.
- Registrar actividades, turnos, vacunas o pendientes.
- Ver una vista previa del informe.
- Generar un informe en PDF.

La aplicación no usa base de datos. Los datos se cargan durante la ejecución y luego se pueden exportar a PDF.

## Integrantes

- Javier
- Luciana
- Micaela

UNPILAR - Carrera: Desarrollo de Software

## Dependencias

Para instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el programa

```bash
python main.py
```

En Linux puede ser:

```bash
python3 main.py
```

## Estructura del proyecto

```text
main.py          -> Ventana principal y pestañas
datos_panel.py   -> Pestaña de carga de datos
agenda_panel.py  -> Pestaña de agenda
informe_panel.py -> Vista previa y botón para PDF
informe_pdf.py   -> Armado y generación del PDF
config.py        -> Colores, textos generales e integrantes
```

## Cómo subirlo a GitHub

Primero crear el repositorio vacío en GitHub.

Después, dentro de esta carpeta:

```bash
git init
git add .
git commit -m "Primera version de NIDO"
git branch -M main
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

Cada compañero puede descargarlo con:

```bash
git clone URL_DEL_REPOSITORIO
cd NOMBRE_DEL_REPOSITORIO
pip install -r requirements.txt
python main.py
```

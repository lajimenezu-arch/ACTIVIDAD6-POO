# ACTIVIDAD6-POO
# Actividad 6 - Interfaz Gráfica y Archivos de Texto (CRUD)

## Información General
- **Universidad:** Universidad Nacional de Colombia
- **Materia:** Programación Orientada a Objetos (POO) - 2026-2S
- **Nombre de la actividad:** Actividad 6 - Interfaz Gráfica y Archivos de Texto (CRUD en Python)
- **Docente:** Walter Hugo Arboleda Mazo

## Descripción del Proyecto
Este repositorio contiene la implementación en **Python** utilizando la librería gráfica `tkinter` y un enfoque de Programación Orientada a Objetos (POO) para realizar operaciones **CRUD** (**Create**, **Read**, **Update** y **Delete**) sobre un archivo de texto plano (`friendsContact.txt`), tomando como referencia la guía de manejo de archivos y operaciones CRUD de GeeksforGeeks.

La aplicación permite gestionar registros de contactos (`Nombre!Número`) mediante un formulario gráfico con los cuatro botones principales:
- **Create:** Valida los campos de nombre y número, verifica que no existan duplicados y agrega el nuevo registro en `friendsContact.txt` con el formato `Nombre!Número`.
- **Read:** Lee los registros almacenados en `friendsContact.txt`, los muestra en el área de visualización de la interfaz y permite buscar un contacto específico por nombre.
- **Update:** Localiza un contacto existente por nombre y actualiza su número en el archivo de texto.
- **Delete:** Elimina del archivo de texto el contacto correspondiente al nombre indicado.

## Estructura del Repositorio
```text
├── crud_contactos.py          # Código fuente con clases Contacto, GestorContactos y VentanaCRUD
├── friendsContact.txt         # Archivo de texto plano donde se persisten los registros (Nombre!Número)
├── diagrama_clases.png        # Diagrama de clases UML del sistema
├── diagrama_casos_de_uso.png  # Diagrama de casos de uso del sistema
└── README.md                  # Documentación general del proyecto

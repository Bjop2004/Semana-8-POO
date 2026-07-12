# 📌 Sistema de Gestión de Restaurante (POO)

## 👤 Autor
Brandon Ortiz – Universidad Estatal Amazónica (UEA)

## 📖 Descripción
Proyecto de la **Semana 7** de Programación Orientada a Objetos.  
Implementa un sistema modular de gestión de restaurante en Python, aplicando:

- Constructores (`__init__`)
- Encapsulación con `@property` y `@setter`
- Uso de `@dataclass`
- Polimorfismo mediante el método `mostrar_informacion()`
- Arquitectura modular por capas
- Menú interactivo en consola para registrar, listar y buscar productos y clientes

---

## 📂 Estructura del proyecto
SEMANA 7/  
└── Tarea-Semana-6-POO/  
  └── restaurante_app/  
    ├── modelos/  
    │   ├── __init__.py  
    │   ├── cliente.py   ←  @dataclass y polimorfismo   
    │   └── producto.py    ← @property y @setter
    ├── servicios/  
    │   ├── __init__.py  
    │   └── restaurante.py ← Clase de servicio  
    ├── main.py            ← Menú interactivo  
    └── README.md  

---

## 📜 Menú interactivo
El archivo `main.py` presenta el siguiente menú:

SISTEMA DE RESTAURANTE
========================================

1. Registrar producto

2. Listar productos

3. Buscar producto

4. Registrar cliente

5. Listar clientes

6. Buscar cliente

7. Salir

Cada opción permite ingresar datos por consola, crear objetos y gestionarlos en el sistema.

---

# 📌 Sistema de Gestión de Restaurante (POO) – Semana 8

## 👤 Autor
Brandon Ortiz – Universidad Estatal Amazónica (UEA)

## 📖 Descripción
Proyecto correspondiente a la **Semana 8** de la asignatura **Programación Orientada a Objetos (POO)**.  
El objetivo es mejorar el sistema `restaurante_app` aplicando los principios **SOLID**:

- **SRP (Responsabilidad Única):** cada clase cumple una función específica.  
- **OCP (Abierto/Cerrado):** el sistema se amplía con nuevas clases (ej. Bebida) sin modificar la lógica general.  
- **LSP (Sustitución de Liskov):** una Bebida puede usarse como Producto sin alterar el comportamiento esperado.

El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo en consola.

---

## 📂 Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── init.py
│   ├── bebida.py      ← Clase hija de Producto
│   ├── cliente.py        ← Clase Cliente
│   └── producto.py       ← Clase base Producto
├── servicios/
│   ├── init.py
│   └── restaurante.py   ← Servicio principal
└── main.py              ← Menú interactivo

# 📚 Sistema de Gestión de Biblioteca

Proyecto desarrollado como ejemplo práctico para reforzar los conceptos fundamentales de la **Programación Orientada a Objetos (POO)** utilizando **Python**.

El sistema simula una pequeña biblioteca donde es posible registrar **libros**, **estudiantes** y **bibliotecarios** mediante un menú por consola. Su propósito principal es demostrar cómo aplicar correctamente los principios fundamentales de la Programación Orientada a Objetos dentro de un proyecto organizado y con buenas prácticas de programación.

---

# 🎯 Objetivos de aprendizaje

Durante el desarrollo de este proyecto se aplican los siguientes conceptos:

- Definición de clases y objetos.
- Uso del constructor `__init__()`.
- Definición de atributos y métodos.
- Modularidad mediante la organización del proyecto.
- Herencia.
- Encapsulación.
- Polimorfismo.
- Buenas prácticas de programación en Python.

---

# 📁 Estructura del proyecto

```text
biblioteca_app/
│
├── main.py
│
├── modelos/
│   ├── usuario.py
│   ├── estudiante.py
│   ├── bibliotecario.py
│   └── libro.py
│
└── servicios/
    └── biblioteca.py
```

El proyecto se encuentra organizado en capas para facilitar la lectura, mantenimiento y escalabilidad del código.

---

# 📂 Modelos

La carpeta **modelos** contiene las clases que representan las entidades principales del sistema.

- **Usuario:** clase padre.
- **Estudiante:** hereda de la clase Usuario.
- **Bibliotecario:** hereda de la clase Usuario.
- **Libro:** representa un libro dentro de la biblioteca.

Cada clase define sus propios atributos y métodos, representando objetos del mundo real.

---

# ⚙️ Servicios

La carpeta **servicios** contiene la lógica principal del sistema.

La clase **Biblioteca** administra la información de los libros y usuarios registrados durante la ejecución del programa.

Entre sus responsabilidades se encuentran:

- Registrar libros.
- Registrar estudiantes.
- Registrar bibliotecarios.
- Mostrar la información almacenada.

---

# 🚀 Punto de entrada

El archivo **main.py** representa el punto de inicio del programa.

Desde este archivo se:

- Muestra el menú principal.
- Solicita información al usuario.
- Crea los objetos correspondientes.
- Llama a los métodos definidos en la clase `Biblioteca`.

La ejecución del sistema inicia mediante:

```python
if __name__ == "__main__":
    main()
```

Esta estructura corresponde a una buena práctica de programación en Python, ya que permite reutilizar el archivo desde otros módulos sin ejecutar automáticamente el programa.

---

# 🧩 Conceptos de Programación Orientada a Objetos

## 📌 Clases y Objetos

Cada entidad del sistema se representa mediante una clase.

Durante la ejecución del programa se crean objetos a partir de estas clases para almacenar información específica de cada libro, estudiante o bibliotecario.

---

## 📌 Herencia

La herencia permite reutilizar atributos y métodos entre clases relacionadas.

En este proyecto se implementa la siguiente jerarquía:

```text
Usuario
├── Estudiante
└── Bibliotecario
```

Las clases **Estudiante** y **Bibliotecario** heredan las características de la clase **Usuario**, evitando duplicar código y facilitando la reutilización.

---

## 📌 Encapsulación

La encapsulación protege la información interna de un objeto evitando el acceso directo desde el exterior.

En este proyecto el atributo:

```python
__correo
```

es privado.

Su acceso se realiza únicamente mediante los métodos:

```python
obtener_correo()
cambiar_correo()
```

Esto permite controlar cómo se consulta y modifica la información del objeto.

---

## 📌 Polimorfismo

El polimorfismo permite que distintos objetos respondan de forma diferente utilizando el mismo método.

En este proyecto tanto **Estudiante** como **Bibliotecario** implementan el método:

```python
mostrar_informacion()
```

Cuando la clase `Biblioteca` recorre la lista de usuarios:

```python
for usuario in self.usuarios:
    usuario.mostrar_informacion()
```

Python identifica automáticamente el tipo de objeto almacenado en la lista y ejecuta el método correspondiente.

Esto significa que un mismo mensaje (`mostrar_informacion()`) produce diferentes resultados dependiendo del objeto que lo recibe.

---

# 🛠️ Tecnologías utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub

---

# 📖 Orden recomendado para estudiar el proyecto

Para comprender correctamente la estructura del sistema se recomienda revisar los archivos en el siguiente orden:

1. `usuario.py`
2. `estudiante.py`
3. `bibliotecario.py`
4. `libro.py`
5. `biblioteca.py`
6. `main.py`

Este orden permite comprender progresivamente cómo se aplican los conceptos de Programación Orientada a Objetos.

---

# ▶️ Ejecución del proyecto

1. Abrir el proyecto en Visual Studio Code.
2. Ejecutar el archivo `main.py`.
3. Seleccionar una opción del menú.
4. Registrar libros, estudiantes y bibliotecarios.
5. Visualizar la información almacenada.

---

# 🎓 Conclusión

Este proyecto fue desarrollado con fines académicos para demostrar la aplicación de los principios fundamentales de la Programación Orientada a Objetos utilizando Python.

A través de este ejemplo se puede observar cómo la **herencia**, la **encapsulación** y el **polimorfismo** permiten construir aplicaciones organizadas, reutilizables y fáciles de mantener, siguiendo una arquitectura modular basada en **Modelos**, **Servicios** y un **Punto de Entrada**.

---

## 👨‍💻 Autor

**DevoxLink**
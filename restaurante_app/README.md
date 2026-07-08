# Sistema de Gestión de Restaurante - Proyecto POO

## 1. Estudiante
Chini Sisa Tunay Grefa 

## 2. Descripción del Proyecto
Este sistema ha sido desarrollado como parte de la asignatura de **Programación Orientada a Objetos**. Su propósito es gestionar las operaciones básicas de un restaurante (registro, listado y búsqueda de productos y clientes) mediante una estructura modular. El software hace énfasis en la correcta implementación de la POO, garantizando la integridad de los datos y una organización del código escalable.

## 3. Arquitectura del Proyecto
El proyecto sigue una arquitectura por capas para separar la lógica de negocio de la estructura de los datos:

* **`modelos/`**: Capa de datos donde se definen las entidades.
    * `producto.py`: Clase `Producto` que utiliza el **constructor tradicional (`__init__`)** para la inicialización y aplica **decoradores `@property` y `@setter`** para el control de acceso y validación de atributos (precio > 0, nombre no vacío).
    * `cliente.py`: Clase `Cliente` implementada mediante **`@dataclass`**, aprovechando la sintaxis moderna de Python para reducir código repetitivo.
* **`servicios/`**: Capa lógica encargada de la administración.
    * `restaurante.py`: Clase `Restaurante` que actúa como servicio central, gestionando las listas en memoria y los métodos de búsqueda y registro.
* **`main.py`**: Interfaz de usuario que coordina la interacción mediante un menú de consola y la creación dinámica de objetos.

## 4. Conceptos Técnicos Aplicados
* **Constructores**: Uso riguroso de `__init__` para definir el estado inicial de los productos.
* **Encapsulamiento**: Control de atributos mediante decoradores de propiedad, asegurando que el estado del objeto no sea corrompido por entradas inválidas.
* **Modularidad**: Organización estricta mediante paquetes y archivos `__init__.py`, permitiendo importaciones limpias entre archivos.
* **Interacción Dinámica**: Transformación de `input()` del usuario en instancias de clases, permitiendo que la persistencia en memoria sea totalmente interactiva.

## 5. Instrucciones de Instalación y Ejecución
1.  Asegúrese de tener instalado **Python 3.x**.
2.  Clone este repositorio en su máquina local.
3.  Acceda a la carpeta raíz `restaurante_app/` desde la terminal.
4.  Ejecute el programa con el siguiente comando:
    ```bash
    python main.py
    ```

## 6. Reflexión
La implementación de este sistema evidencia la importancia de la POO al momento de crear aplicaciones escalables. Al utilizar decoradores como `@property` y `@setter`, no solo protegemos los datos, sino que hacemos el código más mantenible. La creación de objetos dinámicos —a diferencia de trabajar con valores predefinidos— es el primer paso necesario para entender cómo funcionan los sistemas de gestión de bases de datos y aplicaciones de nivel empresarial.
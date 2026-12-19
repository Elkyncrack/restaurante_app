# Sistema Básico de Gestión de Restaurante (POO en Python)

**Nombre:** Elkyn Indio Rivera  
**Asignatura:** Programación Orientada a Objetos - Semana 4  

## Descripción del sistema desarrollado

Este proyecto implementa un sistema modular de gestión para un restaurante utilizando Programación Orientada a Objetos (POO) en Python. Permite registrar platos y bebidas en el menú, inscribir clientes y gestionar pedidos calculando automáticamente el valor total a pagar.

## Explicación de la estructura del proyecto

El proyecto sigue una arquitectura modular dividida por responsabilidades dentro de la carpeta `restaurante_app/`:

* **modelos/producto.py:** Contiene la clase `Producto`, encargada de representar cada plato o bebida del restaurante con sus atributos (`codigo`, `nombre`, `precio`, `categoria`) y su representación en texto (`__str__`).
* **modelos/cliente.py:** Contiene la clase `Cliente`, responsable de modelar la información de los consumidores (`cedula`, `nombre`, `telefono`).
* **servicios/restaurante.py:** Contiene la clase `Restaurante`, que actúa como capa de servicio para administrar las colecciones de productos, clientes y pedidos, además de calcular totales y mostrar reportes en consola.
* **main.py:** Es el punto de entrada del programa. Importa las clases desde los paquetes `modelos` y `servicios`, instancia los objetos y ejecuta el flujo completo de demostración.

## Reflexión sobre la modularización y separación de responsabilidades

Separar el código en módulos (`modelos` para las entidades de datos y `servicios` para la lógica de negocio) evita concentrar toda la programación en un solo archivo extenso. Esta organización facilita encontrar y corregir errores rápidamente, permite reutilizar las clases `Producto` o `Cliente` en futuros módulos (como facturación o inventario) y hace que el código sea mucho más limpio, escalable y fácil de mantener.

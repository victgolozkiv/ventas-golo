# Sistema de Ventas - Tiendita Mexicana

Sistema de punto de venta (POS) diseñado para pequeñas tiendas de abarrotes o tienditas mexicanas. Permite gestionar ventas, inventario y generar reportes de manera sencilla.

## Características Principales

- **Gestión de Ventas**: Registro rápido de ventas con cálculo automático de totales y cambio.
- **Control de Inventario**: Administración de productos con seguimiento de existencias.
- **Corte de Caja**: Reportes diarios de ventas con totales y resúmenes.
- **Sistema de Alertas**: Notificaciones de inventario bajo o agotado.
- **Interfaz Intuitiva**: Fácil de usar, diseñada para ser accesible para cualquier usuario.

## Requisitos

- Python 3.6 o superior
- Módulos de Python:
  - tkinter
  - json
  - datetime
  - os

## Instalación

1. Clona o descarga este repositorio en tu computadora.
2. Asegúrate de tener Python instalado.
3. Instala los requisitos si es necesario:
   ```
   pip install -r requirements.txt
   ```
4. Ejecuta el archivo principal:
   ```
   python main.py
   ```

## Uso

### Pestaña de Ventas
- Busca productos por código o nombre.
- Especifica la cantidad y agrega al carrito.
- Calcula el cambio automáticamente al ingresar el efectivo.
- Genera tickets de venta.

### Pestaña de Inventario
- Agrega nuevos productos con códigos únicos.
- Edita o elimina productos existentes.
- Visualiza el inventario actual con búsqueda rápida.

### Pestaña de Corte de Caja
- Selecciona una fecha para ver el reporte de ventas.
- Visualiza el total de ventas, número de transacciones y productos vendidos.
- Revisa el historial de ventas del día.

### Pestaña de Alertas
- Configura el nivel de inventario mínimo deseado.
- Recibe notificaciones cuando los productos estén por agotarse.
- Identifica rápidamente los productos críticos.

## Estructura de Archivos

- `main.py`: Archivo principal de la aplicación.
- `productos.json`: Base de datos de productos (se crea automáticamente si no existe).
- `ventas.json`: Registro de todas las ventas realizadas.
- `README.md`: Este archivo de documentación.

## Personalización

Puedes personalizar los productos iniciales modificando el archivo `productos.json` con tus propios artículos, precios y cantidades.

## Soporte

Para soporte o reporte de errores, por favor abre un issue en el repositorio o contacta al desarrollador.

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

¡Gracias por usar el Sistema de Ventas de Tiendita Mexicana! 🛒🇲🇽

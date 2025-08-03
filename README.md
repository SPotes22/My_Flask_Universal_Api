# API Flask Segura - Green X Connector

Esta API desarrollada en Flask sirve como puente entre una aplicación Django tipo marketplace y una base de datos externa que almacena información crítica de usuarios, productos y transacciones.

## ¿Por qué es *universal_template* ?

- Separación clara por capas (configuración, modelos, controladores).
- Compatible con integraciones modernas vía REST.
- Control centralizado de configuración y DB.
- Ideal para microservicios backend.
- Soporta autenticación y control de sesiones.
- Incluye endpoints preconfigurados para probar en Insomnia (`.har`).

##  Cumplimiento con PCI DSS

Esta API sigue buenas prácticas asociadas con el estándar PCI DSS:

- Acceso autenticado (control de sesiones).
- Protección de datos sensibles (variables de entorno, rutas protegidas).
- Uso de métodos seguros (`POST`, `PUT`, `DELETE` controlados).
- Separación de funciones por archivos (mínimo privilegio).
- Registros que pueden adaptarse para auditoría.

##  Cumplimiento con ISO/IEC 27002

El diseño también se alinea con controles de seguridad sugeridos por ISO/IEC 27002:

- Control de acceso lógico.
- Protección contra código malicioso.
- Buenas prácticas en desarrollo seguro.
- Gestión de configuraciones y control de cambios.
- Soporte para trazabilidad y logs.

##  Instalación

```bash
git clone https://github.com/SPotes22/My_Flask_Universal_Api.git
cd api_flask2
python3 -m venv env
pip install -r requirements.txt
python run.py
```

Los endpoints y json estan el .har (usado en insomnia)

# Proyecto final de Cloud Computing

Aplicación web para publicar **wishes** (deseos): cada wish tiene un nombre, un mensaje y un UUID generado por el backend. El sitio permite crear wishes, listarlos y buscar uno por UUID.

El proyecto tiene dos partes independientes:

- [`python-dynamodb/`](./python-dynamodb): API REST serverless hecha con Flask sobre AWS Lambda, expuesta con API Gateway y persistida en DynamoDB.
- [`front-estatic/`](./front-estatic): sitio estático construido con Astro que consume la API desde el navegador.

```text
Navegador (Astro, dist/)
        │  fetch JSON
        ▼
API Gateway  →  Lambda (Flask + serverless-wsgi)  →  DynamoDB
```

La URL de la API desplegada se configura en `front-estatic/src/lib/api.ts`. Cada carpeta tiene su propio README con la arquitectura y los comandos de despliegue o construcción.

## Integrantes

- Ricardo Medina Herrera —
- Juan Diego Duque —

# Diagrama de arquitectura

## Archivos

- `arquitectura.drawio`: se abre en [diagrams.net](https://app.diagrams.net) con *File → Open from → Device* (o arrastrando el archivo). Desde ahí se exporta a PNG/PDF para el documento técnico.
- `arquitectura.mmd`: versión en Mermaid; se puede pegar en [mermaid.live](https://mermaid.live) o directamente en un Markdown de GitHub.

## Flujo

1. El usuario abre el sitio: el bucket S3 sirve el HTML/CSS/JS generado por Astro (`astro build` → `dist/`).
2. Desde el navegador se hacen llamadas `fetch` a la API Gateway (`src/lib/api.ts`), con CORS habilitado.
3. API Gateway envía cualquier método/ruta `/wishes*` a la Lambda `api` (Flask + `serverless-wsgi`).
4. La Lambda usa su rol IAM para leer/escribir la tabla DynamoDB `wishes-table-dev` (clave primaria `wishUUID`).
5. La Lambda envía logs y métricas a CloudWatch.

Las líneas discontinuas representan permisos IAM y logging, no tráfico HTTP.

## Notas

- Todos los servicios están en una sola cuenta AWS, así que no hay integración cross-account: IAM, CloudWatch, la calculadora de costos y el video se muestran desde la misma consola.
- No se incluye VPC: API Gateway, Lambda, DynamoDB, S3 y CloudWatch son servicios administrados y no requieren una red propia para este flujo. Si finalmente se decide cumplir el requisito de VPC del PDF, se agrega un bloque separado (VPC + subred pública + EC2) sin cambiar el flujo HTTP descrito arriba.

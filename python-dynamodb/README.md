# Backend serverless: Flask + DynamoDB

API para crear, listar y consultar wishes. Está escrita en Python con Flask y se despliega en AWS con Serverless Framework.

## Arquitectura

- **API Gateway** enruta `ANY /` y `ANY /{proxy+}` hacia una sola función Lambda, con CORS habilitado.
- **Lambda** (`python3.14`, `arm64`) ejecuta la app Flask de `app.py` mediante el plugin `serverless-wsgi`. Las dependencias de `requirements.txt` se empaquetan durante el deploy.
- **DynamoDB** guarda los wishes en la tabla `wishes-table-<stage>`, con facturación por petición (`PAY_PER_REQUEST`) y `wishUUID` como clave primaria.
- El nombre de la tabla se pasa a la función en la variable `WISHES_TABLE`; el rol IAM de la Lambda tiene permisos de lectura y escritura sobre esa tabla.

Endpoints:

| Método | Ruta | Descripción |
| --- | --- | --- |
| `POST` | `/wishes` | Crea un wish con `{ "name": "...", "wish": "..." }` y devuelve su `wishUUID`. |
| `GET` | `/wishes` | Devuelve `{ "items": [...] }`. |
| `GET` | `/wishes/{wishUUID}` | Devuelve un wish o `404` si no existe. |

`app.py` valida que `name` no supere 40 caracteres y `wish` no supere 500.

## Despliegue

Requisitos: Node.js, Python 3.14, credenciales de AWS configuradas y acceso a la organización de Serverless indicada en `serverless.yml` (`cloudcomputingproyecto2`).

Desde esta carpeta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
npm install
npx serverless deploy --stage dev --region us-east-1
```

En macOS/Linux el entorno se activa con `source .venv/bin/activate`. El deploy imprime el endpoint de API Gateway; cópialo en `API_BASE_URL` dentro de `front-estatic/src/lib/api.ts` antes de construir el front-end.

Para eliminar todos los recursos creados (incluida la tabla y sus datos):

```powershell
npx serverless remove --stage dev --region us-east-1
```

> Nota: `test/smoke.mjs` y parte de los metadatos heredados del ejemplo original todavía hacen referencia a `/users`; no corresponden a los endpoints `/wishes` de esta API.

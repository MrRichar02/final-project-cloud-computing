# Front-end estático: Astro

Sitio web de la aplicación de wishes. Es un proyecto Astro en modo estático: no necesita un servidor Node en producción, genera archivos HTML, CSS y JS que se pueden servir desde cualquier hosting estático.

## Arquitectura

- `src/pages/`: páginas `/`, `/crear`, `/wishes` y `/buscar`.
- `src/layouts/Layout.astro`: encabezado, navegación y estilos compartidos.
- `src/lib/api.ts`: funciones `crearWish`, `listarWishes` y `obtenerWish`. Todas usan `fetch` contra `API_BASE_URL`, la URL del API Gateway desplegado.
- `public/`: archivos estáticos, como el logo, que se copian tal cual al resultado de la build.
- `astro.config.mjs`: define `output: 'static'`, por lo que `astro build` genera el sitio en `dist/`.

El navegador consume directamente la API REST; el backend ya habilita CORS en API Gateway y Flask.

## Desarrollo y build

Requisito: Node.js. Desde esta carpeta:

```powershell
npm install
npm run dev      # servidor local de desarrollo
npm run build    # genera el sitio en dist/
npm run preview  # vista previa local de dist/
```

Si el backend se desplegó con otra URL, actualiza `API_BASE_URL` en `src/lib/api.ts` antes de ejecutar `npm run build`.

## Publicación

Sube el contenido de `dist/` a un hosting estático, por ejemplo S3 + CloudFront, GitHub Pages, Netlify o Vercel. No edites `dist/` directamente: es un artefacto generado por `npm run build`.

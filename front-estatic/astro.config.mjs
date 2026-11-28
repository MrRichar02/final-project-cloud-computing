import { defineConfig } from 'astro/config';

export default defineConfig({
  // Modo estático: `astro build` genera solo archivos en dist/
  output: 'static',
  // Evita que aparezca la barra de desarrollo de Astro en el navegador.
  devToolbar: { enabled: false },
});

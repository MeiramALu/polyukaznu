import { defineConfig } from 'vite'
import * as path from "path";

export default defineConfig({
  // ВАЖНО: Указываем Vite, что наши исходники лежат здесь.
  // Все пути в браузере будут строиться от этой папки.
  root: path.resolve('./pages/static/src'),
  base: '/static/',

  server: {
    host: 'localhost',
    port: 5173,
    open: false,
    watch: {
      usePolling: true,
      disableGlobbing: false,
    },
  },

  resolve: {
    extensions: ['.js'],
  },

  build: {
    outDir: path.resolve('./pages/static/dist'),
    assetsDir: '',
    manifest: true,
    emptyOutDir: true,
    target: 'es2015',
    rollupOptions: {
      input: {
        main: path.resolve('./pages/static/src/js/main.js'),
        style: path.resolve('./pages/static/src/css/style.css'),
      },
      output: {
        chunkFileNames: undefined,
      },
    },
  },
})


// vite.config.js
import { defineConfig } from "vite";

export default defineConfig({
  base: "/static/",

  build: {
    outDir: "core/static/dist",
    emptyOutDir: true,
    manifest: true,
    rollupOptions: {
      input: "core/static/src/js/main.js",
    },
  },
  server: {
    port: 5173,
  },
});
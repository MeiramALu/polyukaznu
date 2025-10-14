// tailwind.config.js
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./core/templates/**/*.html",
    "./**/templates/**/*.html",
    "./core/static/**/*.js",
    "./**/static/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#006B5B",
        accent: "#800020",
      },
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui"],
        heading: ["Montserrat", "ui-sans-serif", "system-ui"],
      },
    },
  },
  plugins: [],
};

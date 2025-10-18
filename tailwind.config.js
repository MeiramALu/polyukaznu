/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
      './pages/templates/**/*.html',
      './pages/static/src/js/**/*.js',
  ],
  theme: {
    extend: {
        colors: {
            'primary': '#800020', // Бордовый - для кнопок и акцентов
            'accent': '#006B5B',  // Зеленый - для иконок и заголовков
        },
        fontFamily: {
            sans: ['Inter', 'sans-serif'],
        },
    },
  },
  plugins: [
      require('@tailwindcss/forms'),
  ],
}

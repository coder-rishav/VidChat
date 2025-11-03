/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    '../templates/**/*.html',
    '../../templates/**/*.html',
    '../../accounts/templates/**/*.html',
    '../../chat/templates/**/*.html',
    '../../videocall/templates/**/*.html',
  ],
  theme: {
    extend: {
      colors: {
        'primary': '#128C7E',
        'secondary': '#25D366',
        'dark': '#075E54',
      },
    },
  },
  plugins: [],
}

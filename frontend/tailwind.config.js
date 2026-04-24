/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#b91c1c', // Moroccan red
          dark: '#991b1b',
        },
        secondary: {
          DEFAULT: '#d97706', // Ochre/Gold
        }
      }
    },
  },
  plugins: [],
}

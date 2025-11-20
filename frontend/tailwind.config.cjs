/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        "eqx-bg": "#020617",
        "eqx-surface": "rgba(15,23,42,0.9)",
        "eqx-accent": "#a855f7",
        "eqx-accent-soft": "#7dd3fc",
      },
      boxShadow: {
        glass: "0 10px 40px rgba(15,23,42,0.7)",
      },
      borderRadius: {
        xl: "1.25rem",
      },
    },
  },
  plugins: [],
};

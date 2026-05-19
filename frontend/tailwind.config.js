export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        surface: "#101826",
        panel: "#172033",
        accent: "#18c6a7",
        warning: "#f59e0b",
        danger: "#ef4444"
      },
      boxShadow: {
        glow: "0 0 0 1px rgba(24, 198, 167, 0.16), 0 18px 55px rgba(0, 0, 0, 0.35)"
      }
    }
  },
  plugins: []
};


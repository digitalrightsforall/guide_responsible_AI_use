module.exports = {
  darkMode: 'class',
  content: [
    './site/*.html',
    './site/js/layout-config.js',
    './site/js/layout.js',
    './site/js/guide.js',
    './site/js/library.js',
    './site/js/incidents.js',
    './scripts/build-guide.js'
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          DEFAULT: '#5e40e0',
          dim: '#5130d4',
          container: '#c3b8ff',
        },
        secondary: {
          DEFAULT: '#455e93',
          container: '#d8e2ff',
        },
        tertiary: {
          DEFAULT: '#715e00',
          container: '#fdd400',
        }
      }
    }
  }
};

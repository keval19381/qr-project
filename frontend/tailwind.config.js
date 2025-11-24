/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          dark: '#49225B',    // Very dark, muted purple
          DEFAULT: '#6E3482', // Strong medium-dark violet
          light: '#A56ABD',   // Soft pastel lavender
        },
        secondary: {
          dark: '#49225B',    // Very dark, muted purple
          DEFAULT: '#6E3482', // Strong medium-dark violet
          light: '#A56ABD',   // Soft pastel lavender
        },
        accent: {
          dark: '#7B18F4',     // Dark neon purple
          DEFAULT: '#9333EA',  // Neon purple
          light: '#A86CF5',    // Light neon purple
        },
        background: {
          light: '#E7DBEF',   // Very light, washed lavender
          DEFAULT: '#F5EBFA', // Nearly white lavender-tint
        },
        status: {
          ontime: '#10B981',   // Green for on time
          late: '#F59E0B',     // Amber for late
          verylate: '#EF4444', // Red for very late
          absent: '#6B7280',   // Gray for absent
        }
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        display: ['Manrope', 'sans-serif'],
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
      }
    },
  },
  plugins: [],
} 
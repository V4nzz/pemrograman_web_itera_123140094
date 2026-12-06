import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Konfigurasi Vite dan Vitest untuk lingkungan React + jsdom
export default defineConfig({
  plugins: [react()],
  test: {
    globals: true,
    environment: 'jsdom',
    setupFiles: './src/setupTests.js',
  },
});


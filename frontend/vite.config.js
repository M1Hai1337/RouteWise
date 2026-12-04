import { fileURLToPath, URL } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
  },
  server: {
    port: 5173,
    // In Docker the backend is reachable as "backend"; locally it's 127.0.0.1.
    proxy: {
      '/api': process.env.API_PROXY_TARGET || 'http://127.0.0.1:8000',
      '/admin': process.env.API_PROXY_TARGET || 'http://127.0.0.1:8000',
    },
    watch: {
      usePolling: process.env.VITE_USE_POLLING === 'true',
    },
  },
})

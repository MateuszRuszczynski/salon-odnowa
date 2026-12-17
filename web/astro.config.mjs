// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: 'https://odnowa.pl',
  vite: {
    plugins: [tailwindcss()],
    // `npm run dev` przekazuje /api do FastAPI
    server: { proxy: { '/api': 'http://127.0.0.1:8000' } },
  },
});

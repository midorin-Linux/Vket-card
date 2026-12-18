import { defineConfig } from 'astro/config';
import { AstroPWAIntegration as AstroPWA } from '@vite-pwa/astro';
import { profile } from './src/data/profile';

export default defineConfig({
  site: profile.site,
  integrations: [
    AstroPWA({
      registerType: 'autoUpdate',
      injectRegister: false, // index.astro で手動登録
      manifest: {
        name: profile.name,
        short_name: profile.name,
        description: profile.tagline,
        lang: 'ja',
        start_url: '/',
        display: 'standalone',
        theme_color: '#0b0d10',
        background_color: '#0b0d10',
        icons: [
          { src: '/icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: '/icons/icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: '/icons/maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      generateSW: {
        navigateFallback: '/',
        globPatterns: ['**/*.{html,css,js,svg,png,webp,avif,woff2,ico}'],
        globIgnores: ['og.png'],
      },
    }),
  ],
});

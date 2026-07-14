import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({
    plugins: [
        react(),
        {
            name: 'spa-fallback',
            configureServer: function (server) {
                server.middlewares.use(function (req, _res, next) {
                    if (!req.url || req.method !== 'GET') {
                        return next();
                    }
                    var pathname = req.url.split('?')[0];
                    var isApiPath = pathname.startsWith('/api') || pathname === '/health';
                    var isAssetRequest = pathname.startsWith('/@') || pathname.includes('.') || pathname.startsWith('/src') || pathname.startsWith('/node_modules');
                    if (!isAssetRequest && !isApiPath) {
                        req.url = '/index.html';
                    }
                    next();
                });
            }
        }
    ],
    server: {
        port: 5173,
        host: '127.0.0.1',
        open: false
    }
});

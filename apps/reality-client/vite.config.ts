import{defineConfig}from'vite';export default defineConfig({base:process.env.GITHUB_PAGES==='true'?'/interactive-3d-campus/':'/',build:{assetsDir:'assets',sourcemap:true}});

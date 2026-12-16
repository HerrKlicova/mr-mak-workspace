# Wiki de MUNDO VIVO

Wiki visual del juego dentro del workspace de Mr. Mak. Se abre desde la pestaña **Wiki** de la tarjeta MUNDO VIVO, o directamente con `wiki/index.html`.

- **Escritor:** [Claude]. Un escritor por ruta: si quieres un cambio, díselo a Claude o apúntalo en `CHANGELOG.md`, `DECISIONES.md` o `TAREAS-CODEX.md`.
- **Qué se rellena solo:** *Decisiones*, *DevLog* y el tablero de Codex y los costes de *Equipo* se leen de `DECISIONES.md`, `CHANGELOG.md`, `TAREAS-CODEX.md` y `COSTES-3D.md` cada vez que se reconstruye.
- **Reconstruir:** desde la carpeta `2026-12-11_mundo-vivo`, `python wiki/_src/build.py` (Python 3, sin dependencias). Reescribe todos los `wiki/*.html` y `wiki/_src/wiki-index.js` (el buscador).
- **Dónde está el contenido:** `wiki/_src/content_world.py`, `content_design.py`, `content_prod.py`, `content_dev.py`. Estilo en `wiki.css`, comportamiento en `wiki.js`.
- **Imágenes nuevas:** `assets/flujo-3d/` (capturas del lienzo de Tripo y vídeos de referencia). El resto usa `assets/` tal cual.
- **Tema:** estilo 5 (cel-shaded, cobre y tierra, magia ámbar y cian), con `data-mak-theme="custom"` y los estilos compartidos `report.css` y `report.js` (visor de imágenes con zoom y descarga).

## Visor 3D

`wiki/visor-3d.html` muestra los `.glb`/`.gltf` que haya en `assets/` (se buscan al ejecutar `build.py`) y deja arrastrar cualquier `.glb`. Usa `model-viewer` de Google (Apache 2.0) copiado en `_src/vendor/`, sin internet. No abre `.fbx` ni `.blend`.

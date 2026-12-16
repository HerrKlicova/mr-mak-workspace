/* MUNDO VIVO wiki · visor 3D (model-viewer, sin red). [Claude] */
(async () => {
  const $ = id => document.getElementById(id), mv = $('vzv');
  if (!mv) return;
  const Viewer = await customElements.whenDefined('model-viewer');
  Viewer.meshoptDecoderLocation = new URL('_src/vendor/meshopt_decoder.js', document.baseURI).href;
  const stage = mv.closest('.vz-stage'), list = $('vzlist');
  let objectUrl = null, name = '';
  const show = (el, on) => { el.hidden = !on; };
  const fmt = n => (n >= 10 ? n.toFixed(1) : n.toFixed(2)).replace('.', ',');

  // [Codex] Biblioteca del visor. El generador sigue descubriendo los GLB.
  function organizarBiblioteca() {
    const rows = [...list.querySelectorAll('.vz-model')];
    if (!rows.length) return;
    const sections = ['Animaciones', 'Personajes', 'Piezas', 'Assets'];
    const names = {
      Hald_FlowHMR: 'Marcha', Hald_Walk_QA: 'Marcha anterior',
      Hald_Rig_QA: 'Rig de prueba', SK_Hald_Multitud_LOD1: 'Multitud · LOD 1',
      SK_Hald_Multitud_LOD2: 'Multitud · LOD 2',
      A_Humano_GuardiaAdelante: 'Guardia · Avance', A_Humano_GuardiaAtras: 'Guardia · Retroceso',
      A_Humano_GuardiaIzquierda: 'Guardia · Izquierda', A_Humano_GuardiaDerecha: 'Guardia · Derecha',
      Ascua_Manual_PBR: 'Ascua · Manual', Ascua_Tripo_PBR: 'Ascua · Tripo'
    };
    const normalize = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[_/.-]+/g, ' ');
    const items = rows.map(row => {
      const path = row.dataset.src;
      const key = path.split('/').pop().replace(/\.gl(?:tf|b)$/i, '');
      const part = key.match(/^SK_Hald_(.+)_(color|raw|Eugenio|Multiview)$/i);
      const section = /^(A_|Human[ao]_Trabajo_|Hald_(FlowHMR|Walk_QA)$)/i.test(key) || /\/animaciones\//i.test(path)
        ? 'Animaciones' : part ? 'Piezas' : /\/personajes\//i.test(path) ? 'Personajes' : 'Assets';
      const label = names[key] || (part ? part[1].replace('Cinturon', 'Cinturón') :
        key.replace(/^A_Humano_/, '').replace(/_/g, ' ').replace(/([a-z])([A-Z])/g, '$1 $2'));
      const owner = path.includes('/soldado_hald/') ? 'Hald' : '';
      const variant = part ? ({color:'Color', raw:'Original'}[part[2]] || part[2]) :
        key === 'Hald_FlowHMR' ? 'FlowHMR' : key === 'Hald_Walk_QA' ? 'GVHMR' :
        key.startsWith('ARQ_Hald_') ? 'Prototipo' : key.endsWith('_PBR') ? 'PBR' : '';
      const subtitle = [owner, variant].filter(Boolean).join(' · ');
      const title = [owner, label, variant].filter(Boolean).join(' · ');
      const text = normalize([section, title, row.dataset.name, path, section === 'Animaciones' ? '' : 'modelos'].join(' '));
      row.title = path.replace('../assets/', '');
      row.dataset.name = title;
      row.querySelector('b').textContent = label;
      row.querySelector('small').textContent = subtitle;
      const size = document.createElement('span');
      size.textContent = row.dataset.mb.replace('.', ',') + ' MB';
      row.append(size);
      return {row, section, text};
    });
    const panel = list.closest('.vz-panel');
    panel.id = 'vz-library';
    panel.querySelector('h3').textContent = 'Biblioteca 3D';
    const style = document.createElement('style');
    style.textContent = `
      #vz-library {min-width:0}
      #vz-library .vz-groups {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
      #vz-library .vz-groups button {display:flex;align-items:center;justify-content:space-between;
        background:var(--bg2);color:var(--muted);border:1px solid var(--line);border-radius:8px;
        padding:9px 8px;box-shadow:none;min-height:38px;gap:3px;flex-wrap:wrap}
      #vz-library .vz-groups button:hover {border-color:var(--copper)}
      #vz-library .vz-groups button[aria-pressed=true] {border-color:var(--amber);color:var(--amber);background:#402916}
      #vz-library .vz-groups span {font:600 11px var(--sans);font-variant-numeric:tabular-nums}
      #vz-library .vz-search {box-sizing:border-box;width:100%;margin:9px 0 5px;padding:8px 10px;
        background:var(--bg);color:var(--text);font:13px var(--sans);border:1px solid var(--line);border-radius:8px}
      #vz-library .vz-search::placeholder {color:var(--muted)}
      #vz-library .vz-results {font:12px var(--sans);color:var(--muted);margin:4px 0 6px}
      #vz-library .vz-list {gap:4px;max-height:246px;scrollbar-color:var(--copper) var(--bg2)}
      #vz-library .vz-model {display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 6px;
        align-items:center;flex:none;padding:7px 9px;border-radius:8px;box-shadow:none;overflow-wrap:anywhere}
      #vz-library .vz-model small {grid-column:1;color:var(--muted);line-height:1.2}
      #vz-library .vz-model small:empty {display:none}
      #vz-library .vz-model span {grid-column:2;grid-row:1/3;font:11px var(--sans);color:var(--muted)}
      #vz-library :focus-visible {outline:2px solid var(--cyan);outline-offset:1px}
    `;
    document.head.append(style);
    const groups = document.createElement('div');
    groups.className = 'vz-groups';
    groups.setAttribute('role','group');
    groups.setAttribute('aria-label','Secciones de la biblioteca');
    const search = document.createElement('input');
    search.type = 'search';
    search.className = 'vz-search';
    search.placeholder = 'Buscar en toda la biblioteca';
    search.setAttribute('aria-label',search.placeholder);
    const status = document.createElement('div');
    status.className = 'vz-results';
    status.setAttribute('role','status');
    list.before(groups, search, status);
    let active = items[0].section;
    const buttons = new Map();
    function update() {
      const query = normalize(search.value).trim();
      const terms = query.split(/\s+/);
      let count = 0;
      for (const {row,section,text} of items) {
        const match = query ? terms.every(term => text.includes(term)) : section === active;
        row.hidden = !match;
        if (match) count++;
      }
      buttons.forEach((button, section) => button.setAttribute('aria-pressed', String(!query && section === active)));
      status.textContent = !query ? active : !count ? 'Sin resultados. Prueba otro nombre.' :
        count === 1 ? '1 resultado' : count + ' resultados';
      list.scrollTop = 0;
    }
    for (const section of sections) {
      const count = items.filter(item => item.section === section).length;
      if (!count) continue;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = section;
      button.setAttribute('aria-controls',list.id);
      const badge = document.createElement('span');
      badge.textContent = count;
      button.append(badge);
      button.addEventListener('click', () => {active = section; search.value = ''; update();});
      groups.append(button);
      buttons.set(section, button);
    }
    search.addEventListener('input', update);
    update();
  }
  organizarBiblioteca();

  function cargar(src, nombre, mb) {
    if (mv.src === src && mv.loaded) return;
    if (objectUrl && src !== objectUrl) { URL.revokeObjectURL(objectUrl); objectUrl = null; }
    name = nombre; $('vzname').textContent = nombre; $('vzdim').textContent = '';
    show($('vzerr'), false); show($('vzload'), true); $('vzbar').style.width = '3%';
    $('vzlt').textContent = mb ? `Cargando ${nombre} (${mb} MB)…` : `Cargando ${nombre}…`;
    show($('vzanimrow'), false);
    mv.style.visibility = 'hidden';
    mv.src = src; mv.alt = 'Modelo 3D: ' + nombre;
  }
  mv.addEventListener('progress', e => { const p = e.detail.totalProgress; $('vzbar').style.width = Math.max(3, Math.round(p * 100)) + '%'; if (p >= 1) $('vzlt').textContent = 'Preparando la escena…'; });
  mv.addEventListener('load', () => {
    show($('vzload'), false);
    mv.style.visibility = 'visible';
    try { const d = mv.getDimensions(); $('vzdim').textContent = `Tamaño: ${fmt(d.x)} × ${fmt(d.y)} × ${fmt(d.z)} m (ancho × alto × fondo)`; } catch (_) {}
    const an = mv.availableAnimations || [];
    if (an.length) {
      $('vzanim').innerHTML = an.map(a => `<option>${a}</option>`).join(''); mv.animationName = an[0]; mv.play(); $('vzplay').textContent = '⏸ Pausa'; show($('vzanimrow'), true);
    }
  });
  mv.addEventListener('error', e => {
    show($('vzload'), false);
    const er = $('vzerr'); er.hidden = false;
    er.textContent = 'No se pudo abrir este modelo. Comprueba que es un .glb válido (un .fbx o un .blend no vale) y que la página se abrió desde la app, no como archivo suelto.';
    console.warn('visor 3D', e.detail);
  });

  list.querySelectorAll('.vz-model').forEach(b => b.addEventListener('click', () => {
    list.querySelectorAll('.vz-model').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    cargar(b.dataset.src, b.dataset.name, b.dataset.mb);
  }));

  function abrirArchivo(f) {
    if (!f) return;
    if (!/\.(glb|gltf)$/i.test(f.name)) { const er = $('vzerr'); er.hidden = false; er.textContent = `«${f.name}» no es un .glb. Exporta el modelo a GLB desde Blender y suéltalo otra vez.`; return; }
    list.querySelectorAll('.vz-model').forEach(x => x.setAttribute('aria-pressed', 'false'));
    objectUrl = URL.createObjectURL(f);
    cargar(objectUrl, f.name.replace(/\.(glb|gltf)$/i, ''), (f.size / 1048576).toFixed(1));
  }
  $('vzfile').addEventListener('change', e => { abrirArchivo(e.target.files[0]); e.target.value = ''; });
  ['dragenter', 'dragover'].forEach(t => stage.addEventListener(t, e => { e.preventDefault(); show($('vzdrop'), true); }));
  ['dragleave', 'drop'].forEach(t => stage.addEventListener(t, e => { e.preventDefault(); show($('vzdrop'), false); }));
  stage.addEventListener('drop', e => abrirArchivo(e.dataTransfer.files[0]));

  $('vzrot').addEventListener('change', e => { mv.autoRotate = e.target.checked; if (e.target.checked) mv.setAttribute('auto-rotate', ''); else mv.removeAttribute('auto-rotate'); });
  $('vzshadow').addEventListener('change', e => { mv.shadowIntensity = e.target.checked ? 1 : 0; });
  $('vzexp').addEventListener('input', e => { mv.exposure = +e.target.value; });
  $('vzbg').addEventListener('change', e => { stage.className = 'vz-stage' + (e.target.value === 'forja' ? '' : ' bg-' + e.target.value); });
  $('vzanim').addEventListener('change', e => { mv.animationName = e.target.value; mv.play(); $('vzplay').textContent = '⏸ Pausa'; });
  $('vzplay').addEventListener('click', () => { if (mv.paused) { mv.play(); $('vzplay').textContent = '⏸ Pausa'; } else { mv.pause(); $('vzplay').textContent = '▶ Reanudar'; } });
  $('vzreset').addEventListener('click', () => { mv.cameraOrbit = 'auto auto auto'; mv.cameraTarget = 'auto auto auto'; mv.fieldOfView = 'auto'; mv.jumpCameraToGoal?.(); });
  $('vzshot').addEventListener('click', async () => {
    try {
      const blob = await mv.toBlob({ mimeType: 'image/png' });
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = (name || 'modelo').replace(/[^\w.-]+/g, '_') + '.png'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    } catch (err) { const er = $('vzerr'); er.hidden = false; er.textContent = 'No se pudo hacer la captura.'; }
  });

  // si el componente no se ha cargado (p. ej. la página se abrió como archivo suelto, sin servidor), se avisa
  setTimeout(() => { if (!customElements.get('model-viewer')) { const er = $('vzerr'); er.hidden = false; er.textContent = 'El visor no se pudo cargar. Ábrelo desde la pestaña Wiki de la tarjeta MUNDO VIVO en Mr Mak, no como archivo suelto del disco.'; } }, 4000);

  // abre el primer modelo de la lista al entrar
  const primero = list.querySelector('.vz-model'); if (primero) primero.click();
})();

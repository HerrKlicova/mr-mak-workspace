"""Read-only timing contract. Run with the game root as argument."""
from pathlib import Path
from decimal import Decimal as D
from math import ceil
import re,sys
assets=Path(sys.argv[1])/'Assets'
cfg,=assets.rglob('AjustesP1.asset')
src,=assets.rglob('CombateJugador.cs')
code=src.read_text(encoding='utf-8-sig')
assert 'hayPedido && !EsFinal' in code and 'baseS * ajustes.golpeFinalLentitud' in code
settings=cfg.read_text(encoding='utf-8-sig')
def get(key):
    return D(re.search(r'^\s*'+key+r':\s*([.0-9]+)',settings,re.M).group(1))
assert get('golpesCombo')==3
print('Buffer (s)', get('bufferEntrada'))
for hit in (1,2,3):
    scale=get('golpeFinalLentitud') if hit==3 else D(1)
    wind,active,tail=[get('golpe'+k)*scale for k in ('Anticipacion','Activo','Recuperacion')]
    end=wind+active
    print('Hit',hit,'active [',wind,end,') total',end+tail)
    for fps in (30,60,120):
        # Continuous clip samples vs. frame-quantised Update, without hit stop.
        first=ceil(wind*fps)
        last=ceil(end*fps)-1
        assert first<=last and first-1<wind*fps<=first and last<end*fps<=last+1
        recovery=first+ceil(active*fps)
        next_hit=recovery+1 if hit<3 else None
        print(f' {fps} Hz | samples {first}..{last} | recovery update {recovery} | earliest queued start {next_hit}')

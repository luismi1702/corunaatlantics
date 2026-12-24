# Convierte las marcas de la pagina "Drives por partido" en ataque_manual.json, heredando
# el equipo hasta la siguiente marca. uso (dentro de la carpeta del partido):
#   python ../../marcas_a_manual.py marcas.json <prefijo: atl|pum|...>
import json, sys
marcas=json.load(open(sys.argv[1],encoding='utf-8')); pre=sys.argv[2]
snaps=[l.split()[0] for l in open('snaps_full.txt') if 'post' in l]
cur=None; out={}
for s in snaps:
    tag=s.replace(':','_'); mid=f"{pre}_{tag.replace('.','-')}"
    v=marcas.get(mid)
    if v=='nada': continue
    if v: cur=v
    if cur: out[tag]=cur
json.dump(out,open('ataque_manual.json','w'),indent=0)
print(len(out),'jugadas con equipo atacante')

"""Comprueba integridad de fuentes, propagación y aritmética del corte 28 Lluvia."""
from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile

ROOT=Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8')
def read(p): return p.read_text(encoding='utf-8-sig')
errors=[]
checks=[]
def check(condition,label):
    (checks if condition else errors).append(label)

manifest=json.loads(read(ROOT/'09_REPORTES/INTEGRIDAD_ENTRADA_28_LLUVIA.json'))
for path,digest in manifest.items():
    p=ROOT/path
    check(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest,'Fuente/paquete recibido intacto: '+path)
current=read(ROOT/'05_CONTINUIDAD/CURRENT_STATE_TAKE.md').split('## Registro anterior preservado')[0]
for token in ('28 de Lluvia','22:35','1.331','251/251','145/145','4.454','11/100 PI','16 / 19 / 19 / 24 / 23 / 18 / 16','DESPIERTO'):
    check(token in current,'Presente rector: '+token)
check(5305-30-80-10+425-16-24+120+140-1350-26==4454,'Ledger monetario cuadra')
check(1021+40+15+40+30+35+150==1331,'EXP sin mensual duplicada')
check(sum((50,30,14,5,1))==100,'Probabilidades base100%')
tiers=[1,0,3,0,3,0,1,1,0,0,1] # gratuito y diez pagados, C0 R1 E2 L3 M4
counters=[0,0,0]
for rarity in tiers:
    counters=[0 if rarity>=threshold else count+1 for count,threshold in zip(counters,(2,3,4))]
check(counters==[6,6,11],'Pity reconstruido de11tiradas:6/6/11')

skills=read(ROOT/'04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md')
values={}
for line in skills.splitlines():
    cells=[x.strip().replace('**','') for x in line.strip('|').split('|')]
    if line.startswith('| ') and len(cells)==4 and cells[1] in ('I','II','III','IV','V','Básico'):
        values[cells[0]]=cells[1]+' · '+cells[2]
check(len(values)==45,'Registro actual45habilidades distintas')
tree=read(ROOT/'04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md').split('## 1. Sistema, conocimiento e INVENTORY',1)[1]
rows=[line for line in tree.splitlines() if line.startswith('| ') and ' · ' in line]
check(len(rows)==45 and all(line.count('|')==12 for line in rows),'Árbol45filas/450escalones')
for name,value in values.items():
    check(any(line.startswith('| '+name+' · **'+value+'** |') for line in rows),'Árbol sincronizado: '+name)
check('≥ 41 %' in skills and '≥ 4 %' in skills and 'Sin barra histórica' in skills,'Incertidumbres conservadas sin ceros inventados')

old=ROOT/'CHATGPT_FINAL_A1_27_LLUVIA'
new_source=read(ROOT/'00_FUENTES/isekai the gamer, 27 de lluvia.md')
old_source=read(old/'FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_27_AÑO_1.md')
source_relative='FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_28_AÑO_1.md'
for dest in [ROOT/'CHATGPT',ROOT/'CHATGPT_FINAL_A1_28_LLUVIA']:
    modules=sorted(p for p in dest.glob('*.md') if re.match(r'\d{2}_',p.name))
    check([p.name[:2] for p in modules]==[f'{n:02}' for n in range(10)],'Diez módulos00–09: '+dest.name)
    present=read(dest/'01_PRESENTE_Y_CONTINUIDAD.md')
    for token in ('28 de Lluvia','22:35','4.454','1.331','11/100 PI','DESPIERTO'):
        check(token in present,'Adaptador presente '+dest.name+': '+token)
    check('06:45' not in present and '5.305' not in present,'Sin arranque antiguo en01: '+dest.name)
    text='\n'.join(read(p) for p in modules)
    for forbidden in ('F3 no posee definición válida','F3 carece de definición','F3 no tiene definición válida','seis archivos','nueve módulos'):
        check(forbidden not in text,'Sin instrucción obsoleta '+forbidden+': '+dest.name)
    for token in ('**Nombre:**','Dragon Mode','cinco alternativas','Tesoros del Destino','1.350','MESA VIVA','O1','O6','Lagarto Ceniza','Escarabajo Pétreo','11/100 PI'):
        check(token in text,'Función preservada '+dest.name+': '+token)
    monthly=read(dest/source_relative)
    check(old_source.strip() in monthly and new_source.strip() in monthly,'Fuente mensual conserva ambos segmentos íntegros: '+dest.name)
    for name in ('RADA_MIRESCU','SABINA','MIHAI_TABERNERO_VALGRAD','ANA','DORU','ILINCA_RUSU'):
        check((dest/'PERSONAJES'/f'{name}.md').is_file(),'Ficha exportada '+name+': '+dest.name)
    for p in modules:
        check('\x00' not in read(p),'Sin NUL: '+str(p.relative_to(ROOT)))
final=ROOT/'CHATGPT_FINAL_A1_28_LLUVIA'
finalhash=json.loads(read(final/'MANIFIESTO_SHA256.json'))
for relative,digest in finalhash.items():
    check(hashlib.sha256((final/relative).read_bytes()).hexdigest()==digest,'Manifiesto salida: '+relative)
with zipfile.ZipFile(ROOT/(final.name+'.zip')) as z:
    check(z.testzip() is None,'ZIP íntegro')
    for p in final.rglob('*'):
        if p.is_file():
            name=final.name+'/'+p.relative_to(final).as_posix()
            check(z.read(name)==p.read_bytes(),'ZIP coincide: '+p.relative_to(final).as_posix())

result={'resultado':'SIN_ERRORES_DETECTADOS' if not errors else 'ERRORES','comprobaciones':len(checks)+len(errors),'errores':errors,
        'alcance':'Integridad, tablas, aritmética, propagación y paquete local; no certifica ejecución en ChatGPT ni ausencia de fallos de su aplicación.'}
(ROOT/'09_REPORTES/VALIDACION_CORTE_28_LLUVIA.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
sys.exit(bool(errors))

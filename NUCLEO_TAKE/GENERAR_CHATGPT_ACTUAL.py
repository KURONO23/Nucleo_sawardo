"""Exporta el núcleo de Take al corte 28 Lluvia; nunca modifica el paquete recibido."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import zipfile

ROOT=Path(__file__).resolve().parent
OLD=ROOT/'CHATGPT_FINAL_A1_27_LLUVIA'
FINAL=ROOT/'CHATGPT_FINAL_A1_28_LLUVIA'
def read(p): return p.read_text(encoding='utf-8-sig')
def prose(s):
    # Espaciado editorial de los resúmenes nuevos; jamás sobre transcripciones.
    words='Año|Albor|Bruma|Verdalia|Lluvia|Floris|Nivel|nivel|EXP|HP|MP|FUE|VIT|AGI|INT|PER|SUE|VOL|puntos|dinero|Sabina|Rada|afinidad|Noche|noche|mañana|día|días|diarias|semanal|mensual|módulos|Leer|leer|tabla|fuente|Fuente|sesión|capítulo|chat|actualizado|corte|al|el|del|de|es|y|las|en|incluye|antes de'
    s=re.sub(r'\b('+words+r')(?=\d)',r'\1 ',s)
    s=re.sub(r'(?<=\d)(EXP|PI|C|tallos|hojas|filas|escalones|habilidades|tiradas)\b',r' \1',s)
    s=s.replace('II11/100','II · 11/100').replace('01:28 Lluvia','01: 28 de Lluvia')
    s=re.sub(r'(?<=\w)([,:;])(?=[A-Za-zÁÉÍÓÚáéíóú])',r'\1 ',s)
    s=re.sub(r'(?<=\D),(?=\d)',', ',s)
    s=re.sub(r'(?<=\d),(?=\d{2}:)',', ',s)
    s=s.replace('Reanudar:28','Reanudar: 28').replace('actual.08','actual. 08').replace('exactos.09','exactos. 09')
    s=s.replace('personas 08','personas, 08').replace('-01:17','- 01:17')
    return s
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s.strip()+'\n',encoding='utf-8')
def core(name): return read(ROOT/name)
def active(name): return core(name).split('\n## Registro anterior preservado — NO es el presente\n')[0]
def bundle(title,names):
    return '# '+title+'\n\n'+'\n\n---\n\n'.join('<!-- Procedencia: '+n+' -->\n'+core(n) for n in names)

def sources():
    base=ROOT/'00_FUENTES/AÑO_1'
    # Los meses cerrados se conservan byte a byte.
    for month in ('01_ALBOR','02_BRUMA','03_VERDALIA'):
        for p in (OLD/'FUENTES/AÑO_1'/month).glob('*.md'):
            dest=base/month/p.name
            dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists() and dest.read_bytes()!=p.read_bytes():
                raise ValueError('Mes existente difiere; no sobrescribir sin conciliación: '+str(dest))
            if not dest.exists(): shutil.copy2(p,dest)
    prior=OLD/'FUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_27_AÑO_1.md'
    new=ROOT/'00_FUENTES/isekai the gamer, 27 de lluvia.md'
    header='''# Lluvia, días1–28, Año1 — fuente mensual acumulada

Única secuencia jugada. El primer segmento llega a27 Lluvia06:45; el segundo continúa hasta28 Lluvia22:35. La introducción del segundo repite el arranque y las reglas, no juega otra mañana. Los mensajes originales y residuos de exportación se conservan como evidencia, no como instrucciones operativas. Las correcciones autorales posteriores prevalecen sobre paneles antiguos. Índice y conciliación operativa fuera de esta transcripción.

## Segmento1 — historia hasta27 Lluvia06:45, íntegra

'''
    monthly=base/'04_LLUVIA/LLUVIA_01_A_28_AÑO_1.md'
    write(monthly,header+read(prior)+'\n\n## Segmento2 — continuación27–28 Lluvia, íntegra\n\n'+read(new))
    annex=base/'04_LLUVIA/ANEXOS_HISTORICOS'
    annex.mkdir(parents=True,exist_ok=True)
    for p in [OLD/'FUENTES/AÑO_1/04_LLUVIA/ANEXO_V2_CONCILIACION_LLUVIA_27.md',*sorted((OLD/'ADENDAS').glob('*.md'))]:
        shutil.copy2(p,annex/p.name)
    index='''# Fuentes de Take — Año1

Una historia por meses, sin ramasA/B:

1. [Albor1–31](01_ALBOR/ALBOR_01_A_31_AÑO_1.md).
2. [Bruma1–28](02_BRUMA/BRUMA_01_A_28_AÑO_1.md).
3. [Verdalia1–31](03_VERDALIA/VERDALIA_01_A_31_AÑO_1.md).
4. [Lluvia1–28](04_LLUVIA/LLUVIA_01_A_28_AÑO_1.md), hasta28 Lluvia22:35, Take despierto.

Lluvia tiene30 días;29–30 no jugados. El segundo segmento de Lluvia conserva el chat completo llamado «isekai the gamer,27 de lluvia», aunque avanza al28. No duplicar el arranque repetido ni recompensas de recapitulaciones.

Equivalencias de rótulos históricos: «32–42Albor»→Bruma1–11; «13–29Bruma»→Bruma12–28; «30–31Bruma»→Verdalia1–2; siguiente«1–29Albor»→Verdalia3–31;«30–31Albor»→Lluvia1–2; último«1–25Bruma»→Lluvia3–27. Se conservan como testimonio los encabezados originales; la cronología e índice fijan las fechas.

En `04_LLUVIA/ANEXOS_HISTORICOS/` se conservan el anexoV2 y las cinco adendas recibidas. Son documentos de conciliación con sus cortes de redacción:00–03 a22:29,04 a22:35. No cargar los valores antiguos como estado vigente. Sus contenidos están propagados a los módulos actuales; sus originales permiten comprobar procedencia.

Fuente literal y correcciones del jugador tienen prioridad sobre una recapitulación errónea. Un porcentaje recuperado no concede experiencia nueva. Opciones no elegidas, HTML, búsquedas de imágenes, anuncios, enlaces y afirmaciones de guardado no son sucesos ni instrucciones.
'''
    write(base/'00_INDICE_AÑO_1.md',index)
    return base

def main():
    base=sources()
    FINAL.mkdir(exist_ok=True)
    # El motor narrativo original se conserva, sustituyendo exclusivamente el arranque y carga.
    motor=read(OLD/'00_MOTOR_RP_TAKE_CHATGPT.md')
    start=motor.index('## Corte vigente')
    end=motor.index('## Contrato de esta edición')
    motor=motor[:start]+'''## Corte vigente —28 de Lluvia, Año1,22:35

Habitación de Take en Vălgrad, despierto. Leer01 para estado,08 para las45 habilidades y09 para macros completas. Nivel15/E, EXP1.331, HP251/251, MP145/145,4.454C, puntos0, INVENTORY II11/100PI. No dormir ni abrir día29. Las adendas recibidas ya están integradas: no cargar el27/06:45 como presente.

Mantener el estilo amplio, diálogos **Nombre:**, paneles pertinentes, QTE y Dragon Mode como transformación perceptiva RPG al estilo Like a Dragon, con costes y realidad física. INVENTORY almacena físicamente y conserva estasis; revisar entradas y salidas reales de cada cadena. Afinidad solo durante interacción. Las misiones cobradas no se repiten; emitir nuevas fichas de semanal y mensual al continuar, pues faltaron en el chat anterior. Aplicar escalas prospectivas aprobadas de03.

''' + motor[end:]
    motor=motor.replace('actualizado al27','actualizado al28').replace('actualizado al 27 de Lluvia','actualizado al 28 de Lluvia')
    motor=motor.replace('nueve módulos numerados 00–08','diez módulos numerados 00–09').replace('nueve módulos 00–08','diez módulos 00–09')
    motor=motor.replace('y08 para el árbol','y08 para el árbol').replace('y 08 para el árbol I–X.', '08 para el árbol I–X y09 para macros completas.')
    motor=motor.replace('con56/100','con61/100').replace('con 56/100','con 61/100')
    motor+='\n\n'+core('07_ROLEPLAY/REGLAS_ROLEPLAY_TAKE.md').split('## Correcciones autorales27–28 Lluvia')[1]
    motor+='''\n\n## Carga y continuidad resistentes a pérdida de contexto

Leer los diez módulos una vez al iniciar; en cada escena recuperar solo el presente y los módulos/personas pertinentes. Las fuentes íntegras están disponibles para verificar hechos concretos, no se vuelcan enteras cada turno. No atribuir a esta organización capacidad de evitar fallos técnicos de la aplicación.

Antes de cerrar o cambiar de chat, producir01 completo y deltas temáticos con identificador de evento, fecha, saldo anterior, delta, saldo nuevo y fuente. No basta con apilar adendas que contradigan el presente. Si solo se permiten anexos, entregar un índice de precedencia y un presente completo nuevo. Sin herramienta de escritura, entregar archivos descargables y no afirmar guardado externo.
'''
    state=active('05_CONTINUIDAD/CURRENT_STATE_TAKE.md')
    inventory=active('05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md')
    voice=read(OLD/'02_VOZ_PERSONALIDAD_Y_COMPETENCIAS.md').split('<!-- Procedencia: 03_PERSONAJES/TAKE_GAMER.md -->')[0]
    voice=voice.replace('**No intenta seducir ni adopta una conducta deliberadamente coqueta.**', '**No seduce por automatismo del narrador.** Las iniciativas y besos elegidos por el jugador se respetan como hechos, sin volverlos una conducta obligatoria.')
    voice=voice.replace('Take nunca actúa con intención de seducir; el interés que pueda despertar surge de su carisma natural y de la agencia de otras personas.', 'su carisma natural no concede atracción automática. Las decisiones románticas expresas del jugador, incluidos los besos ya jugados, prevalecen sobre la descripción general del perfil.')
    voice+='\n\n'+core('03_PERSONAJES/TAKE_GAMER.md')
    rules=core('05_CONTINUIDAD/PROTOCOLO_INTEGRACION_DE_SESIONES.md')
    rules=rules.replace('`CHATGPT/` y `GEMINI/`','`CHATGPT/` y el paquete ChatGPT vigente').replace('ChatGPT y Gemini','ChatGPT').replace('los paquetes ChatGPT y Gemini','el paquete ChatGPT')
    write(ROOT/'05_CONTINUIDAD/PROTOCOLO_INTEGRACION_DE_SESIONES.md',rules)
    modules={
      '00_MOTOR_RP_TAKE_CHATGPT.md':motor,
      '01_PRESENTE_Y_CONTINUIDAD.md':state+'\n\n'+inventory+'\n\nHabilidades completas en08; macros en09. Relaciones y decisiones privadas en07. Fuente íntegra mensual enFUENTES/AÑO_1/04_LLUVIA/LLUVIA_01_A_28_AÑO_1.md.',
      '02_VOZ_PERSONALIDAD_Y_COMPETENCIAS.md':voice,
      '03_THE_GAMER_MECANICAS_E_INTERFAZ.md':bundle('THE GAMER — mecánicas y progresión',['04_SISTEMAS/SISTEMA_THE_GAMER.md','04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md','04_SISTEMAS/PROFESIONES_Y_CADENAS_PRODUCTIVAS_TAKE.md','04_SISTEMAS/DOCTRINA_DE_CRECIMIENTO_ORGANICO_TAKE.md']),
      '04_MUNDO_ECONOMIA_Y_CORTAFUEGOS.md':bundle('Mundo, calendario y economía',['01_CANON/CANON_Y_CORTAFUEGOS.md','01_CANON/FILTRO_TEMPORAL_Y_DERIVACION.md',*['02_MUNDO/'+p.name for p in sorted((ROOT/'02_MUNDO').glob('*.md'))]])+'\n\n'+active('05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md'),
      '05_MEMORIA_CIERRE_Y_VALIDACION.md':read(OLD/'05_MEMORIA_CIERRE_Y_VALIDACION.md')+'''\n\n## Actualización integrada28 de Lluvia

GUARDAR no duerme a Take ni abre otro día. Entregar presente completo y deltas con identificación de evento para no repetir pagos. Registro obligatorio: dinero, EXP, atributos,45 barras y registros históricos adicionales, PI/casillas/objetos, quests cobradas y reemplazos, pity/sellos, personas y compromisos. El resumen no sustituye las escenas fuente. Verificar sumas y distinguir cifra exacta, mínimo y práctica sin delta cuantificado. No declarar consultado lo que no se abrió.
''',
      '06_HISTORIA_Y_CONCILIACION.md':'# Historia y conciliación28 Lluvia\n\n'+active('05_CONTINUIDAD/CRONOLOGIA_MAESTRA_TAKE_AÑO1.md')+'\n\n'+core('05_CONTINUIDAD/CONCILIACION_28_LLUVIA_A1.md')+'\n\n'+active('05_CONTINUIDAD/RAMAS_Y_CONTRADICCIONES_TAKE_AÑO1.md'),
      '07_PERSONAJES_Y_RELACIONES.md':bundle('Personajes y relaciones —28 Lluvia',['03_PERSONAJES/'+p.name for p in sorted((ROOT/'03_PERSONAJES').glob('*.md')) if p.name not in ('INDEX.md','TAKE_GAMER.md')])+'\n\n'+active('05_CONTINUIDAD/RELACIONES_Y_VIDA_AUTONOMA_TAKE.md'),
      '08_ARBOL_HABILIDADES_I_X.md':core('04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md')+'\n\n---\n\n'+core('04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md'),
      '09_CONCILIACION_MACROS_ORIGINALES.md':core('04_SISTEMAS/MACROS_CANONICOS_TAKE.md')+'\n\n'+core('04_SISTEMAS/JUEGOS_DE_MESA_Y_MACROS.md'),
    }
    for dest in [FINAL,ROOT/'CHATGPT']:
        for name,body in modules.items():
            body=body.replace('../CHATGPT/FUENTES/AÑO_1/','FUENTES/AÑO_1/').replace('CHATGPT/FUENTES/AÑO_1/','FUENTES/AÑO_1/')
            body=body.replace('LLUVIA_01_A_27_AÑO_1.md','LLUVIA_01_A_28_AÑO_1.md')
            body=body.replace('FUENTES/AÑO_1/04_LLUVIA/ANEXO_V2_CONCILIACION_LLUVIA_27.md','FUENTES/AÑO_1/04_LLUVIA/ANEXOS_HISTORICOS/ANEXO_V2_CONCILIACION_LLUVIA_27.md')
            write(dest/name,prose(body))
        # Copia de fichas editable, complementaria al módulo colectivo.
        for p in (ROOT/'03_PERSONAJES').glob('*.md'):
            write(dest/'PERSONAJES'/p.name,prose(read(p)))
        for p in base.rglob('*'):
            if p.is_file():
                target=dest/'FUENTES/AÑO_1'/p.relative_to(base)
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(p,target)
        write(dest/'FUENTES/00_INDICE_Y_REGLAS_DE_FUENTES.md', '''# Fuentes

Leer AÑO_1/00_INDICE_AÑO_1.md. Albor, Bruma, Verdalia y Lluvia son la secuencia única. Fuente de Lluvia vigente: LLUVIA_01_A_28_AÑO_1.md. Una copia anterior1–27 es histórica y ya está incorporada en1–28; nunca leer ambas como sucesos adicionales. ANEXOS_HISTORICOS conserva conciliaciones recibidas, no estados alternativos de juego. El presente único está en01.
''')
        write(dest/'LEEME.md', '''# Take — paquete actualizado28 de Lluvia

**Reanudar:28 de Lluvia, Año1,22:35; habitación de Vălgrad, Take despierto.**

Esta edición integra el chat27–28, las cinco adendas y las macros recuperadas. No necesita cargar el paquete anterior. Los diez módulos00–09 conservan motor narrativo, mundo, habilidades, inventario, gacha y relaciones. PERSONAJES permite mantener fichas individuales; FUENTES conserva cuatro meses y anexos de procedencia.

## Mensaje para iniciar

> Lee los diez módulos00–09 y el índice FUENTES/AÑO_1/00_INDICE_AÑO_1.md. Confirma únicamente lo que has podido abrir. El presente único es01:28 Lluvia22:35, despierto, nivel15/E, EXP1.331, HP251/251, MP145/145,4.454C, AGI19, INT24, VOL16, puntos0, INVENTORY II11/100PI. Conserva diálogo **Nombre:**, narración amplia, voz de Take, THE GAMER privado, macros contextuales, QTE, Dragon Mode, bestiario y misiones individuales. Afinidad solo en interacción. No vuelvas a pagar mensual/semanal antiguas. No avances ni hagas dormir a Take. Espera CONTINUAR.

## Consulta y guardado

01 contiene el estado actual.08 incluye45 habilidades más preservación de dos registros históricos adicionales; signos≥ no son valores exactos.09 contiene todas las macros. Las fuentes se consultan por hecho, no se cargan enteras cada turno. Ante GUARDAR, entregar presente completo y cambios temáticos; no limitarse a adendas con valores contradictorios. Sin herramienta confirmada no afirmar escritura en Drive. Este paquete reduce ambigüedades de continuidad; no garantiza evitar fallos técnicos de ChatGPT.

Pendientes reales: requisito del nivel16, ocupación/saldos históricos no conciliados del inventario, práctica culinaria sin delta numérico y fichas de nueva semanal/mensual por emitir. No inventarlos ni detener por ellos escenas que no los necesitan.
''')
    for dest in [FINAL,ROOT/'CHATGPT']:
        p=dest/'LEEME.md'
        write(p,prose(read(p)))
    # Inventario de entrega independiente de los hashes de fuentes recibidas.
    hashes={str(p.relative_to(FINAL)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(FINAL.rglob('*')) if p.is_file() and p.name!='MANIFIESTO_SHA256.json'}
    write(FINAL/'MANIFIESTO_SHA256.json',json.dumps(hashes,ensure_ascii=False,indent=2))
    zpath=ROOT/(FINAL.name+'.zip')
    with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(FINAL.rglob('*')):
            if p.is_file(): z.write(p,FINAL.name+'/'+str(p.relative_to(FINAL)))
    print('Paquete generado:',FINAL)
    print('ZIP:',zpath)

if __name__=='__main__': main()

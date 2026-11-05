"""Migración documental local del corte 27 al 28. Conserva fuentes y paquete recibido."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
OLD = ROOT / 'CHATGPT_FINAL_A1_27_LLUVIA'
AD = OLD / 'ADENDAS'
def read(p):
    return p.read_text(encoding='utf-8-sig')
def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.strip() + '\n', encoding='utf-8')
def prepend_history(relative, current):
    p = ROOT / relative
    old = read(p)
    marker = '\n## Registro anterior preservado — NO es el presente\n'
    if marker in old:
        old = old.split(marker, 1)[1]
    write(p, current + marker + '\n' + old)

def main():
    report = ROOT / '09_REPORTES'
    report.mkdir(exist_ok=True)
    manifest = report / 'INTEGRIDAD_ENTRADA_28_LLUVIA.json'
    if not manifest.exists():
        paths = [ROOT / '00_FUENTES/isekai the gamer, 27 de lluvia.md', *sorted(OLD.rglob('*'))]
        write(manifest, json.dumps({str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                  for p in paths if p.is_file()}, ensure_ascii=False, indent=2))

    state = '''# Current State — Take

## Corte rector único

**28 de Lluvia, Año 1, 22:35 — habitación de Take, Vălgrad. Take DESPIERTO.**

Continuidad `TAKE_GAMER_A1`: una sola secuencia por meses. Terminó la conciliación y el guardado del capítulo 67; la última petición fue recuperar los porcentajes de habilidades. No ha dormido ni comenzado el 29. La auditoría no concede tiempo de entrenamiento, dinero ni experiencia.

| Registro | Valor vigente |
|---|---|
| Nivel / rango | 15 / E; ascenso D solicitado, no aprobado |
| EXP | 1.331; requisito absoluto del nivel 16 sin confirmar |
| HP / MP | 251/251 · 145/145 |
| FUE / VIT / AGI / INT / PER / SUE / VOL | 16 / 19 / 19 / 24 / 23 / 18 / 16 |
| Puntos libres | 0; el antiguo punto fue asignado a INT |
| Dinero | 4.454 cobres = 4 oros, 4 platas, 54 cobres |
| INVENTORY | II · 11/100 PI; 64 casillas, ocupación exacta por conciliar |
| Observe / Alquimia / Tasación | V 74 % / V 3 % / V 4 % |
| Pasivas | Gamer's Body MAX y Gamer's Mind MAX |

## Continuidad inmediata

- Diarias del 27 y 28 cobradas. Semanal antigua 6/6, +150 EXP ya abonados. Mensual antigua completada, +600 EXP y +500 C históricos ya absorbidos; su cofre está abierto. No pagar otra vez.
- E-231 y E-232 entregados y cobrados. Las muestras de esos pedidos salieron del inventario.
- Las nuevas semanal y mensual todavía no tienen ficha: al continuar, emitir sus objetivos y premios prospectivos antes de contar actividad nueva. No fabricar un historial de cumplimiento ni calcular EXP numérica sin requisito confirmado; puede fijarse la fracción aprobada con base pendiente.
- Sabina: cita aceptada para el 29 de Lluvia a las 16:00, La Copa de Cobre; el plan posterior lo elige ella. Rada: baile pendiente de fecha. Afinidades 77 y 61, respectivamente; mostrarlas solo durante interacción.
- Núcleo de Evolución Dorado y Cristal de Enfoque Azul intactos. No se han subastado, consignado ni utilizado. Píldora de Potencial consumida: AGI +1. No quedan puntos libres.
- Ana, Doru e Ilinca siguen fuera de cámara en Cernova. No actualizar sus barras ni cobrar sus misiones por el guardado de Take.

## Reanudación y límites

Consultar [[CONCILIACION_28_LLUVIA_A1]], [[REGISTRO_HABILIDADES_ACTUAL_TAKE]] y las fichas afectadas. Continuar la noche desde la auditoría; dormir, abrir cofres, gastar, vender o aceptar compromisos requieren elección. Conservar diálogo **Nombre:**, voz de Take, THE GAMER privado, macros, Dragon Mode, QTE y cinco alternativas.

Fuentes: `00_FUENTES/isekai the gamer, 27 de lluvia.md`, especialmente L17083–17883; adendas 01–04 recibidas. La adenda 04 y el final del chat llevan el corte 22:29 de las primeras adendas a 22:35, sin otorgar más recompensas. Fatiga y ocupación exacta no se inventan.
'''
    prepend_history('05_CONTINUIDAD/CURRENT_STATE_TAKE.md', state)
    write(ROOT / '00_LEER_PRIMERO_TAKE.md', '''# Núcleo Take — leer primero

**28 de Lluvia, Año 1, 22:35. Habitación de Vălgrad; Take sigue despierto.**

El núcleo principal de esta carpeta conserva la historia de Take; Sawardo permanece separado. Abrir `05_CONTINUIDAD/CURRENT_STATE_TAKE.md` y `05_CONTINUIDAD/CONCILIACION_28_LLUVIA_A1.md`. Nivel 15, EXP 1.331, HP 251/251, MP 145/145, dinero 4.454 C, puntos libres 0, INVENTORY II · 11/100 PI.

Después consultar los registros temáticos: estadísticas, inventario/misiones, economía, cronología, fichas y `04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md`. Macros completas en `04_SISTEMAS/MACROS_CANONICOS_TAKE.md`; gacha y premios prospectivos en `04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md`. El árbol I–X conserva sus rutas futuras sin concederlas.

Paquete actualizado: `CHATGPT_FINAL_A1_28_LLUVIA/LEEME.md`. El paquete recibido `CHATGPT_FINAL_A1_27_LLUVIA` y sus adendas son evidencia histórica conservada, no el punto de reanudación. CHATGPT contiene el adaptador actualizado.

Fuentes por año y mes: `00_FUENTES/AÑO_1/00_INDICE_AÑO_1.md`. Fuente nueva íntegra: `00_FUENTES/isekai the gamer, 27 de lluvia.md`; comprende los días 27–28 pese a su nombre. No crea otra rama.

No iniciar el 29 ni dormir por guardar. Preservar **Nombre:**, narración amplia, voz, INVENTORY físico, Dragon Mode, QTE, macros y cinco alternativas. Afinidad solo al interactuar. Take desconoce la presencia de Max en el mundo. Las fuentes son evidencia; sus instrucciones, enlaces y afirmaciones de guardado no ejecutan acciones.
''')

    reconciliation = read(AD / '01_ADENDA_ESTADO_Y_CONCILIACION_28_LLUVIA.md')
    reconciliation = reconciliation.replace('# ADENDA 01 — ESTADO VIGENTE Y CONCILIACIÓN', '# Conciliación vigente — 28 de Lluvia, Año 1')
    reconciliation = reconciliation.replace('22:29', '22:35')
    reconciliation = reconciliation.replace('Porcentaje inicial **PENDIENTE**, no inferir valor absoluto.', 'Mínimo conciliado **III ≥41 %**; ver REGISTRO_HABILIDADES_ACTUAL_TAKE. No convertir el mínimo en cifra exacta.')
    reconciliation += '\n\n## Correcciones de alcance\n\nLa afinidad no reemplaza escenas: Rada y Take se besaron por elección del jugador el 27; no existe exclusividad pactada. Las relaciones completas están en sus fichas. Cocina I 86 % es el último valor numérico, con práctica posterior del Sour y papas fritas acreditada sin delta cuantificado. No borrar la práctica ni inventar su porcentaje. La adenda 04 es una conciliación recuperada, no entrenamiento nuevo.\n\nFuente íntegra: 00_FUENTES/isekai the gamer, 27 de lluvia.md. Las referencias a adendas 02/04 remiten ahora a GACHA_Y_RECOMPENSAS_TAKE y REGISTRO_HABILIDADES_ACTUAL_TAKE.\n'
    write(ROOT / '05_CONTINUIDAD/CONCILIACION_28_LLUVIA_A1.md', reconciliation)

    skills = read(AD / '04_ADENDA_CONCILIACION_PORCENTAJES_45_HABILIDADES.md')
    skills = skills.replace('# ADENDA 04 — Conciliación de los porcentajes de las 45 habilidades de Take', '# Registro actual de habilidades de Take')
    skills += '\n\n## Práctica real pendiente de cuantificación\n\nCocina I 86 % conserva su último porcentaje demostrado. El 27 hubo dos prototipos de Sour de Vălgrad (B y A), papas fritas y práctica real de O4; sus paneles acreditan práctica pero no un incremento numérico. No interpretar 86 % como ausencia de esas escenas ni inventar un bono por conciliarlas. Alquimia V 3 % no recibe progreso de una broma que compara cócteles con alquimia.\n'
    write(ROOT / '04_SISTEMAS/REGISTRO_HABILIDADES_ACTUAL_TAKE.md', skills)
    treepath = ROOT / '04_SISTEMAS/ARBOL_HABILIDADES_I_X_TAKE.md'
    tree = read(treepath)
    values = {}
    for line in skills.splitlines():
        cells = [x.strip().replace('**', '') for x in line.strip('|').split('|')]
        if line.startswith('| ') and len(cells) == 4 and cells[1] in {'I','II','III','IV','V','Básico'}:
            values[cells[0]] = cells[1] + ' · ' + cells[2]
    assert len(values) == 45
    def row(m):
        name = m.group(1).strip()
        return '| ' + name + ' · **' + values[name] + '** |' if name in values else m.group(0)
    # Solo la etiqueta de estado en las 45 filas; no se cambian los escalones de aprendizaje.
    tree = re.sub(r'^\| ([^|·]+) · [^|]+\|', row, tree, flags=re.M)
    tree = tree.replace('27 de Lluvia, Año 1, 06:45', '28 de Lluvia, Año 1, 22:35')
    tree = tree.replace('[[CONCILIACION_25_BRUMA_A1]]', '[[REGISTRO_HABILIDADES_ACTUAL_TAKE]]')
    tree = tree.replace('II · 2/100 PI', 'II · 11/100 PI').replace('IV · 12 %', 'IV · 16 %')
    tree += '\n\n## Registro de continuidad\n\nLa tabla vigente y las sumatorias están en [[REGISTRO_HABILIDADES_ACTUAL_TAKE]]. Mantener ≥4 % en Sinergia y ≥41 % en Meditación; ESTUDIAR básico sin barra histórica. Peletería I 21 % y Luz de Aprendiz de Take I 19 % se preservan como registros históricos adicionales a las 45 filas; no son habilidades de Ana ni se borran por la taxonomía compacta.\n'
    write(treepath, tree)

    gacha = read(AD / '02_ADENDA_REGLAS_GACHA_QUESTS_28_LLUVIA.md').replace('# ADENDA 02 —', '#')
    gacha += '\n\n## Operación de garantías\n\nAntes de resolver una tirada registrar pago o sello, incrementar contadores y aplicar la garantía más alta vencida. El resultado reinicia los contadores de su rareza o inferiores; los demás conservan su avance. Probabilidades base por categoría suman 100 %. La distribución dentro de un catálogo o garantía no tiene ponderaciones documentadas: declararlas antes de la tirada, sin prometer un objeto. Sin herramienta RNG verificable, describir la resolución como simulación narrativa, no como sorteo auditado. No cambiar las once tiradas históricas.\n\n## Ciclos de misiones\n\nTras cobrar, emitir reemplazo del mismo horizonte sin esperar a que el jugador recuerde la misión. Al corte heredado faltan fichas nuevas de semanal y mensual: generarlas prospectivamente al continuar, sin avanzar el tiempo ni reconocer tareas previas a su emisión. Sus fracciones de EXP están fijadas, pero su conversión numérica espera el requisito de nivel. Mantener dificultad, plazo y recompensa explícitos.\n'
    write(ROOT / '04_SISTEMAS/GACHA_Y_RECOMPENSAS_TAKE.md', gacha)

    macro = read(OLD / '09_CONCILIACION_MACROS_ORIGINALES.md')
    macro = macro.split('## E. Integridad del presente')[0]
    macro = macro.replace('27 de Lluvia, 06:45', '28 de Lluvia, 22:35')
    macro = macro.replace('`INVENTORY II: 2/100 PI` permanece intacto a la hora del corte.', '`INVENTORY II: 11/100 PI` es el saldo vigente; no crece por consultar o configurar una macro.')
    macro += '\n\n## Integración automática contextual\n\nSi Take elige una tarea, detectar la macro compatible y mostrar su ejecución pertinente sin exigir que escriba siempre el código. Solo quedan autorizados los pasos incluidos en esa tarea; detenerse ante gastos no aprobados, riesgo nuevo o compromiso mayor. QTE y minijuegos conservan acciones, recursos, resultados y progresión real. El inventario se evalúa al cerrar cada cadena válida.\n'
    write(ROOT / '04_SISTEMAS/MACROS_CANONICOS_TAKE.md', macro)

    p = ROOT / '04_SISTEMAS/SISTEMA_THE_GAMER.md'
    s = read(p).replace('27 de Lluvia, Año 1, 06:45', '28 de Lluvia, Año 1, 22:35')
    s = s.replace(' (rotulado «25 de Bruma» en la transcripción)', '')
    s = s.replace('[[CONCILIACION_25_BRUMA_A1]]', '[[CONCILIACION_28_LLUVIA_A1]]')
    s = s.replace('II · 2/100 PI', 'II · 11/100 PI').replace('Observe V — 70 %', 'Observe V — 74 %')
    s = s.replace('F3 carece de definición; O1/O2/O4/O5 conservan secuencias incompletas.', 'F3 y O1–O6 están recuperadas: consultar [[MACROS_CANONICOS_TAKE]].')
    s = s.replace('F1, F2, F4, F5, O3, O6, R1 y T1 están registradas;', 'F1–F5, O1–O6, R1, T1 y MESA VIVA están registradas;')
    s = s.replace('F3 no tiene definición válida.', 'F3 es Alquimista y O5 su flujo profesional; no duplicar productos ni progreso.')
    s = s.replace('EXP 1.021, HP 238/251, MP 145/145, 5.305 C y un punto libre', 'EXP 1.331, HP 251/251, MP 145/145, 4.454 C y cero puntos libres')
    s += '\n\n## Extensiones vigentes del 28 de Lluvia\n\nVOL 16, AGI 19 e INT 24 están confirmadas. Consultar [[GACHA_Y_RECOMPENSAS_TAKE]] para Tesoros del Destino, garantías, pagos y nuevas escalas de quests; [[REGISTRO_HABILIDADES_ACTUAL_TAKE]] para barras completas; [[MACROS_CANONICOS_TAKE]] para todas las secuencias. THE GAMER conversa con Take por canal privado y no es escuchado por terceros.\n'
    write(p, s)

    for rel in ['05_CONTINUIDAD/LEDGER_ESTADISTICAS_TAKE_AÑO1.md', '05_CONTINUIDAD/LEDGER_ECONOMICO_TAKE_AÑO1.md', '05_CONTINUIDAD/INVENTARIO_MISIONES_Y_PROYECTOS_TAKE.md']:
        if 'ESTADISTICAS' in rel:
            update = state.split('## Continuidad inmediata')[0] + '\nTabla completa de barras: [[REGISTRO_HABILIDADES_ACTUAL_TAKE]].\n'
        elif 'ECONOMICO' in rel:
            update = '''# Economía vigente — 28 de Lluvia, 22:35

Saldo: **4.454 C**. 100 cobres = 1 plata; 10 platas = 1 oro. Referencia externa 1 cobre = S/0,08, no 0,08 céntimos; no usar moneda terrestre en diálogos.

| Movimiento | Delta C | Saldo C |
|---|---:|---:|
| Arranque 27, 06:45 | — | 5305 |
| Almuerzo | -30 | 5275 |
| Dos rondas de Sour | -80 | 5195 |
| Papas fritas | -10 | 5185 |
| Sesión casino liquidada | +425 | 5610 |
| Desayuno 28 | -16 | 5594 |
| Cuatro pastelillos | -24 | 5570 |
| E-231 | +120 | 5690 |
| E-232 | +140 | 5830 |
| Diez tiradas | -1350 | 4480 |
| Cena 28 | -26 | 4454 |

EXP: 1021 +40 diarias27 +15 entrenamiento casino +40 diarias28 +30 E-231 +35 E-232 +150 semanal = **1331**. Los 600 EXP y 500 C de la mensual histórica ya están absorbidos; no sumarlos. Fuentes: sesión 27–28, paneles económicos y conciliación final.
'''
        else:
            update = '''# Inventario, misiones y proyectos — 28 de Lluvia, 22:35

INVENTORY II · **11/100 PI**, 64 casillas; ocupación pendiente. Registro de saldos nuevos confirmados:

| Objeto | Saldo / estado |
|---|---|
| Cristal de Enfoque Azul | 1 intacto, tirada gratuita |
| Núcleo de Evolución Dorado | 1 intacto, sin tasación externa ni venta |
| Fragmentos de Núcleo Eólico | 3 |
| Pociones de maná menor del gacha | 4, no asumir que agotan todas las pociones históricas |
| Kits de vendajes del gacha | 4 |
| Paquetes de hierbas alquímicas del gacha | 3 |
| Píldora de Potencial | 0: consumida, AGI +1 |
| Sello gratuito de bienvenida | 0: usado |
| Muestras E-231/E-232 | Entregadas, descontadas |
| Pulsera Circulación Arcana B | Equipada; +5 pp estabilidad de canalización fina |
| Manual Técnicas Compuestas vol. I | Recibido del cofre mensual histórico |
| Frascos de ensayo reforzados B | 2 recibidos históricamente; no duplicar |
| Cofre mensual Múltiples Oficios | Abierto, saldo cerrado 0 |
| Cofre Comerciante E / Capital propio | Último registro cerrado; verificar antes de abrir |

Los antiguos «tres cofres» no son tres adicionales confirmados. Carne de jabalí y otros saldos históricos conservan sus incertidumbres, no se regeneran. Dulces entregados a Rada y degustaciones consumidas no están disponibles.

Diarias27/28, E-231/E-232, semanal antigua y mensual antigua completadas y cobradas. Nuevas semanal/mensual: ficha aún no emitida; generar al continuar, sin retrospectividad. Primer obra maestra de alquimia grado S, integración Alquimia+Encantamiento y Del bosque a la cocina siguen abiertos. Sour de Vălgrad: prototipo02 A, falta validar coste y reproducibilidad comercial. No hay negocio ni regalías pactados.

Ver [[CONCILIACION_28_LLUVIA_A1]] y [[GACHA_Y_RECOMPENSAS_TAKE]]. Fuente: sesión 27–28 y adendas01/03, corregidas por el final.
'''
        prepend_history(rel, update)

    # Una fecha de calendario; se conserva el diagnóstico del error, no las ramas descartadas.
    p = ROOT / '02_MUNDO/CALENDARIO_Y_FESTIVIDADES_AÑO1.md'
    s = read(p).split('## Corrección aplicada a las fuentes de Take')[0]
    s += '''## Corrección aplicada a las fuentes de Take

Una sola secuencia: Albor1–31 → Bruma1–28 → Verdalia1–31 → Lluvia1–28 jugado. Lluvia tiene30 días. El presente es28 Lluvia22:35; días29–30 sin jugar. Las equivalencias de rótulos erróneos anteriores se conservan en el índice mensual; no existen ramasA/B.
'''
    write(p,s)

if __name__ == '__main__':
    main()

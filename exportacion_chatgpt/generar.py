"""Exportación por capas. Solo escribe paquetes; nunca modifica el canon.

Ejecutar desde cualquier directorio: python exportacion_chatgpt/generar.py
--dest permite verificar una generación aislada; --validar comprueba la existente.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
SOURCE = '00_FUENTES/historia_original/AÑO_3/20_Ventisca_01_a_26_Año_3.md'
ROOTS = ['01_CANON', '02_MUNDO', '03_PERSONAJES', '04_SISTEMAS',
         '05_CONTINUIDAD', '06_AGENTES', '07_ROLEPLAY', '08_NOVELA',
         'AMISTADES_DE_LA_TIERRA_DE_MAX', 'FINANZAS']
ACTIVE = ['Max38', 'Serath_Vale', 'Aria', 'Misa', 'Amane', 'Jasmine',
           'Haruto_Kazagami', 'Leo_Mercer', 'Ren', 'Biro', 'Ryu_Gutierrez',
           'Kenji_Gutierrez', 'Elian_Gutierrez', 'Nicanor_Gutierrez', 'Eloy_Huaman',
           'Dalia_Huaman', 'Tobias_Paredes', 'Maura_Quispe', 'Esteban_Cardenas',
           'Rosa_Quispe', 'Celina_Paredes']
POV = ['Natalia_Thornwell', 'Elise_Goldcrest', 'Vivienne_Silverstream',
       'Yuki_Moriyama_Lady_Marianne', 'Cecilia', 'Sayaka_Fujimoto_Evelyn_Cross',
       'Goran', 'Darian', 'Galwin_Gearwright', 'Kael_Ironheart', 'Aldric_Theron',
       'Rowan_Theron', 'Efrain_Quispe_Aramayo', 'Kazuki', 'Liora']
SYSTEMS = ['04_SISTEMAS/SAWARDO.md', '04_SISTEMAS/POWERS_AND_SKILLS.md',
           '04_SISTEMAS/DUNGEONS.md', '04_SISTEMAS/OBJETOS_MAGICOS_DND_PATHFINDER_ANALISIS.md',
           '02_MUNDO/SAN_JERONIMO_DE_LOS_CARDENAS.md', '02_MUNDO/VALTHERA.md',
           '05_CONTINUIDAD/KNOWLEDGE.md']
WORLD = ['05_CONTINUIDAD/CALENDARIO_MUNDIAL_CANONICO.md',
         '05_CONTINUIDAD/CALENDARIO_CUMPLEANOS_CIRCULO_DE_MAX.md',
         '05_CONTINUIDAD/REGISTRO_DE_EDADES_Y_CUMPLEANOS.md',
         'FINANZAS/FINANZAS_CANON_VIGENTE.md',
         '05_CONTINUIDAD/AUDITORIA_PREINTEGRACION_ISEKAI_10_A_26_VENTISCA_A3.md',
         '05_CONTINUIDAD/INFORME_PROPAGACION_PERSONAJES_SAN_JERONIMO_26_VENTISCA_A3.md']
WARNING = ('> Consulta documental: conserva cortes históricos, hipótesis y discrepancias. '
           'La escena primaria y las correcciones vigentes prevalecen. No conviertas '
           'un estado antiguo, una ruta PENDIENTE ni un rumor en un hecho nuevo. '
           'El presente de esta edición está en 01_PRESENTE_Y_ULTIMA_ESCENA.md. '
           'El legado post-Dragon Mask y la recuperación de Max se consultan en '
           'ARCO_POST_DRAGON_MASK_Y_LEGADO_SAN_JERONIMO.md.\n\n')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(rel):
    return (ROOT / rel).read_text(encoding='utf-8-sig')


def folded(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower())
                   if unicodedata.category(c) != 'Mn')


def module(rel):
    return '\n\n---\n\n# DOCUMENTO: ' + rel + '\n\n' + read(rel).strip() + '\n'


def sections(text):
    """Secciones completas: nunca corta párrafos ni tablas por presupuesto."""
    return re.split(r'(?=^## (?!#))', text, flags=re.M)


def portrait(rel):
    parts = sections(read(rel))
    selected = []
    for section in parts[1:]:
        heading = folded(section.splitlines()[0])
        if any(x in heading for x in ['identidad estable', 'voz y comportamiento',
                                      'voz vigente', 'personalidad', 'forma de hablar']):
            selected.append(section.strip())
    # Fichas pequeñas nuevas: completas, para no perder sus límites y su estado.
    if len(read(rel).encode('utf-8')) < 6000 or not selected:
        return module(rel)
    if Path(rel).stem in ACTIVE + POV:
        recent = [s.strip() for s in parts[1:]
                  if re.search(r'estado vigente al corte de ventisca|26.*ventisca|addendum.*ventisca|10.*ventisca|30.*ambar', folded(s.splitlines()[0]))]
        current = [s for s in recent
                   if re.search(r'26.*ventisca|addendum.*26.*ventisca', folded(s.splitlines()[0]))]
        recent = current or recent
        selected.extend(s for s in recent if s not in selected)
    return ('\n\n---\n\n# RETRATO: ' + rel + '\n\n'
            '> Extractos literales de identidad/voz y, para el elenco cercano, cortes recientes. '
            'No sustituyen la ficha completa. Edad y estado actual se contrastan con los registros.\n\n'
            + '\n\n'.join(selected) + '\n')


def inventory():
    """Biblioteca sin pérdida de Markdown derivado: incluso auditorías, bajo demanda."""
    return sorted(p.relative_to(ROOT).as_posix() for folder in ROOTS
                  for p in (ROOT / folder).rglob('*.md'))


def payloads():
    # Una cápsula editorial fechada nunca se reutiliza silenciosamente con fuentes nuevas.
    guard = json.loads((HERE / 'corte_revisado.json').read_text(encoding='utf-8'))
    for rel, expected in guard.items():
        if digest((ROOT / rel).read_bytes()) != expected:
            raise ValueError('Cambió el presente o la fuente: revisar PRESENTE.md y el corte antes de exportar: ' + rel)
    source = read(SOURCE)
    marker = 'Día 985 — 26 de Ventisca, Año 3,'
    assert marker in source, 'No se encontró el corte final del día 985; revisar el extracto.'
    start = source.rindex(marker)
    end_marker = '\n---\n\n**User:**'
    end = source.find(end_marker, start)
    scene = source[start:end if end != -1 else len(source)].strip()
    assert 'KURONO' in scene and '26 de Ventisca' in scene
    out = {}
    out['SUBIR_A_CHATGPT/00_MOTOR_RP.md'] = (HERE / 'ARRANQUE.md').read_text(encoding='utf-8')
    out['SUBIR_A_CHATGPT/01_PRESENTE_Y_ULTIMA_ESCENA.md'] = (
        (HERE / 'PRESENTE.md').read_text(encoding='utf-8')
        + '\n\n---\n\n# ÚLTIMA ESCENA — EXTRACTO LITERAL\n\nProcedencia: ' + SOURCE
        + '\nDesde el corte final del día 985 hasta el cierre narrativo de la fuente. '
        'Se conservan texto, rumores y alternativas; las propuestas posteriores no son presente operativo.\n\n' + scene + '\n')
    persons = [r for r in inventory() if r.startswith('03_PERSONAJES/')
               and Path(r).stem in ACTIVE + POV]
    out['SUBIR_A_CHATGPT/02_VOCES_DEL_ELENCO.md'] = (
        '# Voces e identidades — consulta por nombre\n\n' + WARNING
        + 'Incluye retratos del elenco cercano y de los principales POVs de Aldoria. '
        'TODAS las fichas del resto del elenco están en la biblioteca, localizables en el índice del motor. '
        'Buscar el nombre antes de un POV; cargar su ficha completa para historia, '
        'habilidades o relaciones que estos extractos no cubran.\n'
        + ''.join(portrait(r) for r in persons))
    out['SUBIR_A_CHATGPT/03_SISTEMAS_Y_LUGAR.md'] = (
        '# Sistemas y escenario de San Jerónimo\n\n' + WARNING
        + 'No activar sistemas por leerlos. Max está recuperado al corte de reanudación; '
        'las restricciones médicas anteriores se leen en su fecha. Catálogos de objetos '
        'son referencias de diseño, NO inventarios de premios ya obtenidos.\n'
        + ''.join(module(r) for r in SYSTEMS))
    out['SUBIR_A_CHATGPT/04_CALENDARIO_CUENTAS_Y_MUNDO.md'] = (
        '# Fechas, edades, tesorería y vida fuera de cámara\n\n' + WARNING
        + '**Corte sincronizado:** 26 de Ventisca, Año 3, 21:56, día 985. '
        'El arco 10–26 está integrado. No retroceder a cortes antiguos ni tratar Estival, Doravia, Cosecha o Ámbar como futuros. '
        'Un presupuesto aprobado no equivale a gasto consumado; un cálculo pendiente no es saldo.\n'
        + ''.join(module(r) for r in WORLD))
    mapping = {}
    # Paquetes pequeños de documentos completos: preservan hechos y contexto causal.
    for group in ROOTS:
        batch, size, number = [], 0, 1
        for rel in [r for r in inventory() if r.startswith(group + '/')]:
            chunk = module(rel)
            if batch and size + len(chunk.encode('utf-8')) > 140_000:
                name = f'BIBLIOTECA_OPCIONAL/{group}_{number:02}.md'
                out[name] = '# Biblioteca: ' + group + '\n\n' + WARNING + ''.join(c for _, c in batch)
                mapping.update({r: name for r, _ in batch})
                batch, size, number = [], 0, number + 1
            batch.append((rel, chunk))
            size += len(chunk.encode('utf-8'))
        if batch:
            name = f'BIBLIOTECA_OPCIONAL/{group}_{number:02}.md'
            out[name] = '# Biblioteca: ' + group + '\n\n' + WARNING + ''.join(c for _, c in batch)
            mapping.update({r: name for r, _ in batch})
    index = '# Índice de consulta bajo demanda\n\nNo leer toda la biblioteca al arrancar. '
    index += 'Buscar en la carpeta OPTIMIZADO de Drive el archivo de la derecha cuando falte detalle. '
    index += 'Los documentos completos conservan fechas y posibles contradicciones del núcleo; no son todos presentes.\n\n'
    index += '| Documento del núcleo / término de búsqueda | Archivo contenedor que consultar en Drive |\n|---|---|\n'
    index += ''.join(f'| {r} | {name} |\n' for r, name in mapping.items())
    out['INDICE_BIBLIOTECA.md'] = index
    # El índice también viaja con el motor: ChatGPT sabe pedir un archivo real.
    out['SUBIR_A_CHATGPT/00_MOTOR_RP.md'] += '\n\n---\n\n' + index
    return out, mapping


def build(dest):
    out, mapping = payloads()
    sources = {r: digest((ROOT / r).read_bytes()) for r in inventory() + [SOURCE]}
    sources.update({p.relative_to(ROOT).as_posix(): digest(p.read_bytes())
                    for p in HERE.iterdir() if p.is_file() and p.suffix in ['.md', '.py', '.json']})
    boot_size = sum(len(t.encode('utf-8')) for p, t in out.items() if p.startswith('SUBIR_A_CHATGPT/'))
    old = ROOT / 'sawardo_CHATGPT/ARCHIVO_HISTORICO_MONOLITOS/01_NUCLEO_SAWARDO_COMPLETO_10_VENTISCA_AÑO3.md'
    old_size = old.stat().st_size if old.exists() else None
    reduction = round(100 * (1 - boot_size / old_size), 2) if old_size else None
    old_size_label = f'{old_size:,} bytes' if old_size else 'no disponible (monolito histórico eliminado)'
    reduction_label = f'{reduction}%' if reduction is not None else 'no calculada'
    out['LEEME.md'] = f'''# Sawardo para ChatGPT — edición optimizada

## Para jugar

1. Guarda la carpeta **OPTIMIZADO completa en Drive**, incluida BIBLIOTECA_OPCIONAL. Esa biblioteca debe estar disponible para consultas posteriores; no hace falta leerla entera al empezar.
2. Dale a ChatGPT el enlace real a esa carpeta mediante tu flujo habitual con Drive. **SUBIR_A_CHATGPT** conserva su nombre por compatibilidad: contiene los cinco documentos operativos, pero no requiere adjuntarlos al chat.
3. Envía: «Consulta esta carpeta de Drive. Lee primero 00_MOTOR_RP.md y 01_PRESENTE_Y_ULTIMA_ESCENA.md. Los demás archivos se consultan según la escena; usa el índice para buscar en BIBLIOTECA_OPCIONAL cuando falte detalle. No leas toda la carpeta de una vez. Reanudamos el 26 de Ventisca, Año 3, después de las 21:56. Mantén escenas extensas y a Max hablando. Preséntame cinco alternativas nuevas sin ejecutarlas».
4. ChatGPT debe buscar y abrir el módulo pertinente con su conexión disponible a Drive, sin pedirte adjuntos por defecto. Si no puede acceder, que identifique el archivo faltante y solicite su enlace o permiso. Las rutas locales del índice no se convierten automáticamente en enlaces de Drive.
5. Al terminar pide la transcripción literal disponible y los cambios de continuidad por separado. Guarda el tramo completo; no reemplaces chats con resúmenes.

La biblioteca conserva el Markdown derivado completo por documentos y temas, incluidos todos los personajes. Las fuentes mensuales completas permanecen en el núcleo de PC; el paquete incluye la última escena literal para reanudar. Esto no es una consolidación de fuentes ni una nueva auditoría del canon. Esta tarea prepara archivos locales: no confirma que estén subidos o accesibles en Drive.

## Resultado medido

- Arranque: 5 archivos, {boot_size:,} bytes UTF-8.
- Monolito anterior de referencia: {old_size_label}.
- Reducción de carga inicial en bytes: {reduction_label}.
- Biblioteca bajo demanda: {len(set(mapping.values()))} archivos; {len(mapping)} documentos íntegros.
- Fuente reciente incluida: corte final del día 26 de Ventisca, 21:56.

Se mide tamaño de archivos, NO tokens, velocidad de respuesta ni consumo real de contexto. No se ha probado dentro de tu cuenta de ChatGPT. La reducción elimina carga inicial innecesaria; no garantiza resolver otros problemas de rendimiento o límites de tu plan.

## Qué cambió

Motor breve sin tareas de PowerShell/Git como requisitos de cada turno; reglas de extensión y participación preservadas. Retratos para escenas y fichas completas bajo demanda. Documentos con procedencia, índice y hashes. Sin duplicar meses enteros en el arranque. El presente refleja el reloj y el colaborador ya corregidos en el núcleo; conserva como pendiente la discrepancia entre el disco sobre la mesa y la bolsa cerrada. La exportación no modifica el núcleo original.

## Regeneración y límites

Ejecutar GENERAR_NUCLEO_CHATGPT.ps1 en el núcleo genera esta edición y una copia idéntica en la carpeta externa sawardo_CHATGPT/OPTIMIZADO. El compilador anterior sigue disponible solo con -ArchivoCompleto; NO es la versión recomendada para jugar.

Si cambia la fuente mensual o CURRENT_STATE, el generador se detiene: hay que revisar PRESENTE.md y actualizar corte_revisado.json después de comprobar el nuevo corte. Nunca se adapta el presente a ciegas. La biblioteca se regenera desde los documentos del núcleo. VALIDACION.json registra integridad y cobertura; no certifica hechos narrativos contradictorios ni rendimiento de ChatGPT.

Los archivos viejos se conservan fuera de OPTIMIZADO. En Drive puedes mantener tu archivo histórico separado, pero dirige la sesión a OPTIMIZADO para no mezclar versiones. No se ha publicado nada en GitHub ni se ha escrito en Drive.

Orientación consultada: [OpenAI — aportar contexto pertinente y organizar proyectos](https://learn.chatgpt.com/docs/use-chatgpt#bring-the-right-context-into-chatgpt). La selección y división de este paquete es una decisión de diseño propia, no una garantía de OpenAI.
'''
    if boot_size >= 300_000:
        raise ValueError('Arranque excede presupuesto de diseño: 300.000 bytes. Revisar selección.')
    for name, text in out.items():
        if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text):
            raise ValueError('Control de texto inválido antes de escribir: ' + name)
    for name, text in out.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8', newline='\n')
    manifest = {'format': 1, 'cut': '26 Ventisca A3, día 985, última hora 21:56',
                'files': {n: digest((dest / n).read_bytes()) for n in out},
                'source_hashes': sources, 'module_map': mapping,
                'startup_bytes': boot_size, 'legacy_bytes': old_size,
                'reduction_percent': reduction}
    (dest / 'MANIFIESTO.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    validate(dest)


def validate(dest):
    manifest = json.loads((dest / 'MANIFIESTO.json').read_text(encoding='utf-8'))
    for name, expected in manifest['files'].items():
        data = (dest / name).read_bytes()
        assert digest(data) == expected, f'Hash distinto: {name}'
        text = data.decode('utf-8')
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f'Control inválido: {name}'
    for rel, expected in manifest['source_hashes'].items():
        assert digest((ROOT / rel).read_bytes()) == expected, f'Fuente cambió: {rel}'
    assert set(manifest['module_map']) == set(inventory()), 'Cobertura incompleta'
    for rel, target in manifest['module_map'].items():
        assert module(rel) in (dest / target).read_text(encoding='utf-8'), f'Módulo truncado: {rel}'
    boot = sorted((dest / 'SUBIR_A_CHATGPT').glob('*.md'))
    assert len(boot) == 5
    assert manifest['startup_bytes'] < 300_000, 'Arranque excede presupuesto de diseño'
    current = (dest / 'SUBIR_A_CHATGPT/01_PRESENTE_Y_ULTIMA_ESCENA.md').read_text(encoding='utf-8')
    source = read(SOURCE)
    start = source.rindex('Día 985 — 26 de Ventisca, Año 3,')
    end_marker = '\n---\n\n**User:**'
    end = source.find(end_marker, start)
    last = source[start:end if end != -1 else len(source)].strip()
    assert current.endswith(last + '\n'), 'Última escena no coincide literalmente'
    calendar = (dest / 'SUBIR_A_CHATGPT/04_CALENDARIO_CUENTAS_Y_MUNDO.md').read_text(encoding='utf-8')
    assert '21:56' in current and 'día 985' in calendar, 'Corte de Ventisca incoherente'
    assert 'CURRENT_STATE_26_VENTISCA_AÑO3' in calendar, 'Falta estado rector de Ventisca'
    assert 'el calendario derivado dice cierre de jornada' not in calendar, 'Excepción obsoleta'
    assert 'El presente rector está en Ámbar' not in current, 'Presente retrocedido a Ámbar'

    result = {'status': 'PASS', 'files_hashed': len(manifest['files']),
              'complete_modules': len(manifest['module_map']), 'startup_files': len(boot),
              'startup_bytes': manifest['startup_bytes'], 'reduction_percent': manifest['reduction_percent'],
              'utf8_control_check': 'PASS', 'literal_last_scene': 'PASS',
              'source_hashes_unchanged': 'PASS', 'chatgpt_runtime_test': 'NOT_RUN'}
    (dest / 'VALIDACION.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(dest))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--dest', type=Path)
    parser.add_argument('--validar', action='store_true')
    args = parser.parse_args()
    destinations = [args.dest] if args.dest else [ROOT / 'sawardo_CHATGPT/OPTIMIZADO',
                                                 ROOT.parent / 'sawardo_CHATGPT/OPTIMIZADO']
    for dest in destinations:
        (validate if args.validar else build)(dest.resolve())
        if not args.dest and not args.validar:
            (dest.parent / '00_LEER_VERSION_OPTIMIZADA.md').write_text(
                '# Versión recomendada para ChatGPT\n\n'
                'Usa [OPTIMIZADO/LEEME.md](OPTIMIZADO/LEEME.md). '
                'Guarda OPTIMIZADO completo en Drive. Pide a ChatGPT leer primero el motor '
                'y el presente; el resto se consulta según la escena. No hacen falta adjuntos por defecto.\n\n'
                'Los archivos completos antiguos de esta carpeta se conservan como respaldo. '
                'No los mezcles con el paquete optimizado: pueden contener un corte anterior '
                'y vuelven a cargar meses completos.\n', encoding='utf-8')

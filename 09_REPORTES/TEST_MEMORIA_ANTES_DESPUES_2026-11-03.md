# TEST de memoria Endosimbiosis — antes y después

Fecha: 2026-11-03. Línea base: [[REPORTE_ENDOSIMBIOSIS_MEMORIA_2026-11-03]]. El «antes» procede de ese informe; el «después» se midió en el árbol actual.

| Comprobación | Antes | Después |
|---|---|---|
| Notas esenciales | 10/10 | 10/10 |
| Marcadores `(por llenar)` | 17 | 3 |
| Pendientes con misión | 0/2 | 3/3 |
| Ruta de arranque | Tres indicaciones competían | `nucleo/start.md`; cuatro entradas enlazan el mapa de carpetas |
| Proyecto activo recuperable | Sin distinción | Take: 11 de Bruma, Año 1, 00:20 |
| Sawardo recuperable | Presente operativo sin pausa | Pausado voluntariamente: 26 de Ventisca, Año 3, 21:56; `DEF-1` lo reactiva cuando Max lo pida |
| Canario | Rojo por 59 archivos eliminados | Salida 0; sin rojos; tres avisos amarillos |
| Validadores | Un enlace wiki roto en la línea base | Sawardo correcto; Take base validado (29 archivos rectores) |

## Prueba de recuperación actual

1. **¿Qué se juega ahora?** `nucleo/state.md` y `NUCLEO_TAKE/00_LEER_PRIMERO_TAKE.md` devuelven Take, 11 de Bruma, Año 1, 00:20, ante la apuesta de Soren. Pasa.
2. **¿Dónde quedó Sawardo?** `nucleo/context.md`, `README.md` y `planes/DEFERRED.md` devuelven pausa voluntaria en 26 de Ventisca, Año 3, 21:56. Pasa.
3. **¿Cómo se reanuda?** `DEF-1` requiere que Max diga que quiere retomarlo. Pasa.
4. **¿Se perdió algún pendiente?** Los tres pendientes vivos tienen ID y misión; el canario no detecta olvido ni diferidos vencidos. Pasa.
5. **¿Sigue separado el canon?** `NUCLEO_TAKE/AGENTS.md` prohíbe propagar a Sawardo sin instrucción expresa. Pasa.
6. **¿Dónde buscar?** `00_MAPA_DE_CARPETAS.md` está enlazado desde README, entrada, portal y contexto. Pasa.

**Resultado: 6/6 recuperaciones.** `VALIDAR_NUCLEO_PC.ps1` terminó correctamente; `NUCLEO_TAKE/VALIDAR_NUCLEO_TAKE_BASE.ps1` validó 29 archivos rectores. El canario salió con código 0.

## Límites

Todavía no hay un commit que incluya `nucleo/state.md`: el canario aún no puede comparar pendientes entre commits. Siguen tres campos personales sin completar. El modo Prosa observa cambios después de ocurrir; no bloquea acciones en tiempo real. Esta prueba verifica rutas y estados recuperables, no memoria narrativa exhaustiva ni exactitud de cada escena.

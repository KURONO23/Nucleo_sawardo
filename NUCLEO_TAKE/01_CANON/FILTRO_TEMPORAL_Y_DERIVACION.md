# Filtro temporal y derivación del mundo para Take

## Regla rectora

`TAKE_GAMER_A1` utiliza el mismo mundo físico, histórico y cultural del Núcleo Sawardo, pero comienza el 1 de Albor del Año 1. El narrador puede usar hechos mundiales que ya existan en esa fecha; no puede adelantar resultados, instituciones, recetas, tecnologías, relaciones o secretos desarrollados después.

## Capas de autoridad

1. Corrección explícita de Max.
2. Decisión explícita de Jhonatan sobre Take.
3. Escena efectivamente jugada en la rama Take.
4. Mundo compartido existente en la fecha narrativa.
5. Extensión de Moldavia compatible y registrada.
6. Inferencia declarada.

## Etiquetas temporales

- `BASE_MUNDIAL_AÑO1`: existía físicamente o culturalmente cuando Take llegó.
- `CONOCIDO_POR_TAKE`: Take lo aprendió legítimamente.
- `DESCONOCIDO_POR_TAKE`: existe, pero Take no lo sabe.
- `FUTURO_NO_DISPONIBLE`: surge después en la historia de Max y no puede filtrarse.
- `SECRETO_DIRECCION`: solo sirve para evitar contradicciones.
- `EXTENSION_MOLDAVIA`: desarrollo exclusivo de la rama aún no integrado al mapa principal.
- `PUNTO_DE_CONVERGENCIA_PENDIENTE`: una acción puede afectar o cruzar el canon principal; detenerse antes del contacto o alteración.
- `NO_CANON`: propuesta descartada o incompatible.

## Prueba antes de importar un elemento

Antes de usar información del Núcleo Sawardo, responder:

1. ¿Existía ya en la fecha de la escena?
2. ¿Era públicamente accesible en la región de Take?
3. ¿Take tiene una fuente legítima para conocerla?
4. ¿Depende de una acción futura de Max u otro personaje?
5. ¿Su uso cambiaría el canon principal?

Si 1–3 no pueden demostrarse, Take no recibe el dato. Si 4 es afirmativo, marcar `FUTURO_NO_DISPONIBLE`. Si 5 es afirmativo, registrar `PUNTO_DE_CONVERGENCIA_PENDIENTE`.

## Innovación paralela

Take puede descubrir por su cuenta una receta, técnica, negocio, ruta o aplicación que más tarde también aparezca en la historia de Max. No se invalida ni se copia retroactivamente: se registra como `DESARROLLO_PARALELO_TAKE` con fecha, recursos, participantes y alcance. Solo se detiene si sus consecuencias están a punto de cruzar la otra rama.


## Desarrollos paralelos confirmados en Vălgrad (`DESARROLLO_PARALELO_TAKE`)

- **«La Sanguchería del Aventurero» (`Carrito Sanguchero Modular` + `Plancha Arcana I`):** desarrollada e inaugurada por Take el 16 de Floris en el Mercado Viejo de Vălgrad junto al herrero local (4 módulos desmontables que ocupan 8 casillas en `INVENTORY III`; `Plancha Arcana I` con 3 zonas térmicas regulables que consume `12 MP cada 15 min`).
- **Alquimia culinaria (`Paladar Alquímico I → II`):** desarrollada por Take entre el 7 y el 20 de Floris combinando `Cocina` y `Alquimia` con hierbas y flores locales certificadas (*Hamburguesa floral de jabalí con caléndula* otorga `+1 Vigor temporal · 30 min`).
- **Prototipos de salchichas de jabalí (19–22 de Floris):** 40 salchichas elaboradas con carne de jabalí de crin negra (`D-014`); quedan **31 salchichas** y **48,00 kg de carne** en estasis de `INVENTORY III`, **pendientes de autorización sanitaria específica para venta comercial**.

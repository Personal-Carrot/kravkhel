# Kravkhel v3.48 — cambios (Fase 4: bloques numéricos)

- §14.7: se sustituye el párrafo «pendiente de desarrollo» por la sección «Bloque numérico».
- Familia 20: cinco glifos de magnitud con cuatro trazos iguales en r3–r6 (unidad 201111, vrek 202222, a-skolv 203333, e-thurk 204444, u-dralesk 205555). Un glifo numérico con trazos desiguales es corrupto por construcción.
- SW lleva el multiplicador (1–4) como marcas llenas contadas en una caja 2×2 con orden de relleno fijo; NE y SE quedan vacíos.
- Sello: (NW′ + 4·m) mod 7, con NW′ = 2 + 18·d. Verificado de forma exhaustiva: cualquier cambio de un trazo o de una marca altera el sello (0 fallos).
- Lectura: cadena de bloques de mayor a menor, sin bloque para magnitudes ausentes; -en no se dibuja; eco escrito = glifo de vath + bloque de unidad con el multiplicador.
- Concesión registrada: il, dok, lask y sern comparten NW y se distinguen solo por las marcas; los protegen el sello y el eco.
- §9: la línea de familias reservadas remite a §14.7.
- Validador: nueva regla para la familia 20 (r3–r6 iguales y no vacíos); `glifos_piloto_num.txt` = piloto + 5 numéricos, sin errores (42 glifos).

# Cambios v3.44 → v3.45

- **§9, «Geometría de NW» (nuevo):** seis ranuras fijas en rejilla 2×3 (r₁–r₆), un trazo máximo por ranura, de dos a seis trazos por logograma. Marca de familia en r₁–r₂ (inicio de la raíz, §13.5) y diferenciador en r₃–r₆.
- **Checksum:** NW′ = 1·r₁ + 2·r₂ + 3·r₃ + 4·r₄ + 5·r₅ + 6·r₆; glifo = (NW′ + 2·NE + 3·SE + 4·SW) mod 7. Verificado por enumeración exhaustiva: ningún cambio de un trazo ni intercambio de dos trazos distintos queda sin detectar. Ejemplos resueltos reescritos (glifo 2).
- **Derivación:** marca de derivación para sufijos de clase, una por bloque, en una banda bajo la celda; no cuenta para el checksum.
- **Compuestos:** cadena de bloques con ligadura; solo el bloque final lleva NE, SW y SE; cada bloque conserva su sello.
- **Nombres propios:** transparentes (bloques de raíces bajo un arco) u opacos (glifo de nombre asignado, registro del Archivo y familia reservada).
- §10 y versión v3.45. Siguiente: fase 2, tabla de marcas de familia y regla de distancia entre glifos.

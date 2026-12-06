# Cambios v3.12 → v3.13 (checksum de §9)

**Problemas del checksum anterior**
- Los diacríticos de SW (ganchos y arco cerrado) no tenían valor, así que el cálculo no era completable.
- Era una suma simple en módulo 6: no detectaba un trazo escrito en el cuadrante equivocado ni dos trazos intercambiados entre cuadrantes (en simulación, 100 % de esos errores pasaban sin detectarse).
- La redacción se contradecía («por instancia» frente a «tipos de trazo presentes») y el mismo párrafo aparecía dos veces.

**Nuevo cálculo**
- Glifo = (1×NW + 2×NE + 3×SE + 4×SW) mod 7. El peso es el orden de lectura horario.
- Siete glifos (0–6); el glifo 6 es nuevo.
- Valores nuevos: rol en SW (agente 1, paciente 2, benefactor 3, posesión 4) y aspecto en SE (horizontal 1, vertical 2).
- Detección: con pesos distintos y módulo primo, cualquier alteración de un solo trazo (añadir, quitar, cambiar tipo o mover de cuadrante) cambia el glifo.
- Ejemplo resuelto incluido en §9 (glifo 3; con la marca de tiempo mal ubicada pasa a 1).
- Se mantiene: el arco base de nombres propios es invisible para el cálculo.

§10: fila nueva. Versión v3.13.

**Pendiente de diseño:** dibujar el séptimo glifo del núcleo.

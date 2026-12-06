# Cambios v3.45 → v3.46 (fase 2 de los logogramas)

- **§9, «Marcas de familia»:** 15 familias con marca de dos trazos no vacíos en r₁ r₂. Cinco con trazos iguales (vr 11, kr 22, sk 33, dr 44, e-/emk- 55); el resto con pares distintos y ningún par en espejo. Familias reservadas con una ranura vacía: 05 nombre asignado, 20 bloques numéricos.
- **§9, «Código de glifo»:** seis dígitos por glifo, uno por ranura, con los valores de trazo. NW′ se calcula directo sobre los dígitos.
- **§9, «Distancia entre glifos»:** Hamming sobre seis ranuras, mínimo 2 entre cualquier par y 3 entre los pares de riesgo (pares a un segmento de §17.9, cardinales y direcciones, estados mek/dran/groth, vorl/krork).
- Raíces ordinarias: de tres a seis trazos (familia más al menos un diferenciador). Ejemplo resuelto reescrito con un glifo válido (120300, glifo del núcleo 0); errores de trazo movido e intercambiado, ambos detectados.
- **kravkhel_glifos_validar.py:** comprueba formato, marca de familia por inicio, distancia y calcula NW′. Probado: detecta pares de riesgo a distancia insuficiente.
- §10 y versión v3.46. Siguiente: fase 3, piloto de unos 30 glifos críticos.

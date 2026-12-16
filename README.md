# Kravkhel

**Lengua institucional del Reino de Kravenor** — gramática, léxico y sistema de escritura logográfica.

[![Licencia: CC BY-SA 4.0](https://img.shields.io/badge/Licencia-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/deed.es)

Este repositorio reúne la documentación normativa del **Kravkhel**, una lengua construida
(*conlang*) con fonología, morfología, sintaxis y un sistema de escritura cuadrantal propio.
El documento central es **[`GRAMATICA.md`](GRAMATICA.md)**; el resto del material lo acompaña
y lo ilustra. El corpus está concebido como el registro del *Archivo Central de Threlvar,
Sección de Lengua y Documentación Institucional*: ficticio, pero internamente coherente,
pensado para escribas, oficiales y administradores del reino.

- **Versión:** v3.140
- **Fecha de revisión:** 2026-12-12
- **Autor:** Personal-Carrot (alias VDcaldran · JustAWriter)
- **Estado:** documento consolidado; todas las secciones tienen el mismo estatus normativo.

---

## Contenido

| Archivo / carpeta | Descripción |
|---|---|
| **[`GRAMATICA.md`](GRAMATICA.md)** | **Documento principal.** Gramática completa (§1–§75): fonología, morfología, sintaxis, léxico, escritura, calendario, instituciones, cultura material, náutica, percepción, oficio, diplomacia, medida, exónimos, relato, cuerpo y subordinadas. |
| [`referencia/DICCIONARIO.md`](referencia/DICCIONARIO.md) | Índice alfabético de formas con glifo y remisión a la sección correspondiente. |
| [`referencia/GLOSARIO_KRAVENOR.md`](referencia/GLOSARIO_KRAVENOR.md) | Glosario español → kravkhel por temas (títulos, instituciones, milicia, calendario). |
| [`referencia/TEXTO7_Informe_de_campo.md`](referencia/TEXTO7_Informe_de_campo.md) | Texto de muestra: informe de campo. |
| [`referencia/TEXTO8_En_el_puesto.md`](referencia/TEXTO8_En_el_puesto.md) | Texto de muestra: en el puesto. |
| `glifos/` | 140 glifos de raíz, 24 marcas de banda (más 7 códigos reservados) y el registro de nombres asignados. |
| `laminas/` | Láminas en PNG/SVG: atlas, nombres, números, banda, sellos y textos con puntuación. |
| `herramientas/` | Scripts en Python: validadores, sello, dibujo en piel «estampa», transcriptor, generador del diccionario y escritura cursiva. |
| `cambios/` | Registro de cambios de la v3.48 a la v3.140 y [`DECISIONES.md`](cambios/DECISIONES.md), historial consolidado de conflictos, enmiendas y aparato de revisión. |
| [`LEEME.md`](LEEME.md) | Notas originales del paquete de distribución. |

## Por dónde empezar

1. Lee **[`GRAMATICA.md`](GRAMATICA.md)**; el índice de secciones está al principio del documento.
2. Consulta el **[diccionario](referencia/DICCIONARIO.md)** para localizar una forma y su glifo.
3. Para el sistema de escritura, revisa §9 (escritura cuadrantal), §14.7 y §41 (cursiva),
   y las láminas correspondientes en `laminas/`.
4. El historial de decisiones y correcciones está en `cambios/`; la v3.140 es la más reciente.

### Últimos cambios

- **v3.140** — Subordinadas: mientras, aunque y para que (§75); Texto 47, «Frente a la muralla».
- **v3.139** — Cuerpo: lo físico básico (§74); «cuento, fábula, poema, ficción» en §73; Texto 46, «La enfermería».
- **v3.138** — Relato (§73); Texto 45, «Lo que se dice en el paso».
- **v3.137** — Exónimos: los otros reinos (§72); Texto 44, «Los vecinos del Registro».
- **v3.136** — Forma y medida: el Patrón del Registro (§71); Texto 43, «La medida del Registro».
- **v3.135** — Diplomacia (§70); Texto 42, «La embajada».
- **v3.134** — Oficio, método y alquimia (§69); Texto 41, «El taller del reino».
- **v3.133** — Percepción y sentidos (§68); Texto 40, «Los cinco canales».
- **v3.132** — Plebeyo, siervo y esclavo (§67); Texto 39, «Condición».
- **v3.131** — Conceptos náuticos básicos (§66); Texto 38, «En el puerto».
- **v3.130** — Cueva, mapa y cerradura (§65); Texto 37, «La cueva del viajero».
- **v3.129** — Asentamientos por nivel (§64); Texto 36, «Del Registro a la frontera».
- **v3.128** — Corrección de *traidor* (§63) y actualización del Texto 35.

Consulta `cambios/` para el detalle completo.

## Herramientas

Los scripts requieren **Python 3**. La generación de PNG usa **Playwright + Chromium**:

```bash
pip install playwright
python3 -m playwright install chromium
```

Las rutas se resuelven desde la raíz del repositorio con
[`herramientas/kravkhel_rutas.py`](herramientas/kravkhel_rutas.py), así que las herramientas
funcionan desde cualquier directorio. Los validadores usan por defecto los archivos de
`glifos/` si no se les pasa una ruta:

```bash
python3 herramientas/kravkhel_glifos_validar.py
python3 herramientas/kravkhel_banda_validar.py
python3 herramientas/kravkhel_diccionario3.py   # regenera referencia/DICCIONARIO.md
```

También puedes indicar archivos concretos:

```bash
python3 herramientas/kravkhel_glifos_validar.py glifos/glifos_todos.txt
python3 herramientas/kravkhel_banda_validar.py glifos/banda_derivacion.txt glifos/banda_reservas.txt
```

Las láminas generadas se escriben en `laminas/`.

## Licencia y atribución

El contenido de este repositorio se distribuye bajo la licencia
[**Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)**](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
Puedes compartir y adaptar el material, incluso con fines comerciales, siempre que:

- des **atribución** adecuada y enlaces a la licencia;
- indiques si hiciste cambios;
- distribuyas tus contribuciones bajo **la misma licencia**.

El texto legal completo está en [`LICENSE`](LICENSE).

> **Atribución sugerida:** «Kravkhel, lengua institucional del Reino de Kravenor,
> v3.138, por Personal-Carrot (VDcaldran / JustAWriter) — publicado bajo CC BY-SA 4.0».

---

*Kravkhel y el Reino de Kravenor son obra de ficción de Personal-Carrot (VDcaldran / JustAWriter).
Cualquier parecido con lenguas, instituciones o lugares reales es coincidencia.*

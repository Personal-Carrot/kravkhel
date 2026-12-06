# Kravkhel v3.52 — cambios (Fase 6: auditoría)

**Auditoría de la tabla (104 glifos).** Distancias: 237 pares a 2, 767 a 3, el resto a 4 o más. Ningún trazo perdido produce otro glifo exacto.
- Hallazgo: *skest* (der. hablante) y *drost* (der. oyente) tenían distancia efectiva 1: las familias *sk-* (33) y *dr-* (44) son imágenes en espejo y el desgaste confunde / con \. Corregido: *drost* pasa de 444200 a 444210.
- Hallazgo: §9 decía «ningún par en espejo» y *sk/dr* lo es. Texto corregido.
- Regla nueva, **distancia efectiva ≥ 2** en pares de riesgo (no cuenta / frente a \ ni vertical frente a quebrada). Validador actualizado: 104 glifos sin errores.
- 113 pares no críticos tienen distancia efectiva 1; no se exige nada fuera de los pares de riesgo.

**Auditoría de la banda de derivación.**
- Agujero: la banda no entraba en el sello. Perder la banda entera (*thakav* → *thak*) o cambiarla por otra pasaba sin detectarse.
- Corrección: valor β (1–6) por marca, que entra en el sello: Glifo = (NW′ + 2·NE + 3·SE + 4·SW + 5·β) mod 7, con β = 0 sin banda. Toda pareja de marcas a distancia 2 tiene β distinto (probado por asignación) y ningún β vale 0. Los bloques sin banda no cambian; los numéricos tampoco.
- Código de la banda: 276 cambios de una celda, ninguno da otro código válido; una celda borrada se recupera.
- Formas cambiadas por riesgo de desgaste: punto, cruz, triángulo, cuadrado hueco (antes punto, anillo, triángulo, rombo). Los códigos no cambian.
- Ejemplo verificado en §9: *thakav*, sello 5; sin banda saldría 2.
- Capacidad: queda libre un solo código (342).
- Herramienta nueva: kravkhel_banda_validar.py. banda_derivacion.txt incluye β.

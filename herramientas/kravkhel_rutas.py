#!/usr/bin/env python3
"""Rutas del proyecto Kravkhel, resueltas desde la ubicación del repositorio.

Así las herramientas funcionan tanto si se ejecutan desde `herramientas/`
como desde la raíz del repositorio o desde cualquier otro directorio.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
GLIFOS = RAIZ / 'glifos'
LAMINAS = RAIZ / 'laminas'
HERRAMIENTAS = RAIZ / 'herramientas'
CAMBIOS = RAIZ / 'cambios'

REGISTRO_NOMBRES = GLIFOS / 'nombres_registro.txt'
DICCIONARIO = RAIZ / 'Kravkhel_Diccionario.md'


def _clave_version(ruta):
    m = re.search(r'v(\d+)\.(\d+)', ruta.name)
    return tuple(int(x) for x in m.groups()) if m else (0, 0)


_candidatas = list(RAIZ.glob('Kravkhel_Gramatica_Completa_v*.md'))
GRAMATICA = max(_candidatas, key=_clave_version) if _candidatas else RAIZ / 'Kravkhel_Gramatica_Completa.md'

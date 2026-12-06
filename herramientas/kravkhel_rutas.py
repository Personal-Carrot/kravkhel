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
REFERENCIA = RAIZ / 'referencia'

REGISTRO_NOMBRES = GLIFOS / 'nombres_registro.txt'
DICCIONARIO = REFERENCIA / 'DICCIONARIO.md'


def _clave_version(ruta):
    m = re.search(r'v(\d+)\.(\d+)', ruta.name)
    return tuple(int(x) for x in m.groups()) if m else (0, 0)


def _buscar_gramatica():
    for patron in ('GRAMATICA.md', 'GRAMATICA_v*.md', 'Kravkhel_Gramatica_Completa_v*.md'):
        candidatas = list(RAIZ.glob(patron))
        if candidatas:
            return max(candidatas, key=_clave_version)
    return RAIZ / 'GRAMATICA.md'


GRAMATICA = _buscar_gramatica()


def _version_gramatica(ruta):
    try:
        m = re.search(r'\*\*Versión:\*\*\s*(v\d+\.\d+)', ruta.read_text(encoding='utf-8'))
    except OSError:
        return ''
    return m.group(1) if m else ''


VERSION = _version_gramatica(GRAMATICA)


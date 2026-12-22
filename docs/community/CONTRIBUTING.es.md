<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por tu interés. Este es un repositorio de investigación cuyos números publicados están sellados, por lo que algunas reglas difieren de las de un proyecto común.

## Preparación

```bash
python -m pip install -r requirements.txt   # Python 3.11, 3.12 or 3.13
python make_provenance.py --verify && python run_all.py
pip install ruff interrogate   # only for the lint step of the gate
```

## Comprobaciones obligatorias

Cada cambio debe superar las siguientes comprobaciones (las mismas que ejecuta el CI):

```bash
python make_provenance.py --verify && \
python run_all.py && \
ruff format --check . && ruff check . && \
interrogate -c pyproject.toml code scripts tests run_all.py make_provenance.py
```

## Reglas

1. **Cada número publicado se verifica mediante una prueba.** Si un número cambia, cambia la prueba y explica el motivo en el pull request. Una funcionalidad nueva (un script, una verificación, un análisis) llega con una prueba en `tests/`, añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Nunca edites un archivo congelado.** Congelados: `env.json`, `output/`, `runs/`, `data/linkedin_ablation.json`, `docs/paper/`. Publica cualquier corrección en una fe de erratas con fecha o en una nueva versión, sin modificar el original.
3. **Comprueba el sello antes y después de tu cambio** con `python make_provenance.py --verify`. Archivos bajo el sello: 33, registrados en `runs/v0.1.0/manifest.json`. Bajo el sello: `env.json`, `output/`, `data/linkedin_ablation.json`. Congelados solo por esta regla, así que un cambio ahí no haría fallar la comprobación: `runs/` (archivos sellados: 0 de 3), `docs/paper/` (archivos sellados: 0 de 3); `.github/` y los archivos de la comunidad quedan fuera de él; si un archivo sellado debe cambiar, dilo en el pull request, porque exige un sello nuevo y una versión nueva.
4. **Ningún dato privado.** Ninguna ruta personal, token ni correo electrónico privado; la única excepción son los metadatos públicos del autor.
5. **Las decisiones van en un ADR** (`docs/adr/`), numerado y fechado, nunca reescrito.

## Contribuciones bienvenidas

Un comando de la documentación que falla; una comprobación de integridad que falla en una copia sin modificar; un número publicado que no coincide con su salida; un problema de dependencias; un desacuerdo científico o editorial, como issue público.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de 50 caracteres como máximo. Los cambios llegan a `main` solo mediante un pull request que pase las comprobaciones del CI.

Al contribuir aceptas que tu contribución se licencia bajo Apache-2.0 para el código y CC-BY-4.0 para texto y datos, como indica `NOTICE`.

## Seguridad

Informa las vulnerabilidades en privado; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).

<p align="center"><img src="assets/demo.gif" alt="ARA 1170 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1170 logo" width="120"></p>

# ARA 1170 — Compañero de Accesibilidad Física

**Un engranaje suave de cobre para tu día: rutas, transferencias, alcance, pausas y equipos — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1170/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1170 es un compañero local de lista de verificación para rutinas de accesibilidad física. Marcas cada ítem del entorno y del día — rutas de movilidad, transferencias, zonas de alcance, pausas y equipos — como `ok`, `attention`, `missing` o `na`, con pesos de 1 a 3. Calcula una puntuación ponderada, puntuaciones por categoría, una lista ordenada de prioridades prácticas con una próxima acción concreta y un plan de pausas para el día.

- Panel de cobre con engranaje suave: el engranaje gira a medida que mejora la puntuación; toca un estado para repuntuar al instante
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, solo biblioteca estándar de Python

## Interfaz

![ARA 1170](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1170 demo
./bin/ara1170 rotina exemplo/rotina.json
./bin/ara1170 grafico assets/grafico.svg
./bin/ara1170 serve   # http://127.0.0.1:11700
make check
```

## Demo determinista

```text
ARA 1170 — Compañero de Accesibilidad Física (demo, 2026-12-17)
- Clear main route                       mobility   ok         w3
- Grab bars checked                      transfers  missing    w3
puntuación 59.6 (attention) · 6/13 ok · 7 prioridades · 7 pausas cada 45 min
  ! Grab bars checked [missing] — Check support points and seat height before the next transfer.
```

## Ejemplo de entrada

Mira [`exemplo/rotina.json`](exemplo/rotina.json) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Los ítems llevan `name`, `category` (`mobility|transfers|reach|breaks|equipment`), `status` (`ok|attention|missing|na`) y `weight` (1–3); `work_minutes`, `break_every_min` y `break_minutes` opcionales dan forma al plan de pausas.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1170","porta":11700}` |
| GET | `/api/demo` | evaluación determinista de la demo |
| POST | `/api/rotina` | evalúa `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:11700`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es solo una lista local de planificación. **No** sustituye a un profesional de salud, fisioterapeuta, terapeuta ocupacional ni una evaluación formal de accesibilidad, y la puntuación es una ayuda para organizar la rutina, no un juicio clínico ni de seguridad. Detente y busca ayuda cualificada ante dolor, caídas o transferencias inseguras.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).

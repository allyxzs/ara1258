<p align="center"><img src="assets/demo.gif" alt="ARA 1258 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1258 logo" width="120"></p>

# ARA 1258 — Asistente de Flujo de Caja

**Asientos recurrentes en piloto automático — generados, sumados y sin duplicar, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1258/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1258 automatiza tareas repetitivas de flujo de caja (familia ARA 12xx — Trabajo, Negocios y Producción). Diseño: magenta / automatización de asientos recurrentes.

- Interfaz trilingüe EN (predeterminado) / PT / ES con selector y preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código
- Solo biblioteca estándar, cero dependencias

## Interfaz

![ARA 1258](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Python, standard library only.

```bash
./bin/ara1258 demo
./bin/ara1258 automate exemplo/regras.json
./bin/ara1258 grafico assets/grafico.svg
./bin/ara1258 serve   # http://127.0.0.1:12580
make check
```

## Demo determinista

```text
ARA 1258 - Cash Flow Assistant (demo, 2026-12-17)
25 occurrences · inflows 22500 · outflows 43410 · net -20910
- 2026-12-22 Market stock -450
- 2026-12-29 Market stock -450
- 2027-01-05 Market stock -450
- 2027-01-05 Payroll -9800
- 2027-01-05 Rent -2400
- 2027-01-10 Client retainer +7500
- 2027-01-12 Market stock -450
- 2027-01-15 Software -320
- 2027-01-19 Market stock -450
- 2027-01-26 Market stock -450
- 2027-02-02 Market stock -450
- 2027-02-05 Payroll -9800
```

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1258","porta":12580}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/automate` | ejecuta el análisis principal sobre el JSON de entrada |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina.

## Límites honestos

Es un organizador local de los números que proporcionas. **No** sustituye a un contador, asesor financiero ni registros oficiales, y sus indicadores son ilustrativos, no asesoramiento financiero. Confirma las decisiones con un profesional cualificado.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

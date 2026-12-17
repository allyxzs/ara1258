<p align="center"><img src="assets/demo.gif" alt="ARA 1258 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1258 logo" width="120"></p>

# ARA 1258 — Assistente de Fluxo de Caixa

**Lançamentos recorrentes no piloto automático — gerados, somados e sem duplicar, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1258/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1258 automatiza tarefas repetitivas de fluxo de caixa (família ARA 12xx — Trabalho, Negócios & Produção). Layout: magenta / automação de lançamentos recorrentes.

- Interface trilíngue EN (padrão) / PT / ES com seletor e preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código
- Só biblioteca padrão, zero dependências

## Interface

![ARA 1258](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Python, standard library only.

```bash
./bin/ara1258 demo
./bin/ara1258 automate exemplo/regras.json
./bin/ara1258 grafico assets/grafico.svg
./bin/ara1258 serve   # http://127.0.0.1:12580
make check
```

## Demo determinística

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

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1258","porta":12580}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/automate` | executa a análise principal sobre o JSON de entrada |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina.

## Limites honestos

É um organizador local dos números que você fornece. **Não** substitui contador, consultor financeiro nem registros oficiais, e seus indicadores são ilustrativos, não recomendação financeira. Confirme decisões com um profissional qualificado.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).

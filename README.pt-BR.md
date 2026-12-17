<p align="center"><img src="assets/demo.gif" alt="ARA 1170 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1170 logo" width="120"></p>

# ARA 1170 — Companheiro de Acessibilidade Física

**Uma engrenagem suave de cobre para o seu dia: rotas, transferências, alcance, pausas e equipamentos — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1170/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1170 é um companheiro local de checklist para rotinas de acessibilidade física. Você marca cada item do ambiente e do dia — rotas de mobilidade, transferências, zonas de alcance, pausas e equipamentos — como `ok`, `attention`, `missing` ou `na`, com pesos de 1 a 3. Ele calcula uma pontuação ponderada, pontuações por categoria, uma lista ordenada de prioridades práticas com uma próxima ação concreta e um plano de pausas para o dia.

- Dashboard de cobre com engrenagem suave: a engrenagem gira conforme a pontuação melhora; toque num status para repontuar na hora
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, só biblioteca padrão do Python

## Interface

![ARA 1170](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1170 demo
./bin/ara1170 rotina exemplo/rotina.json
./bin/ara1170 grafico assets/grafico.svg
./bin/ara1170 serve   # http://127.0.0.1:11700
make check
```

## Demo determinística

```text
ARA 1170 — Companheiro de Acessibilidade Física (demo, 2026-12-17)
- Clear main route                       mobility   ok         w3
- Grab bars checked                      transfers  missing    w3
pontuação 59.6 (attention) · 6/13 ok · 7 prioridades · 7 pausas a cada 45 min
  ! Grab bars checked [missing] — Check support points and seat height before the next transfer.
```

## Exemplo de entrada

Veja [`exemplo/rotina.json`](exemplo/rotina.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Os itens têm `name`, `category` (`mobility|transfers|reach|breaks|equipment`), `status` (`ok|attention|missing|na`) e `weight` (1–3); `work_minutes`, `break_every_min` e `break_minutes` opcionais moldam o plano de pausas.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1170","porta":11700}` |
| GET | `/api/demo` | avaliação determinística da demo |
| POST | `/api/rotina` | avalia `{"items":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:11700`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É apenas um checklist local de planejamento. **Não** substitui profissional de saúde, fisioterapeuta, terapeuta ocupacional nem avaliação formal de acessibilidade, e a pontuação é um auxílio para organizar a rotina, não um julgamento clínico ou de segurança. Pare e busque ajuda qualificada em caso de dor, quedas ou transferências inseguras.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).

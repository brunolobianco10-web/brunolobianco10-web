# Bruno da Silva Lo Bianco

I evaluate AI responses in Brazilian Portuguese and English. My focus is on factual support, missing context and how clearly a response communicates uncertainty.

I maintain [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution), a Python toolkit for comparing local RSS and Atom files. It flags duplicate links and shows which entries appeared, went missing or changed title. A missing entry may simply have fallen outside the publication window. The code and tests were developed with AI assistance.

[Run the offline examples](https://github.com/brunolobianco10-web/prime-core-distribution#try-the-examples) · [Comparison rules](https://github.com/brunolobianco10-web/prime-core-distribution/tree/main/prime_feed) · [Tests](https://github.com/brunolobianco10-web/prime-core-distribution/actions)

## Rota Fiscal · Offline study planner

[Rota Fiscal pilot 0.9](https://github.com/brunolobianco10-web/rota-fiscal-pilot) turns weekly availability into a weighted study plan for Brazilian civil service exams. It separates correct answers from confident ones and schedules follow-up reviews. The pilot runs locally in the browser. It includes Node.js checks for scheduling and backup integrity. Development and testing included AI assistance.

## When search misses the deciding rule

A schedule correction swapped two symbols. One model confirmed the wrong date when the search omitted the legend. The full study recorded 120 decisions across 30 synthetic cases. In a separate search test on the 12 Portuguese support cases, a second query and rank fusion brought complete evidence into the top four results for 9 cases, up from 4.

[Read the bilingual case study](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/README.md) · [Check the results offline](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/check.py)

## Archive · Two answers, the same score, different decisions

These examples come from PRIME CORE Open 2.0.0rc2. The [current version](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/CHANGELOG.md) retired the AI response evaluation workflow.

A library notice lists weekday opening hours. In both synthetic examples, one of two claims has a matching quote.

- [Brazilian Portuguese](https://github.com/brunolobianco10-web/prime-core-distribution/blob/e1d8bc1b591b6be601bf2eb251287e66fb6737d7/examples/case_ptbr.json) — The answer acknowledges that Sunday hours are unknown. I would keep that qualification and restore “Monday through Friday” in the opening sentence.
- [English](https://github.com/brunolobianco10-web/prime-core-distribution/blob/e1d8bc1b591b6be601bf2eb251287e66fb6737d7/examples/case_en.json) — The answer adds a closing time that the notice never gives. I would remove it.

[Review rubric](https://github.com/brunolobianco10-web/prime-core-distribution/blob/e1d8bc1b591b6be601bf2eb251287e66fb6737d7/docs/RUBRIC.md) · [Run the archived examples](https://github.com/brunolobianco10-web/prime-core-distribution/tree/e1d8bc1b591b6be601bf2eb251287e66fb6737d7#quick-start) · [ORCID](https://orcid.org/0009-0006-6743-5510)

## Em português

O [piloto do Rota Fiscal](https://github.com/brunolobianco10-web/rota-fiscal-pilot) distribui os estudos por prioridade. Ele mostra a diferença entre acertos totais e acertos sem dúvida e agenda revisões.

O [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution) compara arquivos RSS e Atom locais em Python. A versão atual identifica links duplicados, entradas novas, ausentes e com título alterado. Uma ausência, por si só, não confirma o cancelamento de um evento.

[Como uma legenda ausente mudou a resposta de um assistente](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/README.pt-BR.md) · O estudo registrou 120 decisões em 30 casos sintéticos. Em um teste de busca com os 12 casos de atendimento em português, uma segunda consulta com assistência de IA e a combinação das classificações elevaram de 4 para 9 o número de casos com todas as fontes necessárias entre os quatro primeiros resultados.

Avalio se a fonte sustenta cada afirmação. Nos dois exemplos da versão arquivada 2.0.0rc2, a ferramenta encontra uma citação em duas. A revisão precisa distinguir um limite bem comunicado de uma informação acrescentada sem base.

[Veja como executar o projeto em português](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/README.pt-BR.md).

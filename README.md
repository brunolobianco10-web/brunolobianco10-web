# Bruno da Silva Lo Bianco

I evaluate AI responses in Brazilian Portuguese and English. My focus is on factual support, missing context and how clearly a response communicates uncertainty.

I maintain [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution), an experimental Python toolkit developed with AI assistance. It checks quotations offline and leaves the final judgment to a reviewer.

## When search misses the deciding rule

A schedule correction swapped two symbols. One model confirmed the wrong date when the search omitted the legend. In 12 synthetic Portuguese cases, a second query and rank fusion brought complete evidence into the top four results for 9 cases, up from 4.

[Read the bilingual case study](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/README.md) · [Check the results offline](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/check.py)

## Two answers, the same score, different decisions

A library notice lists weekday opening hours. In both synthetic examples, one of two claims has a matching quote.

- [Brazilian Portuguese](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/examples/case_ptbr.json) — The answer acknowledges that Sunday hours are unknown. I would keep that qualification and restore “Monday through Friday” in the opening sentence.
- [English](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/examples/case_en.json) — The answer adds a closing time that the notice never gives. I would remove it.

[Review rubric](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/docs/RUBRIC.md) · [Run the examples](https://github.com/brunolobianco10-web/prime-core-distribution#quick-start) · [Tests](https://github.com/brunolobianco10-web/prime-core-distribution/actions) · [ORCID](https://orcid.org/0009-0006-6743-5510)

## Em português

[Como uma legenda ausente mudou a resposta de um assistente](https://github.com/brunolobianco10-web/brunolobianco10-web/blob/main/studies/evidence-retrieval/README.pt-BR.md) · Estudo com 30 casos sintéticos, 120 decisões com os registros completos e um teste de busca em português, com assistência de IA.

Avalio se a fonte sustenta cada afirmação. Nos dois exemplos, a ferramenta encontra uma citação em duas. A revisão precisa distinguir um limite bem comunicado de uma informação acrescentada sem base.

[Veja como executar o projeto em português](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/README.pt-BR.md).

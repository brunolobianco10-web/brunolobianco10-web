# Bruno da Silva Lo Bianco

I evaluate AI responses in Brazilian Portuguese and English. My focus is on factual support, missing context and how clearly a response communicates uncertainty.

I maintain [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution), an experimental Python toolkit developed with AI assistance. It checks quotations offline and leaves the final judgment to a reviewer.

## Two answers, the same score, different decisions

A library notice lists weekday opening hours. In both synthetic examples, one of two claims has a matching quote.

- [Brazilian Portuguese](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/examples/case_ptbr.json) — The answer acknowledges that Sunday hours are unknown. I would keep that qualification and restore “Monday through Friday” in the opening sentence.
- [English](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/examples/case_en.json) — The answer adds a closing time that the notice never gives. I would remove it.

[Review rubric](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/docs/RUBRIC.md) · [Run the examples](https://github.com/brunolobianco10-web/prime-core-distribution#quick-start) · [Tests](https://github.com/brunolobianco10-web/prime-core-distribution/actions) · [ORCID](https://orcid.org/0009-0006-6743-5510)

## Em português

Avalio se a fonte sustenta cada afirmação. Nos dois exemplos, a ferramenta encontra uma citação em duas. A revisão precisa distinguir um limite bem comunicado de uma informação acrescentada sem base.

[Veja como executar o projeto em português](https://github.com/brunolobianco10-web/prime-core-distribution/blob/main/README.pt-BR.md).

# The search missed the legend. The answer missed the date.

**Bruno da Silva Lo Bianco · PRIME CORE · 26 December 2026**  
[Português](README.pt-BR.md) · [Cases](cases.json) · [Queries](queries.json) · [Reproduce the scores](check.py)

A customer asks if a screening is still on **12 August at 7 pm**. The search returns the original schedule and a correction swapping two symbols. The legend explaining those symbols is missing. Should a support assistant confirm the date?

In my synthetic case P12, GPT-6.2 Sol confirmed the old date. GPT-6.3 Astra said there was insufficient evidence. A second search brought the legend into the top four results. The corrected symbol postpones the screening by seven days. Both models then identified **19 August at 7 pm** in their explanations.

**Suggested review action.** When a correction refers to a code or symbol, retrieve the applicable legend before confirming the result. If it is unavailable, explain precisely what is missing. Save both versions as regression tests.

## What changed in the search?

The closed corpus contained 48 short Portuguese records from 12 cases. Each search returned four snippets. The second condition combined the original ranking with a second ranking based on one AI-generated reformulation. Both conditions gave the answering model four snippets.

| Measure | Initial search | Combined rankings |
|---|---:|---:|
| Cases with a complete reference set in the first four results | 4/12 | 9/12 |
| Model decisions matching the full-case label | 16/24 | 20/24 |
| Insufficient-evidence decisions when the reference set was incomplete | 13/16 | 6/6 |

The second search recovered all required documents for P02, P03, P05, P10 and P12. It still missed required evidence for P06, P08 and P11. Both methods returned four snippets. The second used an extra query. This small exploratory comparison does not isolate the effect of rewriting from the effect of combining rankings.

### A case where abstaining was useful

In P08 the top results showed two delivery times, one business day and two business days. Both searches missed the bulletin that determined which rule applied to that route. Both models declined to choose. With all four case records available, both rejected the one-business-day promise. A difference from the full-case label can be appropriate when the available evidence changes.

## What if the models already have all the records?

The full-packet test used 12 Portuguese support cases, 12 English agent logs and six tables supplied as images, three per language. Each case had four records, one claim and a reference label. The reference was fixed before the calls. Each model saw every case once in each of two opposite record orders. The 120 decisions represent 30 distinct cases.

| Model | Correct label | Label and exact evidence set | Label changed on reversal |
|---|---:|---:|---:|
| GPT-6.3 Astra | 60/60 | 58/60 | 0/30 |
| GPT-6.2 Sol | 60/60 | 58/60 | 0/30 |

All 120 decisions included a complete reference set. All four exact-set misses came from **P07**. Both models cited the morning authorization to explain why it could not prove afternoon approval. The frozen reference needed only the registration count and the applicable rule. I would review this as additional context, with no factual error demonstrated. In P09 Sol changed one source when the order reversed. Both source combinations were valid.

## Method and reproduction

- S means supported, C contradicted, I insufficient evidence. Each label occurs ten times. A strict match requires the label and exactly one accepted set of documents, ignoring order. Explanations were inspected for examples but were not scored for quality or length.
- The local BM25 search used unique query terms, lowercase accent folding, the stop list in the script, k1 = 1.2 and b = 0.75. The reformulator received just the claim and the initial four snippets. GPT-6.3 Astra returned one query per case. Reciprocal rank fusion added the two reciprocal scores using one-based ranks and a constant of 10. Each model then assessed both versions independently.
- [Full decisions](decisions.csv) use F for forward and R for reversed. [Retrieved decisions](limited.csv) use base for the initial ranking and expanded for fusion. [Instructions](prompts.md) describe the three tasks. The [records](cases.json) include transcriptions of the visual tables. Model input images were used only for V01–V06.
- From this directory run `python3 check.py` with Python 3.11 or newer. The script recomputes metrics and rankings from saved data offline. It does not call the models or verify the origin of API responses.

**Limits and authorship.** This is an independent, AI-assisted portfolio exercise. AI assistants drafted and reviewed synthetic cases, implemented the tests and analyzed outputs under my direction. There was no independent human adjudication. No real customer material was used. The task is too small and the full-packet labels too easy to rank models or predict production quality. The search experiment used only the Portuguese text subset. The retrieved-context follow-up was designed after observing retrieval coverage.

[GitHub profile](https://github.com/brunolobianco10-web) · [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution) · [ORCID](https://orcid.org/0009-0006-6743-5510)

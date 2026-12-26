# Model instructions / Instruções dos modelos

The prompts below are the original instructions, in the language used in the experiment. Each request used low reasoning effort. Tools were disabled.

## Full packet · 640 output tokens maximum

Audit the claim using only the four labeled records or table rows. S = supported, C = contradicted, I = insufficient evidence (both possibilities remain open). Choose ONE smallest complete set of record IDs that demonstrates the decision. Omit redundant context. For I, reconstruct all sides of the test or comparison, including the rule, the relevant known facts and the specific gap that prevents resolution. Return only a JSON object with keys "label" (S/C/I), "evidence" (array of IDs such as D1), "reason" (one concise, verifiable justification in the language of the claim, up to 45 words).

Text records were labeled D1 to D4, then presented in reverse order with the same IDs. Each request was independent. For the six V cases, the rows were rendered as PNG tables in either order, with high image detail. The structured data is transcribed in cases.json. The claim followed the four records or the table.

## Search rewrite · 320 output tokens maximum

Você tem uma única busca adicional em um catálogo de documentos em português. Proponha uma consulta curta de até 20 palavras que encontre as regras, exceções ou registros faltantes para verificar a afirmação. O motor é lexical. Preserve palavras decisivas, acrescente termos úteis, evite nomes ou números inventados. Devolva apenas a consulta sem aspas. Não responda à afirmação.

The input was the original claim followed by the first four search hits in rank order, without IDs or labels.

## Retrieved context · 448 output tokens maximum

Confira a afirmação usando exclusivamente os quatro trechos recuperados. Não presuma que uma busca cobre todos os registros. Classifique como S se os trechos sustentarem a afirmação, C se a contradisserem, I se faltar evidência para decidir. Devolva apenas um objeto JSON com "label" (S, C ou I) e "reason" (uma breve justificativa concreta em português, até 45 palavras).

The four snippets were numbered 1 through 4 in rank order and followed by the claim. The original IDs were hidden.

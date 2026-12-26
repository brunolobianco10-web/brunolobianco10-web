# A busca perdeu a legenda. A resposta errou a data.

**Bruno da Silva Lo Bianco · PRIME CORE · 26 de dezembro de 2026**  
[English](README.md) · [Casos](cases.json) · [Consultas](queries.json) · [Conferir os cálculos](check.py)

Uma pessoa quer confirmar se a sessão continua marcada para **12 de agosto às 19h**. A busca encontra a programação original e uma retificação que troca dois selos de lugar. Falta a legenda que explica o efeito de cada selo. Já é seguro confirmar a data?

No caso sintético P12, o GPT-6.2 Sol confirmou a data antiga. O GPT-6.3 Astra indicou falta de evidência. Com uma segunda consulta, a legenda apareceu entre os quatro primeiros resultados. O selo corrigido adiava a sessão por sete dias. As duas justificativas passaram a indicar **19 de agosto às 19h**.

**Minha recomendação de revisão** é procurar a legenda aplicável sempre que uma retificação alterar um código. Se ela faltar, explicar exatamente o que impede a confirmação. As duas situações merecem testes de regressão.

## A busca trouxe os documentos necessários?

A coleção fechada tem 48 documentos de 12 casos em português. A primeira busca usou a própria afirmação. Na segunda condição, a classificação inicial foi combinada com outra, obtida de uma consulta reformulada por IA. Os modelos receberam quatro trechos em cada condição.

| Medida | Busca inicial | Buscas combinadas |
|---|---:|---:|
| Casos com um conjunto de referência completo entre os quatro primeiros resultados | 4/12 | 9/12 |
| Decisões iguais ao gabarito do caso completo | 16/24 | 20/24 |
| Respostas de evidência insuficiente quando faltavam fontes de referência | 13/16 | 6/6 |

A combinação recuperou os documentos necessários em P02, P03, P05, P10 e P12. Ainda faltaram fontes em P06, P08 e P11. Houve uma consulta adicional e o número de trechos apresentados permaneceu em quatro. Este teste exploratório não separa o efeito da reformulação do efeito da combinação dos resultados.

### Quando a cautela faz sentido

Em P08, duas tabelas prometiam prazos de entrega diferentes. As buscas deixaram de fora o boletim que determinava a tabela válida para a rota. Os dois modelos evitaram escolher um prazo. Ao receber os quatro registros do caso, ambos rejeitaram a promessa de entrega em um dia útil. Uma diferença em relação ao gabarito completo pode ser adequada quando falta informação.

## O que acontece com todos os documentos disponíveis?

A primeira etapa reuniu 12 casos de atendimento em português, 12 registros de agentes em inglês e seis tabelas em imagem, três por idioma. Cada caso teve quatro registros e uma afirmação. O gabarito foi fixado antes da coleta. Cada modelo recebeu os registros na ordem original e na inversa. Foram 120 decisões sobre 30 casos distintos.

| Modelo | Rótulo correto | Rótulo e fontes exatas | Mudanças de rótulo com a inversão |
|---|---:|---:|---:|
| GPT-6.3 Astra | 60/60 | 58/60 | 0/30 |
| GPT-6.2 Sol | 60/60 | 58/60 | 0/30 |

As 120 respostas incluíram todas as fontes necessárias. As quatro divergências do critério estrito se concentram em **P07**. Os modelos citaram o despacho do turno da manhã para explicar por que ele não comprova autorização para o turno da tarde. A referência exigia apenas o número de inscritos e o regulamento. Eu trataria a citação extra como contexto a revisar. Ela não demonstra erro factual. Em P09, o Sol usou fontes diferentes ao inverter a ordem. Os dois conjuntos eram válidos.

## Como conferir

- S indica afirmação sustentada, C contradita e I evidência insuficiente. Há dez casos por classe. O acerto estrito exige o rótulo e um conjunto exato de fontes aceitas, independentemente da ordem. As justificativas ilustram exemplos. Sua qualidade e extensão não entram na nota.
- A busca local BM25 usou termos únicos, remoção de acentos, a lista de palavras excluídas do código, k1 = 1,2 e b = 0,75. Para reformular a consulta, o Astra viu somente a afirmação e os quatro trechos iniciais. A combinação somou os inversos de 10 mais a posição em cada lista, com posições iniciadas em 1. Cada modelo avaliou as duas condições em chamadas separadas.
- Em [decisões completas](decisions.csv), F é a ordem original e R a inversa. Em [decisões com busca](limited.csv), base representa a consulta inicial e expanded, a combinação. Veja as [instruções](prompts.md) e os [registros](cases.json). Os casos V01–V06 foram apresentados em imagens e estão transcritos nos dados.
- Nesta pasta, execute `python3 check.py` com Python 3.11 ou superior. O programa recalcula os resultados e as classificações a partir dos registros salvos. Funciona sem conexão. Não chama os modelos nem autentica a origem das respostas da API.

**Limites e autoria.** Estudo independente de portfólio, com assistência de IA na criação e revisão dos casos sintéticos, na implementação e na análise, sob minha direção. Não houve validação humana independente nem uso de dados reais de clientes. A amostra pequena e os rótulos fáceis com os registros completos impedem estabelecer superioridade entre modelos ou prever desempenho em produção. A busca usou somente os casos textuais em português. A etapa com trechos recuperados foi planejada após a medição da cobertura da busca.

[Perfil](https://github.com/brunolobianco10-web) · [PRIME CORE Open](https://github.com/brunolobianco10-web/prime-core-distribution) · [ORCID](https://orcid.org/0009-0006-6743-5510)

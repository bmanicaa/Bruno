# Esqueleto do projeto de pesquisa — Agente embólico na EAMM para HSDC

30/11/2026 · @Bruno Manica

> **O que é este documento.** É o roteiro para escrever o projeto de pesquisa do zero, e não o projeto em si. Ele traz:
>
> - a tese e as perguntas;
> - o que cada seção do projeto deve conter e como argumentar;
> - a metodologia recomendada;
> - as referências de cada bloco;
> - os dados já verificados;
> - o que ainda falta.
>
> **Regras de uso.**
> - Nenhuma afirmação deste documento entra no projeto sem que o PDF correspondente esteja na pasta e tenha sido relido.
> - Itens marcados **[R]** foram verificados só no resumo. Itens marcados **†** só têm fonte secundária ou de congresso.
> - Os PDFs estão em `Referências/`, organizados por bloco. O que falta baixar está em `referencias_faltantes.txt`.

---

## 1. A tese

### 1.1 Em uma frase

> A evidência randomizada atual mostra que a EAMM reduz a reoperação no HSDC. Mas ela **não permite** dizer se o agente embólico (partículas, EVOH ou n-BCA) modifica esse efeito, porque as comparações entre agentes são todas entre ensaios e se confundem com o desenho de cada ensaio. A tese quantifica o que se pode e o que não se pode afirmar, e desenha o ensaio que responderia à pergunta.

### 1.2 O que a tese afirma

1. O efeito da EAMM pode ser estimado com precisão razoável por contexto (adjuvante à drenagem ou isolada).
2. A diferença entre agentes, estimada com os dados atuais, é uma **comparação observacional entre ensaios**, de credibilidade baixa. Ela não é uma estimativa causal.
3. É possível dizer **quanta informação falta** e **qual ensaio direto** (partículas vs líquidos) a forneceria.

### 1.3 O que a tese NÃO afirma (para não cair em armadilha)

- Que um agente é superior a outro.
- Que "não há diferença" entre agentes. O que a tese afirma é que os dados atuais não distinguem os agentes.
- Que um modelo estatístico, bayesiano ou de classe, resolve o confundimento entre agente e ensaio. Nenhum modelo resolve.

### 1.4 Por que isso é uma tese, e não só um artigo

São quatro produtos encadeados (seção 4): a síntese do efeito por contexto, o diagnóstico de credibilidade da comparação entre agentes, o desenho do ensaio necessário e a triangulação com dados observacionais. Cada um responde a uma pergunta diferente. Juntos, levam da evidência atual ao próximo passo de pesquisa.

---

## 2. Perguntas de pesquisa

| # | Pergunta | Tipo de resposta esperada | Eixo |
| --- | --- | --- | --- |
| P1 | Qual é o efeito da EAMM sobre a reoperação, e sobre AVC ou morte, em cada contexto (adjuvante vs isolada)? | Estimativa com intervalo, por contexto, com certeza GRADE | 1 |
| P2 | A classe do agente está associada a diferença no efeito da EAMM, entre ensaios? | Razão de OR entre classes com intervalo, sob vários priors, com credibilidade ICEMAN | 2 |
| P3 | Quanto da conclusão sobre o agente vem dos dados e quanto vem do prior? | Razão entre o DP posterior e o DP do prior, posterior sob prior vago vs informativo | 2 |
| P4 | Que ensaio direto partículas vs líquidos seria necessário, e com que tamanho, para mudar a conclusão? | Tamanho amostral e poder condicionais à evidência existente | 3 |
| P5 | As comparações dentro do ensaio e as coortes comparativas apontam na mesma direção? | Descrição da concordância ou discordância, com risco de viés (ROBINS-I) | 4 |
| P6 (opcional) | Do ponto de vista do custo, vale a pena fazer o ensaio de P4? | Valor esperado da informação amostral (EVSI) | 5 |

**Hipóteses**, formuladas como estimação e não como teste:

- **H1:** o efeito da EAMM sobre a reoperação é benéfico nos dois contextos, com intervalos que excluem a nulidade no contexto adjuvante.
- **H2:** o intervalo da razão de OR entre classes inclui tanto ausência de diferença quanto diferenças clinicamente relevantes. Ou seja, a evidência é inconclusiva sobre o agente.
- **H3:** com prior informativo, a conclusão sobre o agente é determinada sobretudo pelo prior.
- **H4:** um ensaio direto de tamanho factível (a calcular) mudaria substancialmente a incerteza.

---

## 3. Estrutura do projeto, seção por seção

Extensão sugerida para um projeto de ingresso: 8 a 12 páginas sem as referências. Ajustar ao modelo do programa (seção 8).

### 3.1 Título

- **Deve dizer:** a pergunta (agente), a população (HSDC), o desenho (revisão sistemática e meta-análise de ECRs) e o desfecho de interesse (o que a evidência permite concluir).
- **Opções:**
  - "Agente embólico na embolização da artéria meníngea média para hematoma subdural crônico: o que a evidência randomizada permite concluir e que ensaio é necessário"
  - "Embolização da artéria meníngea média no hematoma subdural crônico: síntese por contexto cirúrgico, credibilidade da comparação entre agentes embólicos e desenho do primeiro ensaio direto"
- **Evitar:** "o agente X é superior", "efeito de classe", "meta-análise em rede" no título. Isso promete algo que os dados não entregam.

### 3.2 Resumo (~250 palavras)

Contexto → lacuna → pergunta → métodos por eixo → produtos esperados. Escrever por último.

### 3.3 Introdução e problema (~1 página)

**Argumento, em 4 passos:**

1. **O HSDC recidiva após a drenagem.** A EAMM surgiu para reduzir essa recidiva.
   - Atenção: a taxa de recidiva precisa de fonte, que **ainda não está na pasta** (ver seção 8).
2. **Os ECRs grandes e a meta-análise mais recente mostram benefício da EAMM:** reoperação, RR 0,40 (IC 95% 0,31–0,52), 10 ECRs, n = 2.112, certeza moderada (Wong 2026).
3. **Os ensaios usaram agentes diferentes:**
   - partículas (EMPROTECT);
   - Onyx (EMBOLISE, MAGIC-MT, EMMA-Can, EMBOLISE 2);
   - Squid (STEM);
   - n-BCA (MEMBRANE).
4. **O agente tem custo diferente** (Palmiero 2026 [R]), e a escolha do agente hoje não tem base randomizada.

**Referências:** bloco 1 (ECRs principais e Wong) e Palmiero (bloco 3).

**Armadilha:** não apresentar os ensaios como se testassem agentes. Nenhum compara agentes.

### 3.4 Justificativa e lacuna (~1,5 página). É a seção que convence a banca

**Argumento, em 5 passos:**

1. **O que já se fez com ECRs:**
   - **Wong 2026:** 12 ECRs, sem análise por agente e sem separar EAMM isolada de adjuvante (*"not consistently feasible"*).
   - **Xi 2025** [R]: subgrupo por material embólico com 4 ECRs; o grupo de partículas é um único ensaio.
   - **Mortezaei 2026:** comparou Onyx vs não Onyx só para mortalidade (P = 0,52). Os próprios autores dizem não ter dados para mais.
   - **Mortezaei 2025** [R]: só líquidos, sem diferença.
   - **Chen 2025:** afirma, sem teste, que o agente *"does not appear to overtly make a difference"*.
2. **O que se fez com dados observacionais:**
   - **Palmiero 2026** [R]: sem superioridade consistente.
   - **Salem 2025** [R]: pareamento, sem diferença.
   - **Christie 2026** [R]: mais reevacuação com partículas, num cenário específico.
   - Conclusão: os achados são inconsistentes e sujeitos a confundimento por indicação.
3. **Por que nenhuma dessas análises responde à pergunta:** toda comparação entre agentes é entre ensaios.
   - Cochrane §10.11.6: *"Even if individuals are randomized to one group or other within a clinical trial, they are not randomized to go in one trial or another."*
   - Fisher 2017 classifica a interação estimada só entre ensaios como *"daft"*.
4. **Não há ECR direto partículas vs líquidos.** Busca no ClinicalTrials.gov em 30/11/2026. O único ECR registrado entre agentes, o RADIANT (NCT07541404), compara dois líquidos.
5. **A lacuna, em uma frase:** ninguém quantificou formalmente quanto a evidência atual informa sobre o agente, nem desenhou o ensaio que resolveria a questão.

**Referências:** bloco 3 (lacuna) e bloco 4 (Cochrane cap. 10, Fisher 2017).

**Armadilhas** (lições da checagem):

- Não dizer que Ku ou Musmar "favorecem Onyx". Não houve diferença significativa, e o Musmar tem *Expression of Concern*. Esses estudos foram retirados.
- Não citar ranqueamento (SUCRA, P-score, rank plot) como evidência.
- Não somar as meta-análises redundantes. Basta: "ao menos sete outras meta-análises de ECRs (2025–2026) não analisam o agente".

### 3.5 Objetivos (~½ página)

- **Geral:** determinar o que a evidência randomizada atual permite concluir sobre o efeito da EAMM e sobre o papel do agente embólico no HSDC, e desenhar o ensaio necessário para responder à questão do agente.
- **Específicos:** um por eixo, espelhando P1–P5 (seção 2).

### 3.6 Métodos (~4–5 páginas). Detalhado na seção 4 deste esqueleto

No projeto, cada eixo traz:

- o desenho;
- os dados;
- a análise principal;
- as análises de sensibilidade (só listadas);
- o produto.

Os detalhes técnicos (priors exatos, códigos) vão para o protocolo do PROSPERO depois da aprovação.

### 3.7 Viabilidade e riscos (~½ página)

Ver seção 6.

### 3.8 Aspectos éticos (~¼ página)

- As revisões sistemáticas com dados publicados dispensam aprovação em CEP.
- Pedido de dados por estrato ou de IPD aos investigadores: seguir os termos de cada ensaio. O MEMBRANE, por exemplo, só libera dados pelo YODA Project, com proposta aprovada e acordo de uso assinado.
- A coorte brasileira, se for adiante, exige CEP/CONEP.

### 3.9 Cronograma e produtos (~½ página)

Ver seção 7.

### 3.10 Referências

Cerca de 25 no projeto. A lista por bloco está na seção 9.

---

## 4. Metodologia recomendada, por eixo

### Eixo 1 — Revisão sistemática e meta-análise do efeito da EAMM por contexto (P1)

**Desenho**
- Revisão sistemática de ECRs, PRISMA 2020.
- Protocolo no PROSPERO e no OSF antes da extração de dados.

**PICOS**
- **P:** adultos com HSDC não agudo.
- **I:** EAMM, qualquer agente.
- **C:** tratamento padrão sem EAMM.
- **O:** desfechos abaixo.
- **S:** ECRs, incluindo preprint e resumo de congresso, sempre com análise de sensibilidade que os exclui.

**Contextos (definição operacional a fechar)**
- **Adjuvante:** EAMM associada a drenagem cirúrgica, antes ou depois dela.
- **Isolada:** EAMM sem drenagem.
- Ensaios mistos (STEM, MEMBRANE, MAGIC-MT) entram por estrato, quando houver dado estratificado. Sem esse dado, ficam numa categoria "mista".

**Desfechos**
- **Primário de eficácia: reoperação ou resgate cirúrgico ipsilateral.**
  - Atenção: entre os ensaios grandes, só o EMBOLISE tem a reoperação como desfecho primário. Nos demais, ela é extraída de secundários, de componentes do composto ou de suplementos (ver 5.2). O dado faltante é pedido aos investigadores.
- **Primário de segurança:** AVC ou morte.
  - Os prazos variam: o primário de segurança do STEM é em 30 dias. Harmonizar e declarar.
- **Secundários:** falha conforme definida pelo ensaio (só como sensibilidade), recorrência radiológica, desfecho funcional (mRS) e complicação do procedimento.

**Busca**
- **Bases:** MEDLINE, Embase, CENTRAL e LILACS.
- **Registros:** ClinicalTrials.gov, ICTRP e ChiCTR.
- **Anais:** ISC, SNIS e SVIN.
- **Citações:** busca para trás e para frente a partir de Wong 2026, Xi 2025, Mortezaei 2026 e Chen 2025.

**Seleção e extração**
- Feitas em dupla, de forma independente. É preciso um segundo revisor (ver seção 8).
- Extrair os denominadores sempre separados: randomizados, ITT, analisados e observados.

**Risco de viés: RoB 2 por desfecho**
- A reoperação é decisão do médico assistente em ensaios abertos. Pelo Handbook, desfechos assim são *"usually likely to be influenced"* pelo conhecimento do braço.

**Análise**
- Meta-análise bayesiana de efeitos aleatórios, binomial-logit, separada por contexto.
- Prior para a heterogeneidade: Turner 2015 (informativo), com sensibilidade para um prior fracamente informativo (Röver 2021).
- Sensibilidade frequentista com Hartung-Knapp.
- Atenção: com poucos estudos, o Hartung-Knapp gera intervalos muito largos (Friede 2017 descreve isso; a referência não está na pasta).

**Certeza:** GRADE, com imprecisão julgada em escala absoluta (Zeng 2022).

**Referências:** PRISMA 2020, RoB 2, Turner 2015, Röver 2021, Guyatt 2011, Zeng 2022, Cochrane cap. 10.

### Eixo 2 — Agente embólico como comparação observacional entre ensaios (P2, P3)

**Enquadramento**
- Declarar desde o início que a análise é observacional entre ensaios (Cochrane §10.11.2: *"Subgroup analyses are observational by nature"*).
- O efeito do agente se confunde com o ensaio. Cada classe tem 1 a 3 ensaios: partículas, praticamente só o EMPROTECT; n-BCA, só o MEMBRANE; Squid, só o STEM.

**Análise principal**
- Meta-regressão bayesiana com a classe do agente como covariável do ensaio. Equivale a uma rede em estrela com o controle como nó comum.
- O que se relata é a razão de OR (ROR) entre classes, com intervalo de credibilidade.

**Análise de sensibilidade**
- Modelo hierárquico de efeito de classe (multinma, `class_effects`), com a ressalva de Perren 2026: *"for classes with only 1 treatment, these [class SDs] cannot be estimated at all."*

**Prior como objeto de estudo (P3)**
- Relatar a ROR sob vários priors: vago, N(0; 0,35²) e N(0; 0,174²).
- Relatar quanto os dados moveram o prior (razão DP posterior / DP prior).
- Estimativa aproximada feita na checagem, a refazer com os dados finais: com prior de DP 0,174, os dados respondem por cerca de 6–11% da precisão posterior; com DP 0,35, por cerca de 20–33%.

**Credibilidade**
- Aplicar o ICEMAN (Schandelmaier 2020). Duas perguntas centrais:
  - a comparação é dentro ou entre ensaios? Aqui, entre;
  - o número de ensaios é grande? Aqui, não.
- Resultado esperado: credibilidade baixa. Relatar o checklist completo.

**Margem de diferença relevante (decisão pendente, seção 8)**
- Não existe MID publicada para reoperação no HSDC (busca na checagem).
- A convenção RR 0,75/1,25 é um *"rough guide"* do GRADE 2011 para imprecisão. Foi atualizada pelo GRADE 34 (Zeng 2022) para limiares em **escala absoluta**.
- Recomendação: definir a margem em pontos percentuais de reoperação, por julgamento clínico ou por elicitação de especialistas. A ROR entra só como tradução dessa margem.
  - Exemplo: com reoperação basal de 5%, ROR 1,25 corresponde a cerca de +1,2 ponto percentual.

**Certeza:** CINeMA ou GRADE para comparações indiretas. A certeza parte de baixa ou muito baixa, por intransitividade e imprecisão. Isso é uma previsão, a confirmar.

**Referências:** Cochrane cap. 10, Thompson & Higgins 2002, Fisher 2017, Dias 2013 (TSD3), Perren 2026, Röver 2021, ICEMAN 2020, CINeMA 2020.

**Armadilhas**
- Não apresentar a probabilidade posterior de "diferença importante" como achado se ela vier do prior.
- Não usar ranqueamento.
- Não misturar, no MEMBRANE, o OR imputado (0,53) com as contagens observadas (17/146 vs 29/131): são análises diferentes.

### Eixo 3 — Desenho do primeiro ECR direto partículas vs líquidos (P4)

**Método:** planejamento de um novo ensaio condicional à rede existente (Salanti 2018). O tamanho amostral é calculado para que o novo ensaio, somado à evidência atual, atinja a precisão desejada sobre a diferença entre agentes.

**Entradas**
- A estimativa e a incerteza do eixo 2.
- A margem absoluta (eixo 2).
- A heterogeneidade do eixo 1.
- Um cenário clínico: contexto adjuvante, que tem mais dados.

**Produtos**
- Tamanho amostral sob cenários.
- Esboço do protocolo: população, randomização partículas vs líquido, desfecho primário reoperação em 90 dias, avaliação cega, análise de não inferioridade ou de superioridade.

**Opcional (eixo 5):** valor esperado da informação amostral (EVSI; Ades 2004), se houver dados de custo. Os limiares de custo da EAMM adjuvante estão em Findlay 2025, que não compara agentes.

**Referências:** Salanti 2018; opcionalmente Ades 2004 e Findlay 2025.

**Por que este eixo é central:** transforma a limitação (a falta de dados diretos) em contribuição. É o produto com maior utilidade prática e o que dá continuidade natural ao pós-doutorado.

### Eixo 4 — Triangulação (P5)

**Dentro do ensaio**
- G-MEMBRANE: 26 embolizados, 10 com PVA e 16 com EVOH.
- Lam: 16 embolizados (Squid 5, Onyx 1, PHIL 3, n-BCA 7).
- O agente **não** foi randomizado nesses ensaios. A comparação elimina a confusão pelo desenho do ensaio, mas não a confusão por indicação. É só ilustrativa.
- Exige dados por agente, a pedir aos autores.

**Coortes comparativas:** Salem 2025 [R] e Christie 2026 [R], avaliadas com ROBINS-I e analisadas separadamente dos ECRs.

**Coorte brasileira (opcional, só se houver parceria e CEP)**
- Analisada como emulação de ensaio-alvo.
- A referência metodológica ainda **não está definida** (ver seção 8).

**Referências:** ROBINS-I e Fisher 2017 (lógica "deft", dentro do ensaio).

### Eixo 5 (opcional) — Custo

Impacto orçamentário ou custo-efetividade por classe de agente no SUS e na saúde suplementar.

- **Só vale se** o eixo 2 indicar que a diferença de efeito é pequena ou incerta.
- **Fonte de custo brasileira:** ainda não identificada (ver seção 8).
- **Referências:** Findlay 2025 e Ades 2004.

---

## 5. Dados já verificados (para não refazer a checagem)

Fontes conferidas em 30/11/2026. Os itens [R] precisam ser relidos no PDF antes de entrar no projeto.

### 5.1 Ensaios randomizados

| Ensaio | Agente | Contexto | n | Primário do ensaio |
| --- | --- | --- | --- | --- |
| EMPROTECT (JAMA 2025) | Embosphere 300–500 µm | Pós-drenagem ≤7 d; recidiva ou fator de risco | 342 rand. | Composto 6 m: 24/162 (14,8%) vs 33/157 (21,0%); OR imputado 0,64 (0,36–1,14), P = 0,13 |
| EMBOLISE (NEJM 2024) [R] | Onyx | Indicação de cirurgia; 34% operados antes da randomização | 400 rand. | Reoperação em 90 d: 4,1% vs 11,3%; RR 0,36 (0,11–0,80), P = 0,008 |
| EMBOLISE 2 (ISC 2026) † | Onyx | Isolada vs observação | 200 | Composto 90 d: 11,9% vs 23,2%; AVC 5,9% vs 0% |
| MAGIC-MT (NEJM 2024) | Onyx | 565/722 drenados; 273/274 drenados após a EAMM; 79/360 do braço EAMM sem drenagem | 727 rand.; 722 ITT | Composto sintomático 90 d: 24/360 (6,7%) vs 36/362 (9,9%), P = 0,10 |
| EMMA-Can (JAMA 2026) | Onyx-18 | Pós-drenagem ≤72 h | 192 rand.; 186 analisados | Recorrência sintomática em TC, 90 d: 4/93 (4,3%) vs 26/93 (28%) |
| STEM (NEJM 2025) [R] | Squid | Estratos cirúrgico (189) e não cirúrgico (121) | 310 rand. | Composto 180 d: 19/120 (16%) vs 47/129 (36%); OR 0,36 (0,20–0,66) |
| MEMBRANE (JAMA Neurol 2026) | n-BCA (Trufill) | Coortes cirúrgica (265) e não cirúrgica (111) | 376 rand. | Composto 6 m, observados: 17/146 vs 29/131. Análise primária (Cochran-Mantel-Haenszel com imputação): OR 0,53 (IC 90% 0,31–0,91) |
| G-MEMBRANE (Sci Rep 2026) | PVA 10/26, EVOH 16/26 | Adjuvante | 93 rand.; mITT 64 | 5/26 vs 9/38, p = 0,672; interrompido |
| Lam (SNI 2023) | Misto (16 embolizados) | Adjuvante | 36 | Resultados interinos |
| Ng (JNIS 2020) † | PVA 150–250 µm | Adjuvante | 46 | Piloto, reabsorção |
| Tavakkoli (medRxiv 2025) † | Embosphere | Cirurgia ou observação | 46 rand.; 40 analisados | 15/20 vs 14/20 |
| Debs (JCN 2024) † | Onyx | Adjuvante | 35 | Interina |
| Manzato (Neuroradiology 2025) [R] | n-BCA (Histoacryl) | Adjuvante | 76 hematomas | Unidade = hematoma |

### 5.2 Reoperação disponível por ensaio grande

| Ensaio | Reoperação |
| --- | --- |
| EMBOLISE | 4,1% vs 11,3% (primário, 90 d) |
| EMPROTECT | 7/162 vs 13/157, P = 0,14 (secundário) |
| MAGIC-MT | 11 (3,1%) vs 23 (6,4%), 90 d |
| MEMBRANE | 3,8% vs 10,0% (incidência cumulativa); contagens nos suplementos, já na pasta |
| STEM | Não verificado; está no suplemento do NEJM |
| EMMA-Can | Não verificado; está na eTable 10 |

### 5.3 Mortalidade (sinais nos dois sentidos)

| Ensaio | Mortes | Prazo | Observação |
| --- | --- | --- | --- |
| EMBOLISE | 5,1% vs 3,0% | 90 d | — |
| STEM | 12 vs 9 | 180 d | Morte neurológica: 1 vs 3 |
| EMMA-Can | 4 vs 1 | 90 d | — |
| MAGIC-MT | 2 vs 8 | 90 d | — |
| MEMBRANE | 6 vs 16 | — | — |

### 5.4 Financiamento e papel do patrocinador

| Ensaio | Financiamento | Papel do patrocinador |
| --- | --- | --- |
| EMBOLISE | Medtronic | — |
| STEM | Balt USA | — |
| MEMBRANE | J&J MedTech | Participou do desenho e analisou os dados |
| MAGIC-MT | Quatro fontes, incluindo a Medtronic | Sem papel no desenho ou na análise |
| EMMA-Can | Bolsa da Medtronic (estudo iniciado pelo investigador) | Sem papel no desenho ou na análise |
| EMPROTECT | Acadêmico (PHRC) | — |

### 5.5 Ensaios em andamento relevantes

- **RADIANT** (NCT07541404): NeoCast vs Onyx LES, recrutando.
- **OTEMACS** (NCT04742920): interrompido por superioridade na análise interina, sem resultados publicados.
- **ELIMINATE** (NCT04511572): PVA; status "unknown".
- **LEADH** (NCT05374681): cianoacrilato.
- **COMPLEMENT** (NCT06772740).
- **SWEMMA** (NCT05267184): EAMM vs cirurgia.
- **NCT07757113:** partículas vs líquidos vs coils, não randomizado.

---

## 6. Viabilidade e riscos

| Risco | Probabilidade | Mitigação |
| --- | --- | --- |
| Reoperação indisponível por estrato em STEM, MEMBRANE e EMMA-Can | Alta | Suplementos (parte já na pasta) e pedido formal aos investigadores no mês 2 |
| Investigadores não responderem ao pedido de dados | Média | Os eixos 1 a 3 funcionam com dados publicados; o pedido só melhora a precisão |
| Outro grupo publicar análise semelhante | Média | O diferencial é o enquadramento (credibilidade e desenho do ensaio), não só a meta-análise. Registrar o protocolo cedo |
| Novos ECRs durante o doutorado (OTEMACS, RADIANT, ELIMINATE) | Alta | Atualização semestral da busca (revisão viva) |
| Eixo 3 depender de uma margem sem consenso | Média | Apresentar vários cenários de margem e, se possível, elicitação formal |
| Falta de dados de custo brasileiros | Média | O eixo 5 é opcional |

---

## 7. Cronograma e produtos (supondo 48 meses; ajustar ao programa)

| Período | Atividade | Produto |
| --- | --- | --- |
| Meses 1–2 | Protocolo (PROSPERO e OSF), busca, pedido de dados | Protocolo registrado |
| Meses 2–8 | Seleção, extração, RoB 2, eixo 1 | **Artigo 1:** meta-análise por contexto |
| Meses 6–14 | Eixo 2 (meta-regressão, priors, ICEMAN) | **Artigo 2:** credibilidade da comparação entre agentes (pode sair junto com o artigo 1) |
| Meses 12–24 | Eixo 3 (desenho do ECR), eventualmente o eixo 5 | **Artigo 3:** desenho do ensaio partículas vs líquidos, com o protocolo |
| Meses 18–36 | Eixo 4 e atualizações da revisão viva | Artigo de triangulação ou atualização |
| Meses 36–48 | Integração e redação da tese | Tese |

---

## 8. O que ainda falta (checklist antes de escrever o projeto)

**Decisões que são suas (ou do orientador)**
- [ ] Orientador e linha de pesquisa do programa.
- [ ] Modelo, extensão e seções exigidas pelo programa para o projeto.
- [ ] Margem de diferença relevante, em pontos percentuais de reoperação. Por julgamento clínico ou por elicitação de especialistas.
- [ ] Definição operacional de "adjuvante" vs "isolada", e o que fazer com ensaios mistos sem dado estratificado.
- [ ] Incluir ou não dados só de congresso (EMBOLISE 2) na análise principal.
- [ ] Manter ou não os eixos opcionais (5: custo; coorte brasileira).

**Pessoas**
- [ ] Segundo revisor, para seleção e extração em dupla.
- [ ] Apoio estatístico para os modelos bayesianos e o eixo 3, se o programa permitir coorientação.

**Referências que faltam no esqueleto (a buscar e verificar)**
- [ ] Fonte para a taxa de recidiva do HSDC após a drenagem (introdução).
- [ ] Fonte para a fisiopatologia e a racionalidade da EAMM (introdução). Uma revisão de referência basta.
- [ ] Referência de emulação de ensaio-alvo, só se a coorte brasileira for adiante.
- [ ] Fonte brasileira de custo dos agentes (SUS e saúde suplementar), só se o eixo 5 for mantido.
- [ ] Friede 2017, sobre o Hartung-Knapp com poucos estudos: opcional, porque o Röver 2021 já cobre.

**Tarefas**
- [ ] Baixar os PDFs de `referencias_faltantes.txt`, sobretudo os de prioridade A.
- [ ] Reler os itens [R] e † no PDF.
- [ ] Busca manual no PROSPERO, no OSF, no ICTRP e no ChiCTR por protocolos sobrepostos.
- [ ] Refazer a conta do peso do prior (eixo 2) com os dados extraídos.

---

## 9. Mapa de referências por bloco

Legenda: ✅ na pasta · ⬜ faltante (ver `referencias_faltantes.txt`)

**Bloco 1 — Problema e ECRs principais** (`Referências/1_Problema-ECRs-principais/`)
- ✅ Liu 2024 (MAGIC-MT)
- ✅ Shotar 2025 (EMPROTECT)
- ✅ Wong 2026 (meta-análise de 12 ECRs)
- ⬜ Davies 2024 (EMBOLISE)
- ⬜ Fiorella 2025 (STEM)
- ⬜ Shankar 2026 (EMMA-Can)
- ⬜ Kellner 2026 (MEMBRANE)
- ⬜ EMBOLISE 2 (resumo do ISC)
- Suplementos (material de extração): ✅ MEMBRANE 1, 2 e 4 · ⬜ EMBOLISE · ⬜ STEM · ⬜ EMMA-Can

**Bloco 2 — ECRs menores e mistos** (`Referências/2_ECRs-menores-e-mistos/`)
- ✅ Lam 2023
- ✅ Goelz 2026 (G-MEMBRANE)
- ⬜ Ng 2020
- ⬜ Tavakkoli 2025
- ⬜ Manzato 2025
- ⬜ Debs 2024

**Bloco 3 — Lacuna** (`Referências/3_Lacuna/`)
- ⬜ Xi 2025 (prioridade máxima)
- ⬜ Mortezaei 2026
- ⬜ Chen 2025
- ⬜ Mortezaei 2025
- ⬜ Palmiero 2026
- ⬜ Salem 2025
- ⬜ Christie 2026

**Bloco 4 — Núcleo do método** (`Referências/4_Metodo-nucleo/`)
- ✅ Dias 2013 (TSD3)
- ✅ Perren 2026 (efeito de classe)
- ✅ Salanti 2018 (planejar um ECR a partir da rede)
- ⬜ Cochrane Handbook cap. 10
- ⬜ Thompson & Higgins 2002
- ⬜ Fisher 2017
- ⬜ Schandelmaier 2020 (ICEMAN)
- ⬜ Röver 2021

**Bloco 5 — Apoio ao método** (`Referências/5_Metodo-apoio/`)
- ✅ Turner 2015
- ✅ Nikolakopoulou 2020 (CINeMA)
- ⬜ PRISMA 2020
- ⬜ RoB 2
- ⬜ ROBINS-I
- ⬜ Guyatt 2011
- ⬜ Zeng 2022

**Bloco 6 — Custo e valor da informação, opcional** (`Referências/6_Custo-e-valor-da-informacao/`)
- ⬜ Findlay 2025
- ⬜ Ades 2004

**Total do projeto:** cerca de 25 referências no texto. Os suplementos não contam.

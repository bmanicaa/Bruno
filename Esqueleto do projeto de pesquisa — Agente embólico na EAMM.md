# Esqueleto do projeto de pesquisa — Agente embólico na EAMM para HSDC

01/12/2026 · @Bruno Manica

> **O que é este documento.** É o embasamento e a metodologia de uma tese ainda não iniciada. Ele serve para decidir, com o orientador, se a tese merece ser feita e como seria feita. Não é o projeto escrito.
>
> **Status das afirmações.**
> - **Conferido (01/12/2026):** lido no PDF da pasta nesta data, com o trecho transcrito.
> - **A confirmar:** vem de checagem anterior não documentada, de fonte secundária ou da memória. Não pode ser usado até ser lido na fonte.
> - **Inferência nossa:** raciocínio próprio, sem fonte, marcado como tal.

---

## 1. A tese

### 1.1 Em uma frase

> A EAMM reduz a reoperação no HSDC. Mas a evidência randomizada atual não permite dizer se o agente embólico modifica esse efeito, porque cada classe de agente foi testada em ensaios diferentes, com populações e contextos diferentes. A pergunta que importa na prática é se o agente mais barato é não inferior. A tese mostra o que a evidência atual permite concluir sobre isso, define a margem clínica que falta e calcula o que seria necessário para responder.

### 1.2 O que a tese afirma

1. Toda comparação entre agentes feita com os ensaios atuais é **observacional entre ensaios**. A credibilidade da afirmação "o agente modifica o efeito" é baixa por construção, independentemente da qualidade de quem faz a análise. O que a tese avalia é a credibilidade da **afirmação**, e não a qualidade de outros estudos.
2. A ausência de diferença entre agentes, nessas análises, é ausência de evidência, e não evidência de equivalência. Ler uma coisa como a outra é um erro de inferência, que precisa ser demonstrado na literatura (ver 2.3).
3. Responder à pergunta exige uma **margem clínica** de não inferioridade, que hoje não existe (ver 2.7), e um **ensaio direto**, cujo tamanho e viabilidade a tese calcula.

### 1.3 O que a tese NÃO afirma

- Que um agente é superior a outro.
- Que "não há diferença" entre agentes.
- Que algum modelo estatístico (bayesiano, de classe ou em rede) ou o acesso a dados individuais (IPD) resolve a confusão entre agente e ensaio. O agente não foi randomizado dentro de nenhum ensaio grande.

### 1.4 Por que pode merecer estudo, e o que ainda falta demonstrar

**A favor (a confirmar):**
- A escolha do agente hoje não tem base randomizada (ver 2.5).
- Os agentes teriam custos diferentes (ver 2.8). No SUS, a pergunta "o mais barato basta?" tem consequência direta.

**Contra, ou ainda não demonstrado:**
- **A relevância clínica não está provada.** Se todas as classes reduzem a reoperação em magnitude parecida, a diferença absoluta entre agentes pode ser pequena. *Inferência nossa, sem fonte.*
- **O ensaio direto pode ser grande demais** para ser feito em escala convencional (ver 2.6). Isso não invalida a tese, mas muda o produto final de "desenhar o ensaio" para "mostrar o que seria preciso e se é viável".
- A seção 3 lista o que, se confirmado, torna a tese desnecessária.

---

## 2. Embasamento, passo a passo

### 2.1 A EAMM reduz a reoperação

**Conferido (01/12/2026)** — Wong 2026, meta-análise de ECRs:

- Escopo, na Discussão: *"This SRMA of 12 RCTs (primary analysis n = 2,429)"*.
- Reoperação, em Resultados: *"Ten RCTs contributed comparable binary data on reoperation or surgical rescue (n = 2,112; 1,036 MMAE and 1,076 control). Events occurred in 46/1,036 (4.4%) in the MMAE group and 125/1,076 (11.6%) in the control group. MMAE significantly reduced the risk of reoperation/surgical rescue compared with standard management (RR 0.40, 95% CI 0.31–0.52)"*.
- Certeza: *"Certainty was moderate for study-defined treatment failure and reoperation/surgical rescue"*.
- O próprio Wong deixa a técnica embólica em aberto, em Discussão: *"uncertainty remains regarding the optimal patient population, treatment pathways, timing, and embolic techniques"*.

**Consequência:** o efeito global da EAMM não é pergunta desta tese. Ele já está estimado.

### 2.2 O agente se confunde com o ensaio e com o contexto

**Conferido (01/12/2026) em fonte secundária** — Wong 2026, Tabela 1. Os dados precisam ser confirmados nos artigos primários.

| Ensaio | Agente (Wong, Tabela 1) | Estratégia de EAMM (Wong, Tabela 1) | Randomizados |
| --- | --- | --- | --- |
| EMPROTECT | Embosphere/TAGM 300–500 μm (partículas) | Cirurgia + EAMM pós-operatória: 171 | 342 |
| EMBOLISE | Onyx | Cirurgia + EAMM adjuvante: 197 | 400 |
| MAGIC-MT | Onyx | Trepanação + EAMM: 281; não cirúrgico + EAMM: 79 | 727 |
| EMMA-Can | Onyx-18 | Cirurgia + EAMM pós-operatória: 98 | 192 |
| STEM | Squid | EAMM + cirurgia: 91; EAMM + tratamento não cirúrgico: 58 | 310 |
| MEMBRANE | TRUFILL n-BCA | Cirurgia + EAMM: 133; não cirúrgico + EAMM: 55 | 376 |

**O que a tabela mostra:**
- Entre os seis ensaios multicêntricos grandes, só o EMPROTECT usou partículas.
- O n-BCA aparece só no MEMBRANE, e o Squid só no STEM.
- Partículas aparecem só no contexto pós-operatório. Os ensaios com componente não cirúrgico usaram líquidos.
- Os ensaios com partículas na tabela do Wong fora do EMPROTECT são pequenos: Ng (PVA), Tavakkoli (Embosphere, preprint) e G-MEMBRANE (PVA, Onyx ou Squid no mesmo braço).

**Inferência nossa:** agente, contexto e ensaio estão aliasados. Com cerca de 6 ensaios grandes, não há graus de liberdade para ajustar o agente pelo contexto. Toda diferença entre "partículas" e "líquidos" é, na prática, a diferença entre o EMPROTECT e os outros cinco ensaios.

**Atenção às fontes secundárias:** o Wong registra o financiamento do EMPROTECT como *"No funding declared"*. O artigo primário diz outra coisa (conferido em 01/12/2026, Funding/Support): *"The study was funded by an academic grant from Programme Hospitalier de Recherche Clinique (PHRC; IR AOR18104). Industrial support came in the form of donation several devices."* Por isso, os dados de cada ensaio precisam ser confirmados no artigo primário.

**Conferido (01/12/2026) nos primários da pasta:**
- EMPROTECT, Métodos: *"free-flow injection of 300- to 500-μm Embosphere"*. Na Tabela de desfechos, *"Rate of repeat surgery for homolateral CSDH recurrence 7/162 (4.3) 13/157 (8.3) −4.0 (−9.4 to 1.4) .14"*.
- MAGIC-MT: *"embolic material of the Onyx liquid embolic"*.

### 2.3 O que já foi feito sobre o agente (a lacuna)

Tudo **a confirmar**. São os únicos trabalhos que precisam ser lidos para delimitar a lacuna. Para cada um, o que verificar:

| Fonte | Tipo | O que confirmar |
| --- | --- | --- |
| Xi 2025 | Meta-análise de 4 ECRs | Se fez subgrupo por material, se houve teste de interação e se o grupo de partículas é um único ensaio |
| Mortezaei 2025 | Meta-análise, só líquidos | Se comparou Onyx, Squid e n-BCA entre ensaios e como interpretou a ausência de diferença |
| Mortezaei 2026 | Meta-análise de ECRs | Se comparou Onyx vs não Onyx só para mortalidade e se os autores dizem não ter dados para mais |
| Chen 2025 | Meta-análise de ECRs | O trecho que diria que o agente *"does not appear to overtly make a difference"*, e se houve algum teste |
| Palmiero 2026 | Revisão com análise agrupada por agente | O resultado por agente e o dado de custo (ver 2.8) |
| Salem 2025 | Coorte multicêntrica pareada | Se o pareamento comparou agentes e qual foi o resultado |
| Christie 2026 | Coorte pareada | Se houve mais reevacuação com partículas e em qual cenário |

**O argumento que estas fontes precisam sustentar:** as meta-análises ou não analisam o agente, ou o comparam entre ensaios e leem o resultado nulo como ausência de diferença. As coortes estão sujeitas a confusão por indicação e, se Salem e Christie divergirem, são inconsistentes entre si.

Outras meta-análises que não analisam o agente entram numa frase, sem citação.

### 2.4 Por que nenhuma análise atual responde à pergunta

Tudo **a confirmar**. Os trechos vêm de checagem anterior e precisam ser lidos no texto:

- **Cochrane Handbook, cap. 10, §10.11:** análises de subgrupo são observacionais (*"Subgroup analyses are observational by nature"*), porque *"Even if individuals are randomized to one group or other within a clinical trial, they are not randomized to go in one trial or another."*
- **Fisher 2017:** classifica a interação estimada só entre ensaios como abordagem *"daft"* e a comparação dentro do ensaio como *"deft"*.
- **Schandelmaier 2020 (ICEMAN):** instrumento de credibilidade de modificação de efeito. Entre os critérios estariam se a comparação é dentro ou entre ensaios e o número de ensaios. A lista exata está a confirmar.

### 2.5 Não há ECR direto partículas vs líquidos

**A confirmar**, refazendo e documentando a busca, com data e termos, no ClinicalTrials.gov, no ICTRP e no ChiCTR.

- Segundo a checagem anterior, o único ECR entre agentes registrado é o **RADIANT** (NCT07541404), que compara dois líquidos (NeoCast vs Onyx).
- O **NCT07757113** compararia partículas, líquidos e coils, **sem randomização**.
- Em 01/12/2026, o ClinicalTrials.gov estava bloqueado na rede desta sessão, e nenhum dos dois registros foi aberto.

**Por que o ECR direto não existe (inferência nossa, sem fonte):** os ensaios grandes com líquidos foram financiados pelos fabricantes. Segundo a Tabela 1 do Wong, o EMBOLISE pela Medtronic, o STEM pela Balt USA e o MEMBRANE pela Johnson & Johnson MedTech; isso falta confirmar nos primários. Nenhum fabricante teria incentivo para se comparar com partículas. Além disso, o tamanho necessário seria grande (ver 2.6).

### 2.6 O ensaio direto pode ser grande demais

**Inferência nossa, cenário ilustrativo.** A taxa basal vem de fonte conferida: reoperação de 46/1.036 (4,4%) no braço EAMM agrupado do Wong 2026 (ver 2.1).

Não inferioridade, partículas vs líquido, com reoperação igual nos dois braços (4,4%), α unilateral 0,025 e poder de 80%:

> n por braço = (1,960 + 0,842)² × 2 × 0,044 × 0,956 / margem²
>
> | Margem absoluta | n por braço | n total |
> | --- | --- | --- |
> | 1 ponto percentual | ~6.660 | ~13.300 |
> | 2 pontos percentuais | ~1.670 | ~3.330 |
> | 3 pontos percentuais | ~740 | ~1.480 |

O maior ECR de EAMM até agora, o MAGIC-MT, randomizou 727 pacientes (Wong, Tabela 1, conferido).

**Consequência:** a viabilidade do ensaio depende inteiramente da margem. Por isso a margem é uma pergunta da tese (2.7), e não um detalhe técnico.

### 2.7 Não existe margem clínica definida

**A confirmar:**
- A checagem anterior não encontrou diferença mínima importante (MID) publicada para reoperação no HSDC. A busca precisa ser refeita e documentada.
- O limiar de RR 0,75/1,25 seria um *"rough guide"* do GRADE para imprecisão, depois atualizado para limiares em escala absoluta pelo **GRADE 34 (Zeng 2022)**. Isso mostra que uma margem genérica não serve e que a margem precisa ser definida em pontos percentuais para este problema.

### 2.8 A relevância depende do custo

**A confirmar:**
- O Palmiero 2026 traria diferença de custo entre agentes. Confirmar o dado e o contexto, já que o custo é de outro sistema de saúde.
- **Fonte de custo brasileira** dos agentes (SUS e saúde suplementar): **não identificada; buscar.** Sem ela, a justificativa econômica fica sem base local.

### 2.9 A lacuna, em uma frase

> Ninguém mediu formalmente a credibilidade da comparação entre agentes de EAMM, nem definiu a margem clínica que tornaria um agente mais barato aceitável, nem calculou o que seria necessário para responder à pergunta com um ensaio direto.

Essa frase só vale depois de lidas as fontes de 2.3 e de feita a busca de 3.1.

---

## 3. O que decide se a tese vale a pena

### 3.1 Condições que tornariam a tese desnecessária ou exigiriam mudar o foco

1. **Existe um ECR partículas vs líquidos registrado ou em andamento.** Verificar no ClinicalTrials.gov, no ICTRP e no ChiCTR.
2. **Existe revisão publicada ou registrada com a mesma análise**, isto é, credibilidade da comparação entre agentes e margem para não inferioridade. Verificar no PROSPERO, no OSF e no PubMed. O Xi 2025 é o candidato mais próximo (2.3).
3. **Não há diferença de custo relevante** entre partículas e líquidos, sobretudo no Brasil (2.8). Nesse caso, a pergunta perde a razão prática.

### 3.2 O que não invalida a tese

- O NCT07757113, se for de fato não randomizado. Ele seria mais uma fonte observacional, sujeita a confusão por indicação.
- O ensaio direto se mostrar inviável (2.6). Esse resultado é, em si, um produto da tese.

---

## 4. Perguntas e hipótese

| # | Pergunta | Resposta esperada | Estudo |
| --- | --- | --- | --- |
| P1 | O que a evidência randomizada atual permite concluir sobre a diferença de efeito entre partículas e líquidos, e com que credibilidade? | Razão de OR (ROR) com intervalo, sensibilidade ao prior e julgamento ICEMAN | 1 |
| P2 | Qual aumento absoluto de reoperação os especialistas aceitariam em troca de um agente mais barato? | Margem de não inferioridade em pontos percentuais, com distribuição entre os especialistas | 2 |
| P3 | Que ensaio direto seria necessário para responder, e ele é viável? | Tamanho amostral sob cenários de margem e taxa basal, comparação com os ensaios existentes e esboço de protocolo | 3 |

**Hipótese,** formulada como estimação, só se o programa exigir uma:

- **H1:** o intervalo da ROR entre partículas e líquidos inclui tanto a ausência de diferença quanto diferenças clinicamente relevantes, definidas pela margem de P2. Ou seja, a evidência atual é inconclusiva sobre o agente.

A dependência do prior não é uma pergunta própria. Ela é uma análise de sensibilidade dentro de P1.

---

## 5. Metodologia

### Estudo 1 — Revisão sistemática e credibilidade da comparação entre agentes (P1)

**Desenho**
- Revisão sistemática de ECRs, relatada segundo o PRISMA 2020.
- Protocolo registrado no PROSPERO antes da extração.

**PICOS**
- **P:** adultos com HSDC não agudo.
- **I:** EAMM, com o agente classificado em partículas, EVOH (Onyx, Squid etc.) ou n-BCA. O contraste principal é partículas vs líquidos.
- **C:** tratamento padrão sem EAMM.
- **S:** ECRs. Preprints e resumos de congresso entram sinalizados, com análise de sensibilidade que os exclui.

**Desfechos**
- **Primário:** reoperação ou resgate cirúrgico ipsilateral. Na maioria dos ensaios, é desfecho secundário ou componente de composto. Extrair de secundários e suplementos e pedir o dado faltante aos investigadores.
- **Segurança:** AVC ou morte, com os prazos harmonizados e declarados.

**Busca, seleção e risco de viés**
- Bases: MEDLINE, Embase, CENTRAL e LILACS. Registros: ClinicalTrials.gov, ICTRP e ChiCTR.
- Seleção e extração em dupla, de forma independente.
- Denominadores sempre separados: randomizados, ITT, analisados e observados.
- RoB 2 por desfecho. A reoperação é decisão do médico em ensaios abertos, o que pesa no domínio de mensuração.

**Análise**
- Meta-regressão bayesiana de efeitos aleatórios, com a classe do agente como covariável do ensaio. O que se relata é a ROR com intervalo de credibilidade.
- **Sensibilidade ao prior:** do vago ao informativo, com valores definidos no protocolo. Relatar quanto os dados moveram o prior (razão DP posterior / DP prior).
- Sensibilidade frequentista.
- **Limitação declarada desde o início:** agente, contexto e ensaio estão aliasados (2.2). O contexto não é ajustável, e a análise descreve essa limitação em vez de tentar corrigi-la.
- **Não se faz:** ranqueamento (SUCRA, P-score), meta-análise em rede ou modelo de efeito de classe. Com um ensaio por classe, esses métodos não acrescentam informação.

**Credibilidade:** ICEMAN, com o checklist completo relatado.

**Subproduto:** o efeito global da EAMM é relatado só como insumo, porque já foi estimado (2.1).

**Produto:** artigo 1.

### Estudo 2 — Elicitação da margem clínica (P2)

**Desenho:** elicitação estruturada ou Delphi com neurointervencionistas e neurocirurgiões que tratam HSDC. A referência metodológica está **a definir** (buscar).

**Quantidade elicitada:** o maior aumento absoluto de reoperação, em pontos percentuais, que o especialista aceitaria em troca de um agente mais barato, com a taxa basal informada (2.1).

**Análise:** distribuição das margens individuais e margem de consenso, se houver.

**Ética:** confirmar com o CEP se a pesquisa com profissionais exige aprovação.

**Produto:** artigo 2. É também o insumo obrigatório do estudo 3.

### Estudo 3 — O que seria preciso para responder: tamanho e viabilidade do ensaio direto (P3)

**Desenho**
- Ensaio de não inferioridade, partículas vs líquido.
- Desfecho primário: reoperação.
- Avaliação cega do desfecho onde possível.

**Tamanho amostral**
- Calculado de forma **autônoma**, sob cenários de taxa basal (do estudo 1) e de margem (do estudo 2), como em 2.6.
- O planejamento condicionado à evidência existente entra só como cenário secundário. *Inferência nossa:* se o estudo 1 conclui que a comparação entre ensaios está confundida, usá-la para dimensionar o ensaio importaria esse viés.

**Viabilidade**
- Comparar o tamanho necessário com o dos ensaios existentes (o maior tem 727 randomizados).
- Se for inviável, avaliar desenhos alternativos: pragmático baseado em registro, randomização por cluster ou desfecho composto. As referências ainda serão buscadas.

**Produto:** artigo 3, com o esboço de protocolo.

### Estudo 4 (opcional, decisão do orientador) — Piloto de viabilidade no Brasil

ECR piloto partículas vs líquido, só se houver centros, financiamento e aprovação no CEP/CONEP. Seria a primeira randomização entre classes. É a opção mais forte e a de maior risco.

---

## 6. PDFs necessários para este embasamento

Legenda: ✅ na pasta · ⬜ falta obter. Detalhes de DOI, PMID e acesso estão em `referencias_faltantes.txt`.

**Bloco 1 — Problema e ECRs principais** (`Referências/1_Problema-ECRs-principais/`)

| PDF | O que sustenta | Status |
| --- | --- | --- |
| Wong 2026 (meta-análise de 12 ECRs) | 2.1, 2.2, 2.6 | ✅ conferido nos trechos citados |
| Shotar 2025 (EMPROTECT) | 2.2: único ensaio grande com partículas | ✅ conferido nos trechos citados |
| Liu 2024 (MAGIC-MT) | 2.2: agente e contexto | ✅ conferido só o agente |
| Davies 2024 (EMBOLISE) | 2.2: agente, contexto e financiamento | ⬜ pago (NEJM) |
| Fiorella 2025 (STEM) | 2.2: agente, contexto e financiamento | ⬜ pago (NEJM) |
| Shankar 2026 (EMMA-Can) | 2.2: agente e contexto | ⬜ gratuito (PMC) |
| Kellner 2026 (MEMBRANE) | 2.2: único ensaio grande com n-BCA, financiamento | ⬜ gratuito (PMC) |

**Bloco 2 — Lacuna** (`Referências/2_Lacuna/`)

| PDF | O que sustenta | Status |
| --- | --- | --- |
| Xi 2025 | 2.3 e 3.1 (o candidato mais próximo a esta análise) | ⬜ pago |
| Mortezaei 2025 | 2.3 | ⬜ pago |
| Mortezaei 2026 | 2.3 | ⬜ gratuito (PMC) |
| Chen 2025 | 2.3 | ⬜ gratuito (PMC) |
| Palmiero 2026 | 2.3 e 2.8 (custo) | ⬜ pago |
| Salem 2025 | 2.3 | ⬜ pago |
| Christie 2026 | 2.3 | ⬜ pago |

**Bloco 3 — Por que a comparação atual não responde e a margem** (`Referências/3_Metodo/`)

| PDF | O que sustenta | Status |
| --- | --- | --- |
| Cochrane Handbook, cap. 10 | 2.4 | ⬜ gratuito (página web; salvar como PDF) |
| Fisher 2017 | 2.4 | ⬜ gratuito (PMC) |
| Schandelmaier 2020 (ICEMAN) | 2.4 e o método do estudo 1 | ⬜ gratuito (PMC) |
| Zeng 2022 (GRADE 34) | 2.7 | ⬜ pago |

**Não são PDFs, mas precisam ser consultados**
- Registros RADIANT (NCT07541404) e NCT07757113, mais uma busca documentada no ClinicalTrials.gov, no ICTRP e no ChiCTR (2.5 e 3.1).
- Busca no PROSPERO e no OSF por revisões sobrepostas (3.1).

**Sem referência identificada (buscar)**
- Custo brasileiro dos agentes (2.8).
- MID para reoperação no HSDC: refazer a busca (2.7).
- Método de elicitação ou Delphi (estudo 2).

**Total:** 18 PDFs, dos quais 3 estão na pasta e 15 faltam (7 gratuitos e 8 pagos). As ferramentas padrão (PRISMA 2020, RoB 2) são citadas no projeto final, mas não precisam ser lidas para este embasamento.

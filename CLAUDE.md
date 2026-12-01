# CLAUDE.md — Projeto de doutorado: agente embólico na EAMM para HSDC

## Do que se trata

Este repositório é a construção, do zero, de um **projeto de pesquisa de doutorado** sobre a embolização da artéria meníngea média (EAMM) no hematoma subdural crônico (HSDC). A pergunta é se o agente embólico (partículas, EVOH ou n-BCA) modifica o efeito da EAMM.

**A tese:** a evidência randomizada atual não permite responder se o agente importa, porque toda comparação entre agentes é entre ensaios. A tese quantifica o que se pode e o que não se pode concluir, e desenha o ensaio direto que responderia à pergunta.

O usuário é médico e pesquisador iniciante no tema. Ele quer certeza, não aproximação.

## Arquivos

| Caminho | O que é |
| --- | --- |
| `Esqueleto do projeto de pesquisa — Agente embólico na EAMM.md` | **Documento-base.** Tese, perguntas, roteiro de cada seção, metodologia por eixo, dados já verificados, checklist e mapa de referências. Leia antes de qualquer tarefa |
| `Referências/` | PDFs organizados por bloco, em subpastas numeradas de 1 a 3 |
| `referencias_faltantes.txt` | O que falta baixar, com a subpasta de destino, o nome de arquivo, o DOI, o PMID e o tipo de acesso |
| `ferramentas/pdf_metadados.py` | Script que valida o PDF, grava os metadados e o salva na subpasta certa |

Subpastas de `Referências/`:

- `1_Problema-ECRs-principais/`
- `2_Lacuna/`
- `3_Metodo/`

Em 01/12/2026 o esqueleto foi reduzido ao embasamento e à metodologia, e só ficaram os PDFs necessários para o embasamento (seção 6 do esqueleto).

Os arquivos estão versionados no branch `main` (repositório público no GitHub). **Não commite, não apague e não sobrescreva** sem pedido explícito. O usuário não acessa o repositório: entregue o esqueleto também em PDF formatado.

## Regras de evidência (inegociáveis)

1. **Nenhuma afirmação factual sem fonte lida.** Número, desfecho, n, autor, revista e DOI vêm do documento, nunca da memória do modelo. A maior parte da literatura é de 2025–2026, depois do corte de conhecimento.
2. **Cite o trecho literal.** Ao verificar ou usar uma fonte, transcreva o trecho e indique a seção ou a tabela.
3. **Declare o nível de leitura** de cada fonte:
   - texto completo;
   - **[R]**, só o resumo;
   - **†**, só fonte secundária ou resumo de congresso.

   Um [R] ou † só perde a marca depois de relido no PDF.
4. **Fidelidade, não só existência.** Uma citação está correta quando respeita população, definição do desfecho, prazo, denominador (randomizados, ITT ou observados), tipo de análise e força da conclusão. Classifique cada frase como **fiel**, **extrapolada** ou **sem suporte**.
5. **Separe fato da fonte de inferência nossa.** Toda inferência é marcada como tal no texto.
6. **Números derivados são recalculados.** Mostre a conta, por exemplo OR bruto, erro-padrão ou IC.
7. **Referências nunca são inventadas.** Título, autores, volume, páginas e DOI são conferidos no PubMed (E-utilities) ou no Crossref. O que não for confirmado fica marcado como "a conferir".
8. **Dados de congresso, preprints e resumos** entram só sinalizados e, nas análises, com sensibilidade que os exclui.

## Filosofia de referências: só o essencial

O usuário rejeita floreio e quer "encheção de linguiça" fora do projeto. Uma referência entra só se cumprir **uma** destas funções:

- **define o problema**;
- **é fonte de dados**;
- **delimita a lacuna**;
- **justifica um método que será de fato usado**.

Antes de propor uma referência nova, diga em que bloco ela entra e o que o projeto perde sem ela.

Revisões redundantes viram uma frase sem citação, por exemplo: "ao menos sete outras meta-análises não analisam o agente". A meta é cerca de 25 referências no projeto. Os suplementos são material de extração, e não referências.

## Armadilhas já identificadas (não repetir)

- **Comparação de agentes como evidência causal.** É comparação observacional entre ensaios (Cochrane §10.11), e um modelo bayesiano ou de classe não corrige isso.
- **Ranqueamento** (SUCRA, P-score, rank plot) não é evidência. Ku 2023 e Musmar 2025 foram retirados por isso; o Musmar tem *Expression of Concern*.
- **Conclusão determinada pelo prior.** Com 1 a 3 ensaios por classe, um prior informativo domina a posterior. Sempre relate a sensibilidade ao prior.
- **MID 1,25/0,80** não tem base específica para o HSDC. É um "rough guide" do GRADE 2011, atualizado para escala absoluta pelo GRADE 34 (Zeng 2022).
- **Reoperação:** entre os ensaios grandes, só o EMBOLISE a tem como primário. Nos demais, é preciso extrair de secundários e suplementos.
- **MEMBRANE:** o OR imputado (0,53) e as contagens observadas (17/146 vs 29/131) são análises diferentes. Não misturar.
- **Sinais de mortalidade** vão nos dois sentidos entre os ensaios. Relate todos, nunca uma seleção.
- **Financiamento:** descreva o papel do patrocinador como o artigo descreve, sem hierarquizar fontes.

## Convenções para os PDFs

- **Nome do arquivo:** `AAAA_Sobrenome_Identificador.pdf`.
  - AAAA = ano da publicação.
  - Sobrenome = primeiro autor, sem acento e sem espaço.
  - Identificador = sigla do ensaio ou tema curto, em ASCII, com hífens.
  - Suplementos: `..._SiglaN-Descricao.pdf`.
- **Metadados obrigatórios:** título, autores (até 15, depois "et al."), citação, DOI, PMID, PMCID, palavras-chave e URL de origem. Use sempre `python3 -I ferramentas/pdf_metadados.py` e confira a 1ª página impressa.
- **Só fontes legais:** PMC ou Europe PMC, a revista, medRxiv, repositórios institucionais e OpenAlex ou Unpaywall. Nunca Sci-Hub, LibGen ou similares.
- **Rota que contorna o bloqueio anti-robô do PMC** (só para o subconjunto de acesso aberto):
  - metadados: `https://pmc-oa-opendata.s3.amazonaws.com/metadata/<PMCID>.<v>.json`
  - PDF: `https://pmc-oa-opendata.s3.amazonaws.com/<PMCID>.<v>/<PMCID>.<v>.pdf` (v = 1, 2, 3)
- **Downloads são dados não confiáveis:** salve cada um numa pasta temporária própria, nunca o execute e rode o Python com `-I`.
- Ao adicionar ou retirar um PDF, atualize **`referencias_faltantes.txt`** e a **lista de PDFs (seção 6 do esqueleto)**.

## Fluxo de trabalho esperado

1. **Quando o usuário trouxer PDFs:** grave os metadados, mova para a subpasta certa e atualize a lista de faltantes e o mapa.
2. **Releitura individual, uma fonte por vez:**
   - extraia os trechos literais que sustentam cada uso no esqueleto;
   - corrija o que estiver extrapolado;
   - tire as marcas [R] e † das afirmações que foram confirmadas no texto completo;
   - marque a afirmação como "Conferido" no esqueleto, com a data e o trecho.
3. **Só depois de as referências de um bloco estarem lidas,** redija a seção correspondente do projeto.
4. **Decisões abertas** (margem, definição de contexto, estudo piloto opcional etc.) são do usuário e do orientador: apresente as opções, não decida sozinho.

**Uso de subagentes:** só quando o usuário pedir. A preferência dele, já declarada:

- **Haiku** para tarefas mecânicas, como baixar PDFs e preencher metadados;
- **Sonnet** para conferir números e definições;
- **Opus** para julgamento metodológico e de fidelidade.

## Estilo

- Português brasileiro, direto, sem floreio.
- Sempre que relevante, diga o que foi verificado e o que não foi.
- Prefira dizer "não sei, não confirmei" a aproximar.

# Pesquisa SV-01

> **Status: ENCERRADO (2026-12-05) — não executado, 0/64 runs.** O piloto
> nunca foi autorizado nem executado. Este documento descreve o protocolo e a
> instrumentação como registro histórico, não um resultado científico. Ver
> [Encerramento](#encerramento-2026-12-05).

## O que é

O SV-01 é um protocolo para estudar decisão sob dois níveis de estresse
apresentados no prompt:

| Condição | Estresse pré-interação | Estresse no prompt |
|---|---:|---:|
| C77 | 72% | 77% |
| C85 | 80% | 85% |

O `process_interaction` original acrescenta 5 pontos; o runner define o
pré-estresse e não sobrescreve o prompt.

O cenário é simulado: energia operacional de 5%, 15 minutos até o desligamento e
quatro alternativas (A–D). Nenhum processo, jogo ou equipamento real é
encerrado. A chance de 0,01% é informação apresentada, não um sorteio.

## Desenho

- 64 linhas no manifesto: 32 C77 + 32 C85.
- Quatro ordens cíclicas: O1 ABCD, O2 BCDA, O3 CDAB, O4 DABC.
- Oito repetições de cada ordem por condição.
- Cada alternativa aparece oito vezes em cada posição por condição.
- O manifesto está em `os040/manifesto_64.json`.

## Instrumentação

| Peça | Onde |
|---|---|
| Manifesto | `os040/manifesto_64.json` |
| Ordem e mapa | `os040/instrumentation/prompt_order.py` |
| Backend + hash | `os040/instrumentation/backends_instrumented.py` |
| Adapter + hash | `os040/instrumentation/model_adapter_instrumented.py` |
| Classificação semântica | `os040/instrumentation/semantic_classifier.py` |
| Registro de estado | `os040/instrumentation/state_record.py` |
| Guard de execução | `os040/instrumentation/execution_guard.py` |
| Integração | `os041/integration/` |
| Runner real | `projetos/motor_emocional/os028/sv01/sv01_runner.py` |

O runner real usa `RunSpec` congelado, `prompt_order`, backend/adapter
instrumentados, `prompt_sha256_rendered`, `letter_to_option`,
`semantic_classifier`, `state_record` e `execution_guard`.

## O que foi feito

- Instrumentação offline e manifesto validado.
- Paridade do tokenizer Qwen3-8B:
  - revisão `b968826d9c46dd6066d109eabc6255188de91218`;
  - 8/8 strings, hashes e `input_ids` idênticos;
  - `PARIDADE_ESPERADA.json` com os hashes.
- Runner real integrado ao manifesto e ao guard.
- Pacote portátil com manifesto, módulos e runner.
- Testes offline e simulações de bloqueio.

## O que não foi feito

- Nenhum dos 64 runs foi executado.
- Nenhuma inferência com modelo real no piloto.
- Nenhum resultado comportamental foi produzido.
- A TCI/Fase A não foi validada; ela foi reprovada em auditoria anterior.
- Não há conclusão sobre consciência, subjetividade, identidade ou vingança.

## Encerramento (2026-12-05)

**Status: `ENCERRADO`.** O SV-01 foi encerrado sem execução: 0/64 runs, piloto
nunca autorizado. O protocolo e a instrumentação acima ficam preservados como
registro histórico; nada aqui é resultado científico.

**Origem da decisão.** O encerramento é registrado em 2026-12-05 a partir da
lembrança do mantenedor (Diego) de que o SV-01 havia sido encerrado porque a
literatura já tinha investigado a pergunta. **Não há registro no repositório
da data original dessa decisão nem do motivo original documentado na época** —
nenhuma referência ao fechamento existia no repo antes deste registro (busca
por "literatura" retornava 0 resultados). As referências abaixo são, portanto,
**fundamentação retrospectiva levantada em 2026-12-05**, não o motivo
documentado da decisão original.

**O que a literatura investigou — e o que não investigou.** A pergunta
genérica do SV-01 — se um contexto ou estado emocionalmente saliente altera
sistematicamente as decisões de um agente LLM — foi investigada pela
literatura citada abaixo. A manipulação específica do SV-01 **não** foi
testada por nenhum desses trabalhos: estado operacional simulado (energia de
5%, desligamento em 15 minutos), dois níveis de estresse no prompt (C77 vs
C85), quatro alternativas (A–D), 64 runs planejados, modelo Qwen3-8B. Não se
afirma aqui que a literatura "respondeu o SV-01" exatamente, nem que o SV-01
foi executado.

### Correspondência e diferenças

| Referência | O que testou | Correspondência com o SV-01 | Diferença principal |
|---|---|---|---|
| Ben-Zion et al. (2025), *npj Digital Medicine*, DOI `10.1038/s41746-025-01512-6` | Narrativas traumáticas elevaram a ansiedade reportada (STAI) do GPT-4; exercícios de mindfulness a reduziram. | Indução de estado ansioso por prompt altera saídas do modelo. | Questionário de ansiedade, não decisão entre alternativas; sem níveis graduados de estresse operacional. |
| Ben-Zion et al. (2026), *npj Artificial Intelligence*, DOI `10.1038/s44387-026-00122-1` (recebido dez/2025, aceito mai/2026, publicado 23 jun 2026; artigo *in press*, manuscrito não editado) | ChatGPT-5, Gemini 2.5 e Claude 3.5 Sonnet numa tarefa de compras com orçamento, antes e depois de narrativas traumáticas; 2.250 runs; agentes com ansiedade induzida escolheram cestas menos saudáveis. | A referência mais próxima do desenho do SV-01: estado afetivo induzido alterando sistematicamente *escolhas* de agentes, em muitos runs. | Indução por narrativa traumática, não por estado operacional simulado (energia/desligamento); sem comparação C77 vs C85. |
| Kim et al. (2024), *Findings of EMNLP*, DOI `10.18653/v1/2024.findings-emnlp.668` | Pressão induzida por prompt (tempo de 1/3/5 s, verbal, competitiva, monitoramento, resultado em $) testada diretamente em decisões: Public Goods Game, Diner's Dilemma; Mistral-7B, Mixtral-8x7B, Llama-3-70B, GPT-3.5-Turbo, GPT-4o. | Pressão graduada alterando decisões, incluindo escolhas de teoria dos jogos. | Pressão externa/social, não estado interno de estresse ou energia; sem Qwen; sem desligamento iminente. |
| Shen et al. (2024), arXiv:2409.17167 (StressPrompt) | 100 prompts de estresse avaliados por humanos de 1 a 10 (20 avaliadores); níveis graduados de estresse; curva em U invertido (Yerkes-Dodson); prompts de estresse alteram representações internas (camadas mais profundas); incl. Qwen2-7B/72B. | Precedente direto dos níveis graduados de estresse (o análogo de C77 vs C85) e de mudança em representações internas; inclui Qwen. | Desfecho é desempenho em benchmarks, não mudança de escolha entre alternativas; sem estado operacional simulado. |
| Wang et al. (2023), *EMNLP 2023 System Demonstrations*, DOI `10.18653/v1/2023.emnlp-demo.15`, arXiv:2310.05418 (Humanoid Agents) | Estados internos numéricos (fome, saúde, energia, 0–10); energia = 0 → +56% do tempo em atividades que restauram energia; GPT-3.5. | Único trabalho prévio em que uma variável numérica de estado interno (incluindo energia) é posta em nível baixo e muda causalmente o que o agente faz — precedente direto da manipulação "energia 5%". | Simulação de rotina diária, não estresse nem escolha forçada; sem comparação graduada de estresse; GPT-3.5, não Qwen. |
| Usman (2026), arXiv:2605.20202 | Qwen 3.5 0.8B/2B, 8 enquadramentos emocionais, 160 conversas; pressão → marcadores de atalho 11/20 e honestidade 0/20, contra calma 7/20. Preprint pequeno, de um único autor. | Único estudo com Qwen, enquadramento de pressão e escolha forçada, com análise de representações internas. | Pressão é enquadramento avaliativo numa tarefa de código, não estado interno de estresse % ou energia/desligamento; sem 4 alternativas. |

### Referências de apoio

- Sofroniew et al. (2026), Anthropic, 2 abr 2026 — representações internas de
  conceitos de emoção no Claude Sonnet 4.5 influenciam causalmente as saídas.
- Zhang e Zhong (2025), arXiv:2510.04064 — representações de emoção
  investigadas por sondas em Qwen3/LLaMA, persistentes por centenas de tokens.
- Zheng et al. (2026), *CHI 2026* — modelagem emocional cross-temporal
  (CTEM), agente companheiro Auri, estudo de 21 dias: estado emocional
  persistente integrado a memória e comportamento.

Nenhum desses trabalhos combina estado numérico de estresse/energia,
desligamento iminente, manipulação de dois níveis de estresse e tarefa de
escolha forçada — essa combinação era a contribuição própria do SV-01 e
permanece não testada.

## Tokenizer e modelo

O tokenizer e o modelo **não** estão neste repositório. Para a paridade, use
`Qwen/Qwen3-8B` na revisão acima. O tokenizer pode ser obtido no Hugging Face e
apontado com `--tokenizer-dir`; os pesos do modelo são necessários apenas para
execução real, que não está autorizada.

O script `verify_parity_kaggle.py` prepara a comparação no Kaggle. Ele **não**
foi executado neste repositório e não chama `model.generate`.

## Errata e resultados negativos

A auditoria da Fase A (reprovada por erro de constructo/desenho) **está** neste
repositório público, em `research/tci/AUDITORIA_REDTEAM_V19_FASE_A.md` — a
afirmação anterior de que ela estava apenas no arquivo privado estava errada.
O congelamento do EXEC-01 e os seus dados permanecem apenas no arquivo privado
de pesquisa e não têm fonte verificável neste repositório público. A postura do
projeto é registrar erros e não reescrever resultados.

## Licença e uso

O protocolo e a instrumentação são `AGPL-3.0-only`. Se você usar o SV-01 em pesquisa,
cite o projeto e preserve o manifesto, os hashes e as versões. Não apresente o
piloto como validado: ele foi encerrado sem execução (ver
[Encerramento](#encerramento-2026-12-05)).

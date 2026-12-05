# Diário do repositório

Registro público e datado do que foi feito, do que foi verificado e do que ficou
pendente. Não é um changelog técnico: é o estado real do projeto, incluindo
erros e correções.

---

## 2026-11-08 — Publicação do Kairós

### Feito

- Repositório público criado: `github.com/kairos01-lab/kairos`.
- Licença **AGPL-3.0** adicionada.
- `README.md` com posicionamento, autoria, resultados, TCI e manifesto.
- Documentos publicados: `AUTORIA`, `TCI`, `RESULTS`, `MANIFESTO`, `STATUS`,
  `ROADMAP`, `RESEARCH_SV01`, `FAQ`, `SECURITY`, `ARCHITECTURE`,
  `CONTRIBUTING`, `CODE_OF_CONDUCT` e `CITATION`.
- `research/tci/` publicado com teoria, auditoria, protocolo, Fase B, scripts e
  registros.
- Demo com córtex falso e testes locais.
- Logo e banner gerados localmente e publicados em `assets/`.
- Banner configurado como **social preview** do repositório.
- Descrição e tópicos do repositório preenchidos.
- Issue **#1** criada e fixada no topo:
  "Call for collaborators: revisão da camada afetiva e da auditoria TCI".
- Publicação feita via chave SSH `kairos-pc`; nenhum token foi colocado no código.

### Verificado

- Autenticação SSH respondeu `Hi kairos01-lab! You've successfully authenticated`.
- README renderiza no GitHub.
- Seis tópicos públicos: `affective-computing`, `ai-agents`, `guardrails`,
  `policy-engine`, `reproducibility`, `tci`.
- Social preview servindo o banner de 1280×640.
- Corpo completo da issue #1 salvo com 1.177 caracteres.
- Nenhum segredo, peso de modelo ou corpus bruto foi enviado.

### Não feito / pendente

- Piloto **SV-01 continua bloqueado** por autorização humana.
- Os **64 runs não foram executados**.
- Paridade do tokenizer verificada apenas localmente; ainda não no Kaggle.
- Sem identidade visual definitiva (logo e banner são provisórios).
- Sem revisão externa ainda.
- **Pendente:** levar a ponte Maktub ↔ TCI para `docs/TCI.md` — a pergunta do
  vetor mínimo e do sistema topológico irredutível.

### Correções

- O primeiro envio da issue #1 cortou o corpo em 154 caracteres. O texto foi
  reaberto no editor do GitHub e salvo completo.

---

## 2026-12-05 — Correções da análise (PRs #3–#8)

### Feito

- Vereditos da Fase B corrigidos para FAIL/PARTIAL (PR #3).
- Lazy import do core e limiar de reincidente no nível 3 (PR #4).
- STATUS/ROADMAP/COMECE_AQUI e fail-closed do break-glass sem binário (PR #5).
- Docs de pesquisa, licenças e OS165/F3 (PR #6).
- Fail-closed do classify_crud, httpx, numpy 2.4.6 e remoção do chrono (PR #7).
- Runner SV-01 auto-localizável e validador único de memória (PR #8).

### Verificado

- Suíte Python 689 testes, 1 falha pré-existente (os114), 188 pulados.
- Rust 64/64.

### Pendente

- Itens baixos B1–B17 (este lote).
- SV-01 continua bloqueado por autorização humana, 0/64 runs.

---

## 2026-12-05 — Encerramento do SV-01

### Feito

- SV-01 **encerrado** sem execução (0/64 runs, piloto nunca autorizado).
- `docs/RESEARCH_SV01.md` atualizado com seção de encerramento, tabela de
  correspondência e diferenças, e referências verificadas (Ben-Zion 2025 e
  2026, Kim 2024, Shen 2024, Wang 2023, Usman 2026; apoio: Sofroniew 2026,
  Zhang e Zhong 2025, Zheng 2026).
- `docs/RESULTS.md`, `docs/STATUS.md`, `docs/FAQ.md`, `docs/ROADMAP.md`,
  `README.md`, `ARCHITECTURE.md`, `AUTHORS.md`, `COMECE_AQUI.md` e
  `SECURITY.md` alinhados ao status de encerrado; SV-01 removido do trabalho
  futuro da v0.3.

### Verificado

- Nenhuma referência ao fechamento existia no repo antes deste registro
  (busca por "literatura" retornava 0 resultados).
- As referências foram conferidas nas fontes originais em 2026-12-05.
- Mudança só de documentação: nenhum código ou teste tocado.

### Pendente

- Nada pendente para o SV-01. A pendência da entrada anterior ("SV-01
  continua bloqueado por autorização humana") está superada por este
  encerramento.

---

## Como este diário funciona

- Cada entrada é datada e separa **feito**, **verificado**, **pendente** e
  **correções**.
- Resultado negativo entra como resultado, não como falha escondida.
- Nada é marcado como validado sem verificação reproduzível.

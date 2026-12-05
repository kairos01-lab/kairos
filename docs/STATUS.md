# Status do alpha

**Data:** 2026-12-05
**Versão:** 0.1.0
**Licença:** AGPL-3.0-only (SPDX)

## Onde o projeto está

- **Repositório público:** <https://github.com/kairos01-lab/kairos>
- **Branch pública:** `main`
- **HEAD público de referência:**
  `b207d80279599607d9ae9ffd53286bb55078837e` (2026-12-05, merge do PR #4)
- **Tags/releases oficiais:** nenhuma
- **Working tree local:** pode conter alterações posteriores ao commit de
  referência. O GitHub exibe o commit publicado, não o working tree.

O código publicado e o working tree podem não ser idênticos. As melhorias de
licenciamento, autoria, segurança e testes descritas abaixo estão no working
tree local e dependem de revisão e autorização para publicação.

## Código

- Demo `examples/demo_fake_cortex.py`: córtex falso, guarda falso, sem modelo,
  GPU ou rede.
- Guarda-Costas real em Rust: código-fonte em
  `projetos/motor_emocional/guarda_costas/`; o binário não é incluído.
- Núcleo Python em `projetos/motor_emocional/core/`.
- Histórico durável (OS165/F3): persistência das interações em SQLite, com
  hashes encadeados e idempotência, em
  `projetos/motor_emocional/core/interaction_history.py`; contrato em
  `docs/os165/OS165_CONTRATO_F3.md`; 33 testes em
  `tests/test_interaction_history.py`.
- Piloto SV-01: protocolo e instrumentação presentes; **não executado**.

## Testes

- **Suíte registrada:** 708 métodos de teste Python em 23 arquivos
  (contagem por AST) e 64 testes Rust (`#[test]` em
  `projetos/motor_emocional/guarda_costas/src/`).
- **Última execução (2026-12-05, sem binário Rust):** `Ran 689 tests`,
  1 falha pré-existente
  (`test_os114_binary_integrity.test_unexpected_owner_is_rejected`) e
  188 skipped.
- Teste básico público: `tests/test_basic.py`.

## SV-01

- Status: `ENCERRADO` (2026-12-05).
- Runs executados: **0/64**.
- Nenhum resultado comportamental foi produzido.
- O `AUTHORIZATION_TOKEN` do guard permanece `None`.
- O piloto nunca foi autorizado nem executado; encerrado sem execução.
  Referências e fundamentação em `docs/RESEARCH_SV01.md`.

## Publicação

- O repositório público está no commit de referência indicado acima.
- Alterações locais posteriores a esse commit não integram o HEAD público até
  revisão e autorização do mantenedor.
- A composição de um eventual release continua `NAO_DEFINIDA`.
- A oferta de licenciamento comercial existente em `README.md`, `docs/FAQ.md` e
  `ARCHITECTURE.md` não é alterada por este documento; decisões sobre ela
  dependem do titular e de avaliação jurídica.
- A publicação de qualquer lote depende de autorização explícita.

## Pendências principais

- Revisar e publicar o primeiro lote documental.
- Corrigir avisos de terceiros e decidir o escopo do arquivo de licenças.
- Reexecutar as suítes Python e Rust antes de publicar código.
- Decidir o destino dos seis textos de licença de modelo ignorados.
- Definir a política de uso do nome/marca Kairós.
- Avaliar juridicamente MPL/LGPL/CNRI, modelos e versões antigas dos assets.

## Observações

- O codinome histórico **Maktub** aparece nos artefatos congelados do SV-01.
- O framework público chama-se **Kairós**.
- Nenhum resultado científico é declarado.
- Este documento não declara conformidade jurídica integral.

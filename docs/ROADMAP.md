# Roadmap

## v0.1 — alpha público (este repositório)

- Núcleo emocional, policy engine, memória, córtex, dashboard.
- Guarda-Costas em Rust (código-fonte; binário não incluído).
- Protocolo SV-01 e instrumentação.
- Demo sem modelo e testes básicos.
- Documentação, licença AGPL-3.0-only, segurança e conduta.

## v0.2 — usabilidade

- API HTTP mínima para o motor — já existe
  (`projetos/motor_emocional/core/web_server.py`).
- Exemplo com modelo local pequeno (opcional; sem GPU no demo).
- Docker/compose para subir o dashboard.
- CI com testes — já existe (`.github/workflows/ci.yml`); verificação de
  segredos no CI ainda pendente.
- Mais testes de integração e exemplos de `state_record`.

## v0.3 — pesquisa

- SV-01 **encerrado** (2026-12-05), sem execução — ver
  `docs/RESEARCH_SV01.md`. Não faz mais parte do trabalho futuro.
- Paridade do tokenizer no ambiente Kaggle.
- Publicação de resultados honestos, incluindo limitações e resultados negativos.
- Revisão independente do desenho e da análise.

## v1.0 — produto/comunidade

- Core estável e versionado.
- Suporte a múltiplos provedores de LLM.
- Dashboard hospedado e integrações.
- Modelo open-core: núcleo aberto; hospedagem, suporte e policy packs pagos.
- Governança, roadmap público e programa de parceiros.

## Fora de escopo por enquanto

- Controle de processos reais sem sandbox.
- Alegações de consciência, subjetividade ou AGI.
- Execução dos 64 runs do SV-01 (encerrado em 2026-12-05; ver
  `docs/RESEARCH_SV01.md`).
- Publicação de dados brutos ou credenciais.

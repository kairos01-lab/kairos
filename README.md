<p align="center">
  <img src="assets/banner.png" alt="Kairós — affective control, guardrails, research" width="720">
</p>

# Kairós

**Kairós** é uma camada de controle afetivo auditável para agentes: estado interno,
estresse, política de degradação, memória e guardrails. É uma **simulação** de
controle — não é consciência, não é AGI e não é “emoção real”.

O projeto nasceu com o codinome de pesquisa **Maktub**. O código e os protocolos
históricos preservam esse nome; o framework público chama-se **Kairós**.

**Status:** alpha de pesquisa. Não é pronto para produção. Veja `docs/STATUS.md`.
**Licença:** GNU Affero General Public License, versão 3, SPDX `AGPL-3.0-only`
(`LICENSE`).
**Diário:** o registro datado do que foi feito e verificado está em `docs/DIARIO.md`.

---

## Autoria e processo

Este projeto foi concebido e dirigido por **Diego Melo Rodrigues Ferraz**
(**nexialista**) em **simbiose com uma bancada de LLMs**. A pessoa define as
perguntas, a direção, as decisões e a responsabilidade; a bancada de LLMs ajuda
a implementar, revisar, auditar e documentar. Não foi feito sozinho. Também não
foi feito “pela IA”. Foi um processo humano-máquina.

Leia `docs/AUTORIA.md`. O manifesto (opinião) está em `docs/MANIFESTO.md`.

### O currículo que ninguém pediu

O criador deste projeto não tem especialização em nada. Não é formado. Não
estudou em escola privada. Não terminou o ensino médio, porque não se encaixava
em nenhuma caixinha.

| Item | Status |
|---|---|
| Especialização | Nenhuma. |
| Diploma | Ensino médio incompleto. |
| Escola | Pública. |
| Caixinha | Nenhuma. |
| Método | Nexialismo com uma bancada de LLMs. |
| Currículo | Este repositório. |

Um bilionário disse que prefere um preguiçoso genial a um especialista
esforçado. A frase é atribuída a Bill Gates; não sei se é verdade, mas o caso
aqui parece. O criador é preguiçoso o suficiente para não querer fazer do jeito
difícil, e teimoso o suficiente para não aceitar que não dava.

E sim: este README também foi escrito com um LLM, sob direção humana. A
diferença é que aqui o LLM não assina, não responde legalmente e não leva a
culpa.

> Isso não é apologia à ignorância. É um aviso: currículo não é o mesmo que
> capacidade, e caixinha não é o mesmo que competência.

---

## O que tem aqui

| Camada | O que faz |
|---|---|
| Matriz emocional | Estado de 3 eixos: valência, energia e previsibilidade. |
| Fígado virtual | Acumula estresse com decaimento exponencial e gatilhos. |
| Policy Engine 2.0 | Traduz estresse em níveis 0–3, com ação e modificadores. |
| Memória | ChromaDB com embeddings 3D determinísticos e ponte de contexto. |
| Córtex | Monta o prompt e chama um LLM (API ou local); no demo, é falso. |
| Guarda-Costas | Ponte Python → Rust para hard block, kernel check e break glass. |
| Histórico durável (OS165/F3) | Registro das interações em SQLite, com hashes encadeados e idempotência; contrato em `docs/os165/OS165_CONTRATO_F3.md`. |
| Dashboard | Painel matplotlib e servidor FastAPI/WebSocket (opcional). |
| SV-01 | Protocolo de pesquisa com manifesto, hashes e instrumentação. |
| TCI | Tentativa de operacionalizar Φ_MIP × Σ; auditoria negativa em `research/tci/`. |

## Resultados que merecem atenção

- **Auditoria V19 (TCI): negativa metodológica.** O teste foi reprovado por
  erro de constructo/desenho. O valor é mostrar por que um teste aparentemente
  rigoroso não testava a teoria — e evitar um falso positivo.
- **E3-R B vs D: associação descritiva (C).** Recomendação 23/30 vs 29/30;
  referência 12/30 vs 0/30. Post hoc, uma coleta, estresse/política
  confundidos; não é evidência causal.
- **Paridade do tokenizer: 8/8.** Strings, hashes e `input_ids` idênticos;
  validação de engenharia, não resultado comportamental.
- **SV-01: encerrado sem execução (2026-12-05).** Protocolo e instrumentação prontos; 0/64 runs.

Leia `docs/RESULTS.md` para os níveis de evidência e as ressalvas.

## Demo em 2 minutos (sem GPU e sem modelo)

Requisitos: Python 3.11+ e terminal.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python examples/demo_fake_cortex.py
```

O demo usa um córtex falso e um Guarda-Costas falso. Ele mostra o fluxo:

```text
estado emocional -> estresse -> política -> prompt -> resposta -> registro
```

Nenhum modelo, GPU, rede ou API é chamado.

## Testes

```bash
python -m unittest discover -s tests -v
```

## Estrutura

```text
projetos/motor_emocional/
  core/                       matriz, fígado, política, memória, córtex, dashboard
  os028/sv01/                 protocolo e runner do SV-01
  guarda_costas/              código-fonte Rust do Guarda-Costas
os040/instrumentation/        prompt_order, hash, state_record, guard
os040/manifesto_64.json         manifesto de 64 linhas (SV-01)
os041/integration/            RunSpec, tokenizer real e doubles de teste
research/sv01/                hashes esperados da paridade
examples/                     demo sem modelo
tests/                        testes offline
docs/                         arquitetura, pesquisa, FAQ, roadmap
run_packaged.py               launcher do pacote de pesquisa
```

O layout de `os040`/`os041`/`projetos` foi preservado para manter a
reprodutibilidade dos caminhos relativos do experimento. O demo genérico não
depende desses caminhos.

## Pesquisa SV-01

O SV-01 compara decisões sob dois níveis de estresse no prompt (C77 e C85) em
quatro ordens de alternativas, com manifesto de 64 linhas, hash do prompt
renderizado e registro completo. O piloto foi encerrado em 2026-12-05 sem
execução e os 64 runs **não foram executados**. Leia `docs/RESEARCH_SV01.md` antes de usar qualquer
resultado.

O ambiente de paridade usa `transformers 5.22.1`, `tokenizers 0.23.1` e o
tokenizer Qwen3-8B na revisão
`b968826d9c46dd6066d109eabc6255188de91218`. Os arquivos do tokenizer e os pesos
do modelo **não** estão neste repositório; veja `docs/RESEARCH_SV01.md`.

## Pesquisa TCI

O projeto tentou operacionalizar a TCI (Φ_MIP × Σ) no V19. A auditoria interna
**reprovou** o teste: Φ foi medido como TE, a independência da Fase B era
tautológica e o desfecho não media resiliência. Não há resultado positivo da
TCI. O material histórico e a auditoria estão em `research/tci/`; o resumo
está em `docs/TCI.md`.

Isso é uma **negativa metodológica**, não uma validação. Se você quer retomar a
TCI, comece por Φ_MIP, mesmo sistema causal e um desfecho de resiliência sob
perturbação.

## Manifesto

`docs/MANIFESTO.md` — uma opinião sobre fragmentação de pesquisa, nexialismo e
simbiose homem-máquina. Não é resultado científico.

## Licença

O código original está sob **GNU Affero General Public License, versão 3,
SPDX `AGPL-3.0-only`** (`LICENSE`, texto oficial). Em resumo: se você modificar
e disponibilizar o software como serviço de rede, precisa oferecer o
código-fonte correspondente aos usuários. Uso comercial é permitido sob a
AGPL-3.0-only, desde que a licença seja cumprida.

Para uso comercial em produto fechado, é possível negociar uma **licença
comercial separada** com o autor.

Copyright (C) 2026 Diego Melo Rodrigues Ferraz. Veja `AUTHORS.md` e `NOTICE`.

Arquivos de terceiros (dependências Python, crates Rust, tokenizer/modelo Qwen)
mantêm suas próprias licenças. Veja `THIRD_PARTY_LICENSES.md`.

A licença do software não substitui nem absorve automaticamente as licenças de
terceiros ou dos assets.

Os quatro arquivos visuais `assets/banner.png`, `assets/logo.png`,
`assets/banner.svg` e `assets/logo.svg` são licenciados sob **CC BY 4.0**,
conforme `ASSETS_LICENSE.md`. Essa licença não concede, por si só, direitos
sobre o nome Kairós, marca ou outros elementos de identidade não incluídos
expressamente.

A marca **Kairós** e os demais elementos de identidade não incluídos nos quatro
arquivos acima não são licenciados pela AGPL nem pela CC BY. Uso do nome como
marca ou endosso deve ser tratado com o responsável pelo projeto.

## Segurança

Este é um alpha de pesquisa. Não use em produção, não aponte o Guarda-Costas
para processos reais sem revisão e não rode o piloto sem autorização humana
explícita. Veja `SECURITY.md`.

## Contribuindo

Veja `CONTRIBUTING.md` e `CODE_OF_CONDUCT.md`. Issues e discussões são bem-vindas.

# Machine worksheet — JoaoInfante16/sistemaPROGESTAO/CLAUDE.md
Coder: machine (moonshotai/kimi-k3.1-pro, two-track P6) · codebook v1 · QUARANTINED until human blind coding completes

## Pass 1 — Rules: flags and purpose (chronological, first appearance)

| Rule ID | First-appearance commit | Rule text (verbatim) | EC (Y/N + deciding part) | Purpose (Y/N) | UL (Y/N/NA + evidence class) |
|---|---|---|---|---|---|
| R1 | 8a1ae16 (2026-04-16) | "**Sempre referir como SIMEops** em código, docs, logs." | NO (EC2 fails) | NO | NA |
| R2 | 8a1ae16 (2026-04-16) | "Ler e respeitar [workdesk/WORKFLOW.md](workdesk/WORKFLOW.md)." | YES (both hold) | NO | NA |
| R3 | 8a1ae16 (2026-04-16) | "- **Sócio, não funcionário** — discutir antes de codar, questionar pedidos que parecem errados, discordar com argumento." | YES (both hold) | NO | NA |
| R4 | 8a1ae16 (2026-04-16) | "- **Pró-ativo** — reportar achados inesperados na hora, sem esperar ser perguntado." | YES (both hold) | NO | NA |
| R5 | 8a1ae16 (2026-04-16) | "- **Sem agentes de code review/auditoria** — investigar manual com Grep+Read, mostrar findings, só codar após aprovação." | NO (EC2 fails) | NO | NA |
| R6 | 8a1ae16 (2026-04-16) | "- **Fixes cirúrgicos** — nada de scope creep. Bug fix ≠ refactor." | NO (EC1 fails) | NO | NA |
| R7 | 8a1ae16 (2026-04-16) | "- **Avisar quando prompt for ruim** — se a forma de pedir não aproveita bem o modelo, dizer antes de executar." | YES (both hold) | YES | NA |
| R8 | 8a1ae16 (2026-04-16) | "- [workdesk/DEV_LOG.md](workdesk/DEV_LOG.md) — **passado**. Append a cada mudança de código ou decisão técnica. Sem esperar pedido." | YES (both hold) | NO | NA |
| R9 | 8a1ae16 (2026-04-16) | "- [workdesk/ROADMAP.md](workdesk/ROADMAP.md) — **futuro**. Revisado junto com João no fim da sessão." | YES (both hold) | NO | YES |
| R10 | 8a1ae16 (2026-04-16) | "- [workdesk/ARQUITETURA.md](workdesk/ARQUITETURA.md) — **presente**. Editado in-place quando algo estrutural muda." | YES (both hold) | NO | NA |
| R11 | 8a1ae16 (2026-04-16) | "Toda migration SQL em [workdesk/SQL/migrations/](workdesk/SQL/migrations/) **obriga** entrada em [workdesk/SQL/MIGRATIONS_LOG.md](workdesk/SQL/MIGRATIONS_LOG.md) no mesmo turno." | YES (both hold) | NO | NA |
| R12 | 8a1ae16 (2026-04-16) | "Fim de sessão: revisar ROADMAP + ARQUITETURA + confirmar DEV_LOG antes de fechar." | YES (both hold) | NO | NA |
| R13 | 8a1ae16 (2026-04-16) | "npx tsc --noEmit         # OBRIGATÓRIO após mudança TS" | YES (both hold) | NO | NA |
| R14 | 8a1ae16 (2026-04-16) | "flutter clean            # OBRIGATÓRIO antes de build pra mudança visual" | YES (both hold) | NO | NA |
| R15 | 8a1ae16 (2026-04-16) | "Testar APK em **device físico via LAN IP**, nunca emulador." | YES (both hold) | NO | NA |
| R16 | 8a1ae16 (2026-04-16) | "- **gpt-5-nano NÃO funciona** (reasoning tokens) — manter `gpt-4o-mini`." | NO (EC2 fails) | YES | NA |
| R17 | 8a1ae16 (2026-04-16) | "- **CORS no Render** usa callback function, **não array direto** (array não funciona em produção)." | NO (EC2 fails) | YES | NA |
| R18 | 8a1ae16 (2026-04-16) | "- **Scan CRON** filtra `type === 'city'` — escanear `state` polui banco com cidades erradas." | NO (EC2 fails) | YES | NA |
| R19 | 8a1ae16 (2026-04-16) | "- **Cidade + estado no Filter2** — sem estado, São José (SC) vira São José (SP)." | NO (EC2 fails) | YES | NA |
| R20 | 8a1ae16 (2026-04-16) | "hot reload só pelo terminal do VSCode." | NO (EC2 fails) | NO | NA |
| R21 | 8a1ae16 (2026-04-16) | "- `git push --force` (qualquer branch)" | NO (EC2 fails) | NO | NA |
| R22 | 8a1ae16 (2026-04-16) | "- `git reset --hard`, `git clean -f`, `git checkout .`" | NO (EC2 fails) | NO | NA |
| R23 | 8a1ae16 (2026-04-16) | "- `git commit --no-verify` ou bypass de hooks" | NO (EC2 fails) | NO | NA |
| R24 | 8a1ae16 (2026-04-16) | "- Migration SQL destrutiva: `DROP`, `TRUNCATE`, `ALTER ... DROP COLUMN`" | NO (EC2 fails) | NO | NA |
| R25 | 8a1ae16 (2026-04-16) | "- Commit de `.env`, credentials, keystores" | NO (EC2 fails) | NO | NA |
| R26 | 8a1ae16 (2026-04-16) | "- Merge direto em `main`" | NO (EC2 fails) | NO | NA |
| R27 | 8a1ae16 (2026-04-16) | "- Instalação/remoção em massa de dependências" | NO (EC2 fails) | NO | NA |
| R28 | 8a1ae16 (2026-04-16) | "Ação reversível = pode. Afeta produção ou perde dados = pergunta primeiro." | YES (both hold) | NO | NA |
| R29 | 25e7ab0 (2026-04-18) | "- `env/prod.json` NÃO é versionado (contém SENTRY_DSN). Use `env/prod.json.example` como template." | NO (EC2 fails) | YES | NA |
| R30 | e814883 (2026-08-02) | "Começa com o bloco **ESTADO DO MUNDO** — leia primeiro em sessão nova." | YES (both hold) | NO | NA |
| R31 | e814883 (2026-08-02) | "Fase encerrada é **arquivada** em `workdesk/Fases/Fase N/` (DEV_LOG + ROADMAP daquela fase), e a raiz recomeça com a fase seguinte." | NO (EC2 fails) | NO | NA |
| R32 | fd090c1 (2026-08-02) | "- 📌 **vivos** (nunca arquivados, editados no lugar): `ARQUITETURA`, `API_CONTRATO`, `BACKEND_PENDENTE`, `WORKFLOW`, `SQL/`" | NO (EC2 fails) | NO | NO (stated audit) |
| R33 | 60c36e4 (2026-08-02) | "- 📌 **vivos** — descrevem o estado atual, editados in-place, **continuam na raiz** depois do encerramento: `ARQUITETURA`, `API_CONTRATO`, `BACKEND_PENDENTE`, `WORKFLOW`, `SQL/`" | NO (EC2 fails) | NO | NA |
| R34 | 60c36e4 (2026-08-02) | "**Ao encerrar uma fase**, a pasta `Fases/Fase N/` tem que ficar **auto-contida**: recebe os documentos 🗂️ recortados, uma **cópia** da `ARQUITETURA` (retrato do sistema no fim da fase — a viva continua na raiz) e um **README** que resume o que a fase resolveu, as descobertas que valem para sempre e os erros cometidos. Só então a raiz recomeça com DEV_LOG e ROADMAP novos." | NO (EC2 fails) | YES | NA |
| R35 | 0af5174 (2026-08-04) | "se aparecer uma segunda cópia dele em outro documento, apagar a cópia." | NO (EC2 fails) | YES | NA |
| R36 | 0af5174 (2026-08-04) | "🚨 **REGRA ZERO DA WORKDESK: documento não copia o que o código já diz.** Sem stack, sem árvore de arquivos, sem lista de chaves de config, sem shapes de request, sem versões de dependência — isso se lê na fonte, em dois segundos, e sempre certo. A cópia **apodrece calada** e vira uma segunda verdade que faz errar com confiança (em 04/08 a ARQUITETURA afirmava 4 coisas falsas dentro de uma caixa escrita "LEIA ANTES DE MEXER"). Entra na workdesk só o que **custa dinheiro ou tempo para redescobrir**: medições, o porquê das decisões, o que foi tentado e falhou, e o estado do que não se enxerga do código. **O porquê de uma linha específica mora num comentário colado nela, não aqui.**" | NO (EC2 fails) | YES | NA |
| R37 | 0af5174 (2026-08-04) | "**Arquivar 🗂️ na hora certa.** O `FRONTEND_BRIEFING` dizia "o app ignora oito campos" meses depois do app parar de ignorar, e seguia sendo apontado como "documento de entrada" em três lugares. Documento que descreve problema resolvido é pior que documento nenhum." | NO (EC2 fails) | YES | NA |
| R38 | 702832d (2026-08-27) | "- **Verificar antes de afirmar** — nenhum documento é fonte da verdade sobre o código. Antes de escrever "X está quebrado" ou "falta fazer Y", **conferir na fonte**. Em 27/08, 20 minutos de Grep acharam três pendências consertadas semanas antes, uma delas no bloco que mandava ler primeiro." | NO (EC2 fails) | YES | NA |
| R39 | 702832d (2026-08-27) | "**Quando o João estiver frustrado** ("puta merda", "não sei mais o que fazer"): cortar a análise longa e ir direto aos 3 principais culpados + proposta de fix. Análise extensa só quando ele pedir." | YES (both hold) | NO | NA |
| R40 | 702832d (2026-08-27) | "**O João autorizou consultar a documentação da Anthropic sobre o próprio modelo** para saber como ser mais eficaz." | YES (both hold) | YES | NA |
| R41 | 702832d (2026-08-27) | "📍 **O único pedaço de "presente" que fica no DEV_LOG** é o bloco **ONDE PARAMOS**, no topo: **teto de ~25 linhas, sempre sobrescrito, nunca acumulado**. Passou disso, é porque virou arquitetura ou virou roadmap — mandar para o documento certo. Foi ignorar esse teto que criou o ESTADO DO MUNDO." | NO (EC2 fails) | YES | NA |
| R42 | 702832d (2026-08-27) | "🚨 **A fase fecha quando o TRABALHO que dá nome a ela termina** — não quando o mês vira, não quando o João pede. Se o DEV_LOG passar de **~1.500 linhas** ou começar a cobrir dois assuntos que não se conversam, a fase já devia ter fechado: propor o corte na hora. A antiga "Fase 9" acumulou **25 dias, seis trabalhos distintos e 5.053 linhas** antes de alguém notar." | YES (both hold) | YES | NA |
| R43 | 702832d (2026-08-27) | "**Documento arquivado não se reescreve.** Retrato é retrato — link quebrado em pasta de fase é esperado, e o que sumiu está mapeado no [índice das fases](workdesk/Fases/README.md)." | NO (EC1 fails) | YES | NA |
| R44 | 702832d (2026-08-27) | "5. **Commit feito** — ou adiado explicitamente, com motivo" | YES (both hold) | NO | NA |
| R45 | 702832d (2026-08-27) | "> **Nada disto é sagrado.** Se uma regra daqui atrapalhar, o João reporta e a gente revisa. Refinar com o uso, não engessar." | YES (both hold) | YES | NA |
| R46 | 702832d (2026-08-27) | "- [ROADMAP](workdesk/ROADMAP.md) — **futuro**, em três seções: 🔴 AGORA / 🟡 DEPOIS / 🔵 IDEIAS. **Item feito SAI** — não vira ✅ de troféu, a história dele já está no DEV_LOG." | NO (EC2 fails) | YES | NA |
| R47 | a6c53b3 (2026-08-28) | "Achou algo? Ou o documento ficou para trás (corrija o documento), ou o identificador é externo legítimo (adicione a `EXTERNOS` no script, **com o motivo escrito**)." | NO (EC2 fails) | NO | NA |
| R48 | a6c53b3 (2026-08-28) | "📁 **O nome da pasta carrega o período:** `Fase 08 — 2026-07-30 a 2026-08-02`. Com o zero à esquerda, a ordem alfabética é a cronológica." | NO (EC2 fails) | YES | NA |
| R49 | 933d92c (2026-09-04) | "- 🚨 **Achou defeito no material da SIC, propôs melhoria, desviou do formulário deles ou recusou uma ideia?** Entrada em [MUDANCAS.md](workdesk/Prot%C3%B3tipo/MUDANCAS.md) **no mesmo turno**, com os quatro campos (Forms hoje · App · Por quê, com medição · Status). **É o documento da apresentação:** o João vai ter que demonstrar cada diferença na frente do cliente, meses depois, e o motivo não se reconstrói. Nunca deixar para o fim da sessão." | YES (both hold) | YES | NA |
| R50 | 933d92c (2026-09-04) | "Depois **ler o PNG** e criticar o próprio resultado. Só entregar ao João depois de algumas voltas." | NO (EC2 fails) | NO | NA |
| R51 | 933d92c (2026-09-04) | "⚠️ Rodar pelo PowerShell — pelo Bash o Edge não gera arquivo." | NO (EC2 fails) | YES | NA |
| R52 | 933d92c (2026-09-04) | "⚠️ **Vale para HTML** (dashboard, relatório, protótipo). **Não** substitui o teste do Flutter em device físico — ali o Claude continua cego." | NO (EC1 fails) | YES | NA |
| R53 | 7ddf485 (2026-09-04) | "🚨 **Árvore de arquivo não mora em documento — nem aqui.**" | NO (EC1 fails) | NO | NA |
| R54 | 7ddf485 (2026-09-04) | "**Onde algo mora, procure.**" | NO (EC2 fails) | NO | NA |
| R55 | 9af7460 (2026-09-04) | "**Do João:** a lógica e o desenho do sistema. O que o cliente precisa, o que cada papel faz, o que o produto promete. 🚨 **Isso nunca se infere** — depende de necessidade de cliente, e quem conhece o negócio é ele." | NO (EC1 fails) | YES | NA |
| R56 | 9af7460 (2026-09-04) | "**Como perguntar:** uma pergunta por vez, com recomendação e consequência — nunca menu aberto. *"Recomendo A porque B; se preferir C, custa D."* Menu de opção técnica gasta a atenção dele, e aí ele para de ler as perguntas que importam." | YES (both hold) | YES | NA |
| R57 | 9af7460 (2026-09-04) | "**Como reportar:** em comportamento, **nunca em código**." | YES (both hold) | NO | NA |
| R58 | 9af7460 (2026-09-04) | "**Como o trabalho anda:** planejamento largo primeiro (visão geral, briefing), depois construção por etapas, com dúvida específica em cada uma. **Não é indecisão, é o método** — o detalhe fino se decide quando a etapa chega e o contexto está na mesa, não meses antes no papel. Não exigir que ele feche tudo na largada." | YES (both hold) | YES | NA |
| R59 | 4101554 (2026-09-04) | "2. **Testes** — `npm test` **verde**, e caminho novo que o cliente enxerga **ganha teste**" | NO (EC2 fails) | NO | NA |
| R60 | 4101554 (2026-09-04) | "🚨 **Teste vermelho se conserta ANTES de qualquer coisa, e a suspeita começa no teste, não no código.** Em 04/09 a suíte estava com 10 de 17 suítes quebradas e **nenhuma era bug** — eram testes descrevendo um sistema que já tinha mudado. Oito deles exigiam que o Filter1 aprovasse tudo com a OpenAI fora do ar, que é o oposto da regra 8 da ARQUITETURA: quem "consertasse o código para o teste passar" reintroduziria um vazamento de dinheiro. **Teste velho não é neutro — é instrução errada esperando alguém obediente.** Mudou o código de propósito? Atualize o teste. Não sabe qual dos dois está certo? **Vá na fonte e pergunte**, nunca escolha o mais fácil." | NO (EC2 fails) | YES | NA |
| R61 | 4101554 (2026-09-04) | "📌 **O nome do teste se escreve em comportamento, em português** — *"o consultor só enxerga as lojas da carteira dele"*, não *"deve filtrar por scope"*. A saída do `npm test` é a lista do que o sistema promete, e é assim que o João revisa sem ler código (§1)." | NO (EC2 fails) | YES | NA |
| R62 | 3febe05 (2026-09-04) | "Antes de escrever qualquer coisa em qualquer lugar, decidir a camada. Elas têm **custos muito diferentes**, e escrever na errada é o que apodreceu o §5 (uma árvore de pastas na camada mais cara do projeto, 86% falsa, lida em toda sessão por semanas)." | YES (both hold) | YES | NA |
| R63 | 3febe05 (2026-09-04) | "🚨 **Nunca escrever a mesma coisa em duas camadas.** É a segunda verdade nascendo — e a de cima sempre ganha por ser lida primeiro, mesmo quando está errada. Se algo já está no CLAUDE.md, não vai para a memória; se está no código, não vai para documento nenhum." | NO (EC1 fails) | YES | NA |
| R64 | 956ecc7 (2026-09-04) | "📅 **Comentário que explica uma decisão leva a data dela.** Não é enfeite: sem data não dá para saber se o comentário ainda descreve a realidade ou se é o fantasma de uma decisão revertida — e a diferença entre "isto é assim de propósito" e "isto ficou assim" é justamente o que faz uma instância nova respeitar ou desfazer. Vale para comentário de código, entrada de teste e nota de config. Exemplo bom, do `filter0Regex.ts`: *"Removidas as ambíguas que disparavam falso negativo (…) `receita` batia em 'Receita Federal apreendeu'"* — em 04/09 esse comentário foi a única coisa que impediu que um teste velho fizesse a gente desfazer o conserto." | NO (EC2 fails) | YES | NA |
| R65 | 956ecc7 (2026-09-04) | "⚙️ **O encerramento é um comando:** `/fechar-fase`. A parte mecânica (numeração, datas, mover, recriar a raiz, **carregar o 🟡 DEPOIS e o 🔵 IDEIAS para o ROADMAP novo**) é do [script](workdesk/scripts/fechar-fase.cjs), que recusa rodar com a árvore suja. A parte que exige ler a fase inteira — o README, e decidir o que virou ARQUITETURA — está na [skill](.claude/skills/fechar-fase/SKILL.md)." | NO (EC2 fails) | NO | NA |
| R66 | 1c1d6c6 (2026-09-04) | "🚨 **Qual é a fase de agora não se escreve aqui.** Esta linha já disse "Fase 11" durante a Fase 12 inteira — é o tipo de frase que envelhece sozinha a cada poucas semanas, na camada mais cara do projeto. A fase corrente está no título do [DEV_LOG](workdesk/DEV_LOG.md) e do [ROADMAP](workdesk/ROADMAP.md); as encerradas, no [índice](workdesk/Fases/README.md)." | NO (EC1 fails) | YES | NA |

## Pass 2 — Repair episodes (five codes)

| Episode | Response commit | Code 1 (function: holder) | Code 2 (repair move) | Code 3 (trigger) | Code 4 (driver) | Code 5 (reason) | Qualifiers |
|---|---|---|---|---|---|---|---|
| E1: Phase numbering was concurrent and inconsistent across the a | e814883 (2026-08-02) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E2: João’s question exposed a document-classification inconsiste | fd090c1 (2026-08-02) | acting: held by the agent | Promise | Competence (agent) | Relationship | Yes in the commit message | — |
| E3: The agent had written that ARQUITETURA was never archived wi | 60c36e4 (2026-08-02) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E4: After João pointed out an incomplete cleanup, duplicate and  | 0af5174 (2026-08-04) | acting: held by the agent | Scope limit | Competence (agent) | Relationship | Yes in the commit message | — |
| E5: The ESTADO DO MUNDO block prescribed as first reading had be | 702832d (2026-08-27) | acting: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E6: A source inspection found three supposedly pending items tha | 702832d (2026-08-27) | checking: held by the agent | Verification gate (standard) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E7: WORKFLOW.md required monthly _archive rotation while CLAUDE. | 702832d (2026-08-27) | acting: held by the agent | Promise | Design conflict (instructions) | Relationship | Yes in the commit message | — |
| E8: ARQUITETURA, ESTADO DO MUNDO, and MIGRATIONS_LOG had all rot | a6c53b3 (2026-08-28) | checking: gated (with qualifiers) (held by the agent → gated (automatic: SessionStart workdesk verifier)) | Verification gate (migrated: workdesk/scripts/verificar-workdesk.cjs on SessionStart) | Competence (instructions) | Relationship | Yes in the commit message | — |
| E9: The prior phase-closing rule, “when the named work ends,” wa | a6c53b3 (2026-08-28) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E10: Phase folder names sorted lexically rather than chronologica | a6c53b3 (2026-08-28) | acting: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E11: The verifier’s first run produced 15 false positives; it was | a6c53b3 (2026-08-28) | acting: held by the agent | Scope limit | Competence (tool) | Project | Yes in the commit message | — |
| E12: SIC planning artifacts had existed without version history o | 933d92c (2026-09-04) | acting: held by the agent | Promise | Competence (project code) | Project | Yes in the commit message | — |
| E13: Six of seven paths in the CLAUDE.md backend tree no longer e | 7ddf485 (2026-09-04) | checking: held by the agent | Promise | Competence (instructions) | Relationship | Yes in the commit message | — |
| E14: The existing “discuss before coding” rule was too vague to w | 9af7460 (2026-09-04) | choosing: kept by the human | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E15: Typecheck had a written rule and was obeyed, but testing did | 4101554 (2026-09-04) | checking: gated (with qualifiers) (new rule → gated (automatic: CI on push and pull request)) | Verification gate | Competence (instructions) | Relationship | Yes in the commit message | — |
| E16: The same stale file-tree incident showed that duplicate info | 3febe05 (2026-09-04) | acting: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |
| E17: A dated filter0Regex comment was the only thing that stopped | 956ecc7 (2026-09-04) | acting: held by the agent | Promise | Competence (near-miss) | Relationship | Yes in the commit message | — |
| E18: The CLAUDE.md line naming the current phase remained “Fase 1 | 1c1d6c6 (2026-09-04) | acting: held by the agent | Scope limit | Competence (instructions) | Relationship | Yes in the commit message | — |

## Pass 3 — Outcomes (full history)

| Rule ID | Outcome type | Outcome commit | Commits to event | Days to event |
|---|---|---|---|---|
| R1 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R2 | Revision | 702832d (2026-08-27) | 6 | 133 |
| R3 | Revision | 9af7460 (2026-09-04) | 10 | 141 |
| R4 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R5 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R6 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R7 | Revision | 702832d (2026-08-27) | 6 | 133 |
| R8 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R9 | Revision | 0af5174 (2026-08-04) | 5 | 110 |
| R10 | Revision | a6c53b3 (2026-08-28) | 7 | 134 |
| R11 | Revision | 702832d (2026-08-27) | 6 | 133 |
| R12 | Revision | 702832d (2026-08-27) | 6 | 133 |
| R13 | Revision | 702832d (2026-08-27) | 6 | 133 |
| R14 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R15 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R16 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R17 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R18 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R19 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R20 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R21 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R22 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R23 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R24 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R25 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R26 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R27 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R28 | None (censored) | 1c1d6c6 (2026-09-04) | 14 | 141 |
| R29 | None (censored) | 1c1d6c6 (2026-09-04) | 13 | 139 |
| R30 | Revision | 0af5174 (2026-08-04) | 3 | 2 |
| R31 | Revision | fd090c1 (2026-08-02) | 1 | 0 |
| R32 | Revision | 60c36e4 (2026-08-02) | 1 | 0 |
| R33 | Revision | 0af5174 (2026-08-04) | 1 | 2 |
| R34 | Revision | 702832d (2026-08-27) | 2 | 25 |
| R35 | Revision | 702832d (2026-08-27) | 1 | 23 |
| R36 | None (censored) | 1c1d6c6 (2026-09-04) | 9 | 31 |
| R37 | None (censored) | 1c1d6c6 (2026-09-04) | 9 | 31 |
| R38 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R39 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R40 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R41 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R42 | Revision | a6c53b3 (2026-08-28) | 1 | 1 |
| R43 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R44 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R45 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R46 | None (censored) | 1c1d6c6 (2026-09-04) | 8 | 8 |
| R47 | None (censored) | 1c1d6c6 (2026-09-04) | 7 | 7 |
| R48 | Revision | 956ecc7 (2026-09-04) | 6 | 7 |
| R49 | None (censored) | 1c1d6c6 (2026-09-04) | 6 | 0 |
| R50 | None (censored) | 1c1d6c6 (2026-09-04) | 6 | 0 |
| R51 | None (censored) | 1c1d6c6 (2026-09-04) | 6 | 0 |
| R52 | None (censored) | 1c1d6c6 (2026-09-04) | 6 | 0 |
| R53 | None (censored) | 1c1d6c6 (2026-09-04) | 5 | 0 |
| R54 | None (censored) | 1c1d6c6 (2026-09-04) | 5 | 0 |
| R55 | None (censored) | 1c1d6c6 (2026-09-04) | 4 | 0 |
| R56 | None (censored) | 1c1d6c6 (2026-09-04) | 4 | 0 |
| R57 | None (censored) | 1c1d6c6 (2026-09-04) | 4 | 0 |
| R58 | None (censored) | 1c1d6c6 (2026-09-04) | 4 | 0 |
| R59 | None (censored) | 1c1d6c6 (2026-09-04) | 3 | 0 |
| R60 | None (censored) | 1c1d6c6 (2026-09-04) | 3 | 0 |
| R61 | None (censored) | 1c1d6c6 (2026-09-04) | 3 | 0 |
| R62 | None (censored) | 1c1d6c6 (2026-09-04) | 2 | 0 |
| R63 | None (censored) | 1c1d6c6 (2026-09-04) | 2 | 0 |
| R64 | None (censored) | 1c1d6c6 (2026-09-04) | 1 | 0 |
| R65 | None (censored) | 1c1d6c6 (2026-09-04) | 1 | 0 |
| R66 | None (censored) | 1c1d6c6 (2026-09-04) | 0 | 0 |

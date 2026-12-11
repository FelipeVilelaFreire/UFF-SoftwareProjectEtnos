# EtNós — Projeto de Software (UFF 2026.1)

## O que é este projeto

Implementação digital do jogo de tabuleiro **EtNós** (versão adaptada do Ethnos).
Objetivo acadêmico: modelar e implementar as regras do jogo com foco em design
orientado a objetos, diagrama de classes e requisitos funcionais.

Repositório: https://github.com/felipevilelafreireuff/Etnos-Projetodesoftware2026.2
Branch principal: `main`

---

## Estrutura completa do projeto

```
Etnos-Projetodesoftware2026.2/
├── backend/
│   ├── python/ethnos/          ← lógica do jogo em Python
│   │   ├── enums.py            ← EstadoJogo, CorReino, NomeTribo, FonteRecrutamento
│   │   ├── habilidade.py       ← ABC Habilidade + HabilidadeNula (Null Object)
│   │   ├── tribo.py            ← Tribo (nome + habilidade + aplicarHabilidade)
│   │   ├── carta.py            ← Carta (id, tribo, cor_reino, eh_dragao)
│   │   ├── ficha_gloria.py     ← FichaGloria (valor, espaco, atribuida)
│   │   ├── marcador_controle.py← MarcadorControle (jogador, reino)
│   │   ├── bando.py            ← Bando (lider, validar, pontuação)
│   │   ├── deck.py             ← Deck (embaralhar, comprar, devolver)
│   │   ├── cartas_visiveis.py  ← CartasVisiveis (mesa de cartas abertas)
│   │   ├── reino.py            ← Reino (cor, fichas, marcadores)
│   │   ├── jogador.py          ← Jogador (mão, marcadores, pontos)
│   │   └── jogo.py             ← Jogo (controlador central; criarPartida é static)
│   └── ts/                     ← TypeScript: espelho do Python + strings dos diagramas
│       ├── diagramas.ts        ← TODAS as strings Mermaid dos diagramas (fonte da verdade)
│       ├── jogo.ts, jogador.ts, bando.ts, carta.ts, deck.ts ...
│       └── fabrica.ts          ← FabricaJogo (só no TS, não existe no Python)
└── frontend/                   ← Next.js 15 App Router
    ├── app/
    │   ├── layout.tsx          ← metadata, ThemeProvider, LocaleProvider, Header
    │   ├── icon.svg            ← favicon: hexágono dourado com "E" (EtNós)
    │   ├── page.tsx            ← rota /
    │   ├── diagramas/          ← rota /diagramas
    │   ├── equipe/             ← rota /equipe
    │   ├── manual/             ← rota /manual
    │   └── jogo/               ← rota /jogo (oculta do nav)
    └── src/
        ├── components/
        │   ├── layout/Header/  ← nav: Início, Diagramas, Manual, Equipe (Jogar removido)
        │   └── features/
        │       ├── Home/       ← página inicial com cards de visão geral
        │       ├── Diagramas/  ← 3 tabs: Classes, Sequência, Comunicação
        │       ├── DiagramaClasses/ ← MermaidViewer (renderiza Mermaid no SVG)
        │       ├── Equipe/     ← página da equipe
        │       ├── Manual/     ← manual completo do jogo (conteúdo hardcoded — é estático)
        │       └── Jogo/       ← UI do jogo (rota oculta do nav)
        ├── constants/
        │   ├── strings/pt-BR.ts← TODAS as strings PT visíveis na UI (fonte da verdade)
        │   ├── strings/en.ts   ← espelho em inglês (deve ter exatamente as mesmas chaves)
        │   └── routes.ts       ← ROUTES.HOME, DIAGRAMAS, MANUAL, EQUIPE, JOGO
        ├── contexts/
        │   ├── ThemeContext.tsx ← tema claro/escuro (salvo em localStorage 'etnos-theme')
        │   └── LocaleContext.tsx← idioma PT/EN via useStrings()
        ├── hooks/
        │   ├── diagramas/useDiagramasScreen.ts ← tab + lang (python|typescript) + mermaid
        │   ├── home/
        │   └── jogo/
        ├── services/
        │   ├── diagramaService.ts  ← getClasses, getJogarBando, getComunicacao,
        │   │                          getCodigoJogarBando (python), getCodigoJogarBandoTs
        │   ├── jogoService.ts
        │   └── api.ts
        └── store/              ← Zustand
```

---

## Backend Python — classes implementadas

| Classe | Arquivo | Principais métodos públicos |
|---|---|---|
| `Jogo` | jogo.py | `configurar_partida`, `iniciar_era`, `processar_bando`, `encerrar_era`, `declarar_vencedor`, `proximo_turno`, `get_reino`, `criar_partida` (static) |
| `Jogador` | jogador.py | `recrutar`, `jogar_bando`, `receber_carta`, `descartar_mao`, `receber_pontos`, `posicionar_marcador`, `mao_cheia`, `contar_marcadores_no_tabuleiro` |
| `Reino` | reino.py | `pode_adicionar_marcador`, `adicionar_marcador`, `calcular_controle`, `proxima_ficha_gloria`, `contar_marcadores`, `contar_marcadores_jogador` |
| `Deck` | deck.py | `embaralhar`, `comprar`, `adicionar_ao_fundo`, `adicionar_ao_topo`, `devolver_cartas`, `esta_vazio`, `tamanho` |
| `Bando` | bando.py | `validar_bando`, `calcular_pontuacao`, `calcular_tamanho`, `get_lider`, `get_cor_lider` |
| `Carta` | carta.py | `get_tribo` |
| `CartasVisiveis` | cartas_visiveis.py | `adicionar`, `adicionar_varias`, `retirar` (usado em jogo.py para recrutar da mesa) |
| `Tribo` | tribo.py | `aplicar_habilidade` |
| `Habilidade` | habilidade.py | ABC `executar` + `HabilidadeNula` (Null Object) |
| `MarcadorControle` | marcador_controle.py | atributos: `jogador`, `reino` |
| `FichaGloria` | ficha_gloria.py | atributos: `valor`, `espaco`, `atribuida` |

Enums ativos: `EstadoJogo`, `CorReino`, `NomeTribo` (TRIBO_1..4 + DRAGAO), `FonteRecrutamento`

---

## Regras de negócio críticas

| Regra | Onde está |
|---|---|
| Mão máxima de 10 cartas | `jogador.py` → `LIMITE_MAO` |
| Bando válido: mesma tribo OU mesma cor | `bando.py` → `validar_bando()` |
| Pontuação: 0/0/3/3/6/6... por tamanho | `bando.py` → `TABELA_PONTUACAO` |
| Marcador só entra se tamanho_bando > marcadores na região | `reino.py` → `pode_adicionar_marcador()` |
| 3º dragão encerra a era | `jogo.py` → `_revelar_dragao()` |
| Quem revelou o dragão começa a próxima era com 2 jogadas | `jogo.py` → `iniciar_era()` |
| Fim de era devolve cartas ao deck (não descarta) | `deck.py` → `devolver_cartas()` |
| Desempate: mais marcadores no tabuleiro | `jogador.py` → `contar_marcadores_no_tabuleiro()` |

---

## Diagramas (backend/ts/diagramas.ts)

Todas as strings Mermaid vivem em `diagramas.ts`. O frontend nunca gera Mermaid — apenas consome via `diagramaService`.

| Export | Tipo Mermaid | Conteúdo |
|---|---|---|
| `DIAGRAMA_CLASSES` | `classDiagram` | Todas as classes + relacionamentos com cardinalidade. Atributos redundantes com setas foram removidos. |
| `DIAGRAMA_SEQUENCIA` | `sequenceDiagram` | Fluxo completo de `jogar_bando`: Jogador → Jogo → Bando → Carta → Tribo → Reino |
| `DIAGRAMA_JOGAR_BANDO` | `sequenceDiagram` | Diagrama de sequência detalhado estilo UML |
| `DIAGRAMA_COMUNICACAO` | `flowchart LR` | Diagrama de comunicação com numeração 1, 1.1, 1.2*, 1.3.x, 1.4. Usa `htmlLabels:true` para `<br/>` nas labels longas. Nós especiais `LoopMao` e `SelfReino` como notas tracejadas. |
| `CODIGO_JOGAR_BANDO` | — | Implementação Python de `jogar_bando` |
| `CODIGO_JOGAR_BANDO_TS` | — | Tradução TypeScript do mesmo código |

### Decisões de design do diagrama de classes
- Atributos que já têm seta de relacionamento NÃO são repetidos dentro da classe
- `MarcadorControle` mantém `+jogador : Jogador` e `+reino : Reino | null` como atributos (não há seta saindo de MarcadorControle para evitar ciclo no layout Dagre)
- `Bando` mantém `+lider : Carta` (referência específica, distinta da coleção `cartas`)
- `criarPartida` NÃO tem `$` (sem sublinhado estático no Mermaid)
- Cardinalidade: `font-size: 18px; font-weight: 700` via CSS `.viewer svg .cardinality`

---

## Frontend — convenções obrigatórias

### Strings / i18n
- **Todo texto visível na UI DEVE vir de `useStrings()`** via `S.namespace.chave`
- Fonte da verdade: `src/constants/strings/pt-BR.ts`
- Espelho obrigatório: `src/constants/strings/en.ts` (mesmas chaves)
- Exceção aceita: `Manual.tsx` — conteúdo longo do jogo (regras), tratado como conteúdo estático, não label de UI
- Nomes de linguagens ("Python", "TypeScript") podem ficar hardcoded (são próprios de ambos os idiomas)

### Temas
- Variáveis CSS em `globals.css`: `--color-surface`, `--color-border`, `--color-text`, `--color-gold`, `--color-parchment`, etc.
- Dark mode via `[data-theme="dark"]` no `<html>`
- Toggle salvo em `localStorage` com chave `'etnos-theme'`

### CSS
- CSS Modules para todos os componentes (sem Tailwind)
- Sem `!important` exceto para sobrescrever SVG do Mermaid

### Navegação (Header)
- Itens ativos: Início, Diagramas, Manual, Equipe
- "Jogar" foi removido do nav (rota `/jogo` existe mas não aparece no menu)
- Mobile: hamburger menu com `menuOpen` state; fecha ao clicar em qualquer item

---

## O que ainda falta implementar

- [ ] Nomes reais das 4 tribos (atualmente `TRIBO_1..4` em `enums.py`)
- [ ] Habilidades concretas de cada tribo (subclasses de `Habilidade`)
- [ ] Testes automatizados
- [ ] `Manual.tsx` ainda não usa `useStrings()` (conteúdo estático do jogo)

---

## Convenções de código

- Python: `snake_case`, type hints em todos os métodos públicos
- TypeScript/TSX: `camelCase`, CSS Modules
- Sem comentários que expliquem o "o quê" — só o "por quê" quando não óbvio
- Referência ao RF correspondente em docstrings onde a regra não é autoexplicativa

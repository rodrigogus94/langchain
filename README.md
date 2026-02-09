# react_agent

Projeto de exemplos com **LangChain** e **LangGraph**: chat com modelos (Google Gemini e Ollama), system messages e histórico de conversa.

## Requisitos

- **Python** ≥ 3.13
- [uv](https://docs.astral.sh/uv/) (gerenciador de ambiente e dependências)

## Configuração

1. Clone o repositório e entre na pasta do projeto.

2. Crie um arquivo `.env` na raiz com sua chave da API Google (para Gemini):

   ```env
   GOOGLE_API_KEY="sua-chave-aqui"
   ```

   Para usar Ollama em vez do Gemini, configure o Ollama localmente; não é necessária chave no `.env`.

3. Instale as dependências com uv:

   ```bash
   uv sync
   ```

## Executando os exemplos

Sempre use o `.env` ao rodar os scripts:

```bash
uv run --env-file=".env" .\src\examples\ex001\main.py
uv run --env-file=".env" .\src\examples\ex002\main.py
```

### O que cada exemplo faz

| Exemplo | Descrição |
|--------|-----------|
| **ex001** | Chat simples: uma pergunta ao modelo (Google Gemini) e exibição da resposta. |
| **ex002** | Chat com **system message** (persona “guia de estudos”), loop de conversa com histórico e saída com "exit", "quit", "bye" ou "q". |

Os scripts usam por padrão `google_genai:gemini-2.5-flash`; no código há comentários para alternar para Ollama.

## Estrutura do projeto

```
src/
└── examples/
    ├── ex001/main.py   # Chat simples
    └── ex002/main.py   # Chat com system message e histórico
```

## Desenvolvimento

- **Lint e formatação:** [Ruff](https://docs.astral.sh/ruff/) (configurado no `pyproject.toml`)
- **Type checking:** [Pyright](https://microsoft.github.io/pyright/)
- **Testes:** [pytest](https://pytest.org/) (`testpaths = ["tests"]`)

## Licença

MIT

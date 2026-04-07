# Multi-Agent System com CrewAI + Modelo Local

Projeto Python com 4 agentes especializados para transformar uma descricao de feature em:

1. Analise tecnica
2. Implementacao de codigo
3. Revisao de qualidade
4. Documentacao final

## Requisitos

- Python 3.11+
- Ollama instalado localmente
- Modelo local baixado no Ollama (ex.: `deepseek-coder:6.7b`)

## Configuracao

1. Instale dependencias:

```bash
pip install -r requirements.txt
```

2. Configure o ambiente local:

```bash
copy .env.example .env
```

Edite `.env` com:

- `LOCAL_MODEL` (nome do modelo no Ollama)
- `OLLAMA_BASE_URL` (padrao: `http://localhost:11434`)
- `LOCAL_TEMPERATURE` (opcional)

3. Baixe e rode o modelo local no Ollama:

```bash
ollama pull deepseek-coder:6.7b
ollama serve
```

## Execucao

Via prompt:

```bash
python main.py
```

Via argumento:

```bash
python main.py --feature "Sua feature aqui"
```

## Outputs

Cada execucao cria um diretorio em `outputs/<timestamp>/` com:

- `resultado_final.txt`
- `01_analise.txt`
- `02_desenvolvimento.txt`
- `03_revisao.txt`
- `04_documentacao.txt`

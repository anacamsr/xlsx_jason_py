
# Conversor Excel → JSON

Este projeto lê planilhas Excel (.xlsx) e gera arquivos JSON estruturados com base no conteúdo da planilha.
O arquivo JSON resultante organiza os dados da planilha em uma hierarquia de grupos e subgrupos.

- Cada chave principal do objeto representa um grupo (exemplo: Netflix, Prime).

- Dentro de cada grupo, existe o campo subGrupo, que contém uma lista de registros.

O script não fixa nomes de colunas; ele apenas organiza os dados da planilha em grupos e listas de registros.


## Instalação

Criar um ambiente virtual.

No terminal, dentro da pasta do projeto:



```bash
python3 -m venv venv
```

Ativar o ambiente:

- macOS/Linux:
```bash
source venv/bin/activate
```

- Windows (PowerShell):
```bash
.\venv\Scripts\Activate.ps1
```

Rodar o conversor
```bash
python convert.py
```

## Stack utilizada


**Back-end:** Python 3.10+pandas


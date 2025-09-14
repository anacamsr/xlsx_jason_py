import pandas as pd
import json

# 1. Ler o Excel
df = pd.read_excel("planilha_aqui.xlsx", sheet_name="Planilha1")

# 2. Selecionar só as colunas relevantes (ajuste conforme o Excel)
colunas = ["Grupo", "Col1", "Col2", "Col3"]
df = df[colunas].dropna(subset=["Grupo", "Col3"])
#  Remover duplicatas no DataFrame
df = df.drop_duplicates(subset=["Grupo", "Col1", "Col2", "Col3"])

# 3. Montar o dicionário estruturado
grupos_dict = {}

for grupo, dados_grupo in df.groupby("Grupo"):
    subGrupo_list = []
    for _, row in dados_grupo.iterrows():
        subGrupo_list.append({
            # "id": int(row["id"]),
            "col1": str(row["Col1"]),
            "col2": str(row["Col2"]),
            "col3": int(row["Col3"])
        })

    grupos_dict[grupo] = {
        "subGrupo": subGrupo_list
    }

# 4. Salvar em JSON
with open("dados_estruturados.json", "w", encoding="utf-8") as f:
    json.dump(grupos_dict, f, ensure_ascii=False, indent=4)

print("✅ JSON salvo em 'dados_estruturados.json'")

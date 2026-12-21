import pandas as pd, requests

# IPCA número-índice (SIDRA, tabela 1737, variável 2266)
url = "https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/p/all"
dados = requests.get(url, timeout=60).json()[1:]   # a 1ª linha é cabeçalho
ipca = pd.DataFrame(dados)[["D3C", "V"]]
ipca.columns = ["periodo", "indice"]
ipca["indice"] = ipca["indice"].astype(float)

# índice de dezembro de cada ano
ipca = ipca[ipca["periodo"].str.endswith("12")].copy()
ipca["ano"] = ipca["periodo"].str[:4].astype(int)
ipca = ipca[(ipca["ano"] >= 2003) & (ipca["ano"] <= 2024)]

# fator para valores de dezembro de 2024
base = ipca.loc[ipca["ano"] == 2024, "indice"].iloc[0]
ipca["fator"] = base / ipca["indice"]
ipca[["ano", "indice", "fator"]].to_csv("indicadores/ipca_fatores.csv", index=False)

# aplica na CFEM
cfem = pd.read_csv("dados_limpos/cfem_municipio_ano_pa144.csv")
cfem = cfem.merge(ipca[["ano", "fator"]], on="ano")
cfem["cfem_minerio_real"] = cfem["cfem_minerio"] * cfem["fator"]
cfem["cfem_outros_real"] = cfem["cfem_outros"] * cfem["fator"]
cfem.to_csv("indicadores/cfem_municipio_ano_pa144_ipca.csv", index=False)
print(ipca[["ano", "fator"]])
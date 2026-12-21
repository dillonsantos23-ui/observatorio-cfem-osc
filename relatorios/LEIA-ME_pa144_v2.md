# Observatório CFEM x OSCs - Pará, 144 municípios (versão 2)

## Arquivos para o Power BI
- dim_municipio_pa144_v2.csv: 144 municípios, com tipo e regiao_integracao (substitui dim_municipio_pa144.csv)
- cfem_municipio_ano_pa144.csv: CFEM por município e ano (2003-2024), minério e outros
- osc_pa144.csv e osc_area_pa144.csv: OSCs ativas e áreas de atuação
- idsc_ods_pa144.csv: IDSC-BR 2026, 17 ODS por município

## Contagens
- 144 municípios: 26 mineradores e 118 não mineradores
- 143 municípios com OSCs na base; 15.915 OSCs

## Regra de classificação
- Minerador: soma da CFEM de minério (22 substâncias), de 2003 a 2024, acima de R$ 100 mil.
- Não minerador: os demais. Não significa CFEM zero.
- A coluna tipo substitui a antiga coluna grupo (Foco/Comparação).

## Método
- CFEM: valor recolhido (ANM), nominal, ainda sem correção pelo IPCA.
- População: IBGE, Censo 2022.
- OSCs por 10 mil: OSCs ativas / população x 10.000.
- IDSC: portal do Instituto Cidades Sustentáveis; ranking do Pará calculado pelo ranking nacional.
- Regiões de Integração: página "Estatística Municipal" da FAPESPA (seção 2024), consultada em 14/12/2026.
  https://www.fapespa.pa.gov.br/estatistica-municipal/

## Limitações
- Mojuí dos Campos não aparece na base de OSCs: os campos ficam em branco, não zero.
- Para os não mineradores, osc_pa144.csv não tem razão social, endereço nem data de fundação
  (também faltam nome fantasia e natureza jurídica).

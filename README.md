# Análise de desempenho de vendas

Do arquivo de vendas ao painel: limpeza, conferência dos totais e gráficos para responder o que vende mais, onde e quando.

![Painel com total vendido, vendas por categoria, por cidade e por mês](docs/painel.png)

> Os dados são **fictícios**, gerados por `data/raw/gerar_dados.py`. São 10.000 vendas entre agosto de 2022 e agosto de 2025.

## O que os dados mostram

- **Total:** R$ 12.761.422,50, com média de R$ 1.276,14 por venda.
- **Categorias:** Decoração (R$ 2,71 milhões) e Ferramentas (R$ 2,70 milhões) lideram. Roupas fica por último, com R$ 2,41 milhões.
- **Cidades:** a diferença entre a primeira (Salvador) e a última (Porto Alegre) é de cerca de 5%.
- **Meses:** as vendas variam entre R$ 276 mil e R$ 409 mil, em torno de uma média de R$ 354 mil. Não há sazonalidade clara, o que é esperado em dados sorteados.

## Tecnologias

Python, Pandas, Matplotlib, Seaborn, Jupyter e Power BI.

## Como rodar

```bash
git clone https://github.com/Cor4l92/analise-desempenho-vendas-bi.git
cd analise-desempenho-vendas-bi
pip install -r requirements.txt
python gerar_graficos.py
```

O script confere se cada total é igual a preço vezes quantidade, mostra os números no terminal e gera a imagem acima.

## Arquivos

| Caminho | Conteúdo |
| --- | --- |
| `gerar_graficos.py` | Conferência dos dados e painel em imagem |
| `notebook/analise_vendas.ipynb` | Análise exploratória passo a passo |
| `data/raw/` | Dados e script que os gera |
| `dashboard/PLANILHATESTE.pbix` | Primeira versão no Power BI. A leitura das casas decimais precisa ser corrigida, por isso use os números deste README |

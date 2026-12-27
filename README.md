# Python quant analytics

Funções em Python para análise quantitativa do mercado brasileiro: risco de mercado, opções, carteiras e análise fundamentalista, com dados públicos da B3, CVM, Banco Central e Yahoo Finance.

## Módulos

| Arquivo | Conteúdo |
|---|---|
| `marketrisk.py` | VaR histórico e paramétrico (ativo e carteira), volatilidade EWMA, backtesting de VaR por contagem de violações, beta e simulação de carteiras (fronteira de Markowitz por Sharpe) |
| `opcoes.py` | Black-Scholes-Merton (call e put), volatilidade implícita e cadeia de opções listadas |
| `portfolio.py` | Exposição net/gross, long/short e pesos, inclusive por setor da B3 |
| `analise_fundamentalista.py` | Contas e indicadores (margens, ROE, liquidez, NCG, endividamento) a partir dos ITR/DFP da CVM |
| `market_features.py` | Monta uma base de variáveis fundamentalistas, Selic e retorno futuro por empresa |
| `b3apis.py` | Cadastro de empresas, setores, proventos, volatilidade e curva de DI futuro na B3 |
| `cvm.py` | Download dos demonstrativos padronizados da CVM |
| `bcb.py` | Série histórica da Selic (SGS do Banco Central) |
| `serie_historica.py` | Preços históricos via `yfinance` e retorno em janelas |

## Exemplo

```python
import numpy as np
import marketrisk as mr

retornos = np.random.default_rng(0).normal(0.0005, 0.01, size=(3, 500))  # 3 ativos, 500 dias
volumes = [1_000_000, 2_000_000, 500_000]

mr.var_parametrico_portfolio(retornos, volumes, nc=0.99, dias=1)
mr.var_parametrico_portfolio(retornos, volumes, nc=0.99, dias=1, ewma=True)
mr.backtesting(retornos, volumes, nc=0.99, periodo=250, dias=1)
```

```python
from opcoes import bsm_call, vol_implicita_call

preco = bsm_call(S=30, K=32, r=0.11, sigma=0.35, T=0.25)
vol_implicita_call(P=preco, S=30, K=32, r=0.11, T=0.25)   # ~0.35
```

## Instalação

```bash
pip install -r requirements.txt
```

## Testes

```bash
pip install pytest
pytest
```

## Observação

O módulo de análise fundamentalista evoluiu para um pacote próprio e documentado: [analise_fundamentalista](https://github.com/Fabiocke/analise_fundamentalista).

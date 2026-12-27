import numpy as np
import pytest

import marketrisk as mr


@pytest.fixture
def retornos():
    rng = np.random.default_rng(42)
    return rng.normal(0.0005, 0.01, size=(3, 500))


def test_var_parametrico_e_perda(retornos):
    var = mr.var_parametrico_portfolio(retornos, [100, 200, 300], nc=0.99, dias=1)
    assert var < 0


def test_ewma_pondera_mais_o_recente():
    serie = np.r_[np.full(99, 0.001), 0.05]
    assert mr.vol_ewma(serie) > serie.std()


def test_backtesting_viola_perto_do_esperado(retornos):
    res = mr.backtesting(retornos, [100, 200, 300], nc=0.95, periodo=250, dias=1)
    assert res["amostra"] == 500 - 250 - 1
    assert 0 <= res["pct_violacoes"] <= 0.15


def test_markowitz_ordena_por_sharpe(retornos):
    df = mr.markovits(retornos, rf=0.0, qtd=20)
    assert len(df) == 20
    assert df["sharpe_ratio"].is_monotonic_decreasing


def test_beta_de_si_mesmo_e_um(retornos):
    assert mr.beta(retornos[0], retornos[0]) == pytest.approx(1.0)

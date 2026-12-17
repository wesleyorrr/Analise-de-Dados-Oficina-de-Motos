import pandas as pd
from src.limpeza import limpar, validar

def test_remove_duplicatas_nulos_e_negativos():
    df = pd.DataFrame({
        "id_atendimento": ["A1", "A1", "A2", "A3"],
        "data":  pd.to_datetime(["2024-01-01", "2024-01-01", None, "2024-02-01"]),
        "servico": ["Óleo", "Óleo", "Freio", "Pneu"],
        "valor":   [100, 100, 200, -50],
        "custo":   [40, 40, 80, 20],
    })
    out = limpar(df)
    assert len(out) == 1
    assert out.iloc[0]["id_atendimento"] == "A1"
    assert "lucro" in out.columns
    assert out["lucro"].iloc[0] == 60.0

def test_validar_conta_corretamente():
    df = pd.DataFrame({
        "id_atendimento": ["A1", "A1"],
        "data":  pd.to_datetime(["2024-01-01", "2024-01-01"]),
        "servico": ["X", "X"], "valor": [10, 10], "custo": [5, 5],
    })
    v = validar(df)
    assert v["duplicatas_id"] == 1
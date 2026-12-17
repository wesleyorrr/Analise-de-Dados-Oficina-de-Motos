import pandas as pd
from src.limpeza import limpar, validar

def _df():
    return pd.DataFrame({
        "atendimento_id":    ["A1", "A1", "A2", "A3", "A4"],
        "data_atendimento":  pd.to_datetime(
            ["2024-01-01", "2024-01-01", None, "2024-02-01", "2024-02-02"]),
        "cliente_id":        ["C1", "C1", "C2", "C3", "C1"],
        "cliente_nome":      ["Ana", "Ana", "Bia", "Caio", "Ana"],
        "servico":           ["Óleo", "Óleo", "Freio", "Pneu", "Óleo"],
        "custo_total_R$":    [40, 40, 80, 20, 50],
        "valor_cobrado_R$":  [100, 100, 200, 150, 100],
        "lucro_bruto_R$":    [60, 60, 120, 130, 50],
        "status_atendimento": ["Concluído", "Concluído", "Concluído",
                               "Cancelado", "Concluído"],
    })

def test_remove_duplicata_nulo_e_cancelado():
    out = limpar(_df())
    # sobra: A1 (dedupe), A4 (A2 tem data nula, A3 cancelado)
    assert set(out["atendimento_id"]) == {"A1", "A4"}
    assert "margem_%" in out.columns

def test_validar_conta_cancelados():
    v = validar(_df())
    assert v["duplicatas_id"] == 1
    assert v["cancelados"] == 1
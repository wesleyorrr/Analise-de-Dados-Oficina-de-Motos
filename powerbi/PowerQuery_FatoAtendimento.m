let
    Fonte = Csv.Document(
        File.Contents("C:\\CAMINHO\\Projeto_PowerBI_Oficina\\FatoAtendimento.csv"),
        [Delimiter=";", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Cabecalhos = Table.PromoteHeaders(Fonte, [PromoteAllScalars=true]),
    Tipos = Table.TransformColumnTypes(Cabecalhos, {
        {"AtendimentoID", type text}, {"DataKey", Int64.Type},
        {"ClienteID", type text}, {"MotoPlaca", type text},
        {"Servico", type text}, {"Mecanico", type text},
        {"FormaPagamento", type text}, {"StatusAtendimento", type text},
        {"CustoPecas", Currency.Type}, {"CustoMaoObra", Currency.Type},
        {"CustoTotal", Currency.Type}, {"ValorCobrado", Currency.Type},
        {"LucroBruto", Currency.Type}
    }, "pt-BR")
in
    Tipos

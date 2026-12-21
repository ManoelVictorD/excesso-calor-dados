from datetime import date
from pathlib import Path

import pytest

from excesso_calor_dados.validate import frescor_vencido, validar_manifesto, validar_recortes

RAIZ = Path(__file__).resolve().parents[1]


def test_recortes_reais_validos():
    linhas = validar_recortes(RAIZ / "data" / "raw" / "recortes.csv")
    publicados = {l["recorte"]: l["valor"] for l in linhas if l["status"] == "publicado"}
    assert publicados == {"municipios_calor_severo_extremo": "446",
                          "municipios_alerta_vermelho": "147"}


def test_ausencia_nunca_vira_numero():
    linhas = validar_recortes(RAIZ / "data" / "raw" / "recortes.csv")
    for linha in linhas:
        if linha["status"] != "publicado":
            assert linha["valor"] == ""


def _csv(tmp_path, conteudo):
    caminho = tmp_path / "recortes.csv"
    caminho.write_text(conteudo, encoding="utf-8")
    return caminho


CAB = "recorte,descricao,valor,unidade,status,fonte,data_fonte,observacao\n"


@pytest.mark.parametrize("linha", [
    "a,x,1,m,publicado,,2026-12-14,obs\n",
    "a,x,,m,publicado,Fonte,2026-12-14,obs\n",
    "a,x,0,m,nao_publicado,Fonte,2026-12-14,obs\n",
    "a,x,1,m,inventado,Fonte,2026-12-14,obs\n",
    "a,x,1,m,publicado,Fonte,14/12/2026,obs\n",
    "a,x,-3,m,publicado,Fonte,2026-12-14,obs\n",
])
def test_recorte_invalido(tmp_path, linha):
    with pytest.raises(ValueError):
        validar_recortes(_csv(tmp_path, CAB + linha))


def test_recorte_duplicado(tmp_path):
    linha = "a,x,1,m,publicado,Fonte,2026-12-14,obs\n"
    with pytest.raises(ValueError):
        validar_recortes(_csv(tmp_path, CAB + linha + linha))


def test_manifesto_real():
    manifesto = validar_manifesto(RAIZ / "data" / "raw" / "manifest.json")
    assert manifesto["semente_demonstracao"] == 20261221
    assert len(manifesto["fontes"]) == 2


def test_frescor():
    assert not frescor_vencido("2027-01-15", date(2026, 12, 21))
    assert frescor_vencido("2027-01-15", date(2027, 1, 16))

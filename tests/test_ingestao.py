import pytest

from excesso_calor_dados.demo import gerar_municipios_demo
from excesso_calor_dados.ingestao import ler_municipios, ranquear

CAB = "codigo_ibge,municipio,uf,populacao,idosos_60_mais,criancas_0_4,nivel_calor,alerta\n"
LINHA = "3106200,Exemplo,MG,100000,20000,6000,extremo,vermelho\n"


def _arquivo(tmp_path, conteudo):
    caminho = tmp_path / "municipios.csv"
    caminho.write_text(conteudo, encoding="utf-8")
    return caminho


def test_ingestao_real(tmp_path):
    municipios = ler_municipios(_arquivo(tmp_path, CAB + LINHA))
    assert municipios[0]["origem"] == "microdado_publicado"
    ranking = ranquear(municipios)
    assert ranking[0]["posicao"] == 1 and ranking[0]["pessoas_vulneraveis"] == 26_000


def test_ingestao_ponto_e_virgula_e_milhar(tmp_path):
    conteudo = CAB.replace(",", ";") + "3106200;Exemplo;MG;100.000;20.000;6.000;severo;laranja\n"
    assert ler_municipios(_arquivo(tmp_path, conteudo))[0]["populacao"] == 100_000


@pytest.mark.parametrize("linha", [
    "123,Exemplo,MG,1000,100,50,extremo,vermelho\n",
    "3106200,Exemplo,XX,1000,100,50,extremo,vermelho\n",
    "3106200,Exemplo,MG,1000,900,200,extremo,vermelho\n",
    "3106200,Exemplo,MG,1000,100,50,inferno,vermelho\n",
    "3106200,Exemplo,MG,abc,100,50,extremo,vermelho\n",
])
def test_ingestao_invalida(tmp_path, linha):
    with pytest.raises(ValueError):
        ler_municipios(_arquivo(tmp_path, CAB + linha))


def test_coluna_ausente_e_duplicado(tmp_path):
    with pytest.raises(ValueError):
        ler_municipios(_arquivo(tmp_path, "codigo_ibge,municipio\n3106200,X\n"))
    with pytest.raises(ValueError):
        ler_municipios(_arquivo(tmp_path, CAB + LINHA + LINHA))


def test_demo_deterministica_e_rotulada():
    a = gerar_municipios_demo(20261221)
    b = gerar_municipios_demo(20261221)
    assert a == b and len(a) == 60
    assert all(m["origem"] == "demonstracao_sintetica" for m in a)
    assert all(m["codigo"].startswith("DEMO-") for m in a)


def test_demo_quantidade_invalida():
    with pytest.raises(ValueError):
        gerar_municipios_demo(1, 0)


def test_ranking_ordenado():
    ranking = ranquear(gerar_municipios_demo(20261221))
    indices = [m["indice_exposicao"] for m in ranking]
    assert indices == sorted(indices, reverse=True)
    assert [m["posicao"] for m in ranking] == list(range(1, 61))


@pytest.mark.parametrize("nome", ["<script>alert(1)</script>", "=cmd|calc", "+2+2", "@SUM(A1)", ""])
def test_ingestao_municipio_hostil_reprova(tmp_path, nome):
    # AUD-06 21/12/2026: nome vira HTML (escape) e CSV (planilha);
    # formula/script na ingestao reprova o arquivo inteiro.
    linha = f"3106200,{nome},MG,1000,100,50,extremo,vermelho\n"
    with pytest.raises(ValueError):
        ler_municipios(_arquivo(tmp_path, CAB + linha))


def test_ingestao_linha_curta_reprova_com_valueerror(tmp_path):
    with pytest.raises(ValueError):
        ler_municipios(_arquivo(tmp_path, CAB + "3106200,Exemplo,MG\n"))

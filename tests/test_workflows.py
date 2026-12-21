import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_actions_fixadas_por_sha_e_timeout():
    for workflow in (RAIZ / ".github" / "workflows").glob("*.yml"):
        texto = workflow.read_text(encoding="utf-8")
        for uso in re.findall(r"uses:\s*(\S+)", texto):
            assert re.search(r"@[0-9a-f]{40}$", uso), (workflow.name, uso)
        assert "timeout-minutes" in texto, workflow.name
        if "actions/checkout" in texto:
            assert "persist-credentials: false" in texto


def test_gitleaks_nao_anulado():
    config = (RAIZ / ".gitleaks.toml").read_text(encoding="utf-8")
    assert "useDefault = true" in config

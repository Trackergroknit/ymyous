# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import pytest
from cli_launchers import uncapped
from launchers import PlainLauncher


@pytest.fixture(autouse=True)
def launcher(monkeypatch: pytest.MonkeyPatch) -> PlainLauncher:
    return uncapped(monkeypatch)

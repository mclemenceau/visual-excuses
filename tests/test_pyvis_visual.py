from unittest.mock import Mock

import pytest

from visual_excuses.excuse import Excuse


def test_graph_does_not_create_a_lib_directory(tmp_path, monkeypatch):
    pytest.importorskip("pyvis")
    from visual_excuses.pyvis_visual import visual_pyvis_excuses

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("webbrowser.open", Mock())
    teams = Mock()
    teams.default_team.return_value = None
    excuse = Excuse("example-package", "main", "1", "2", [])

    visual_pyvis_excuses([excuse], teams)

    html = (tmp_path / "excuses.html").read_text()
    assert "example-package" in html
    assert not (tmp_path / "lib").exists()
    assert 'src="lib/' not in html
    assert 'href="lib/' not in html

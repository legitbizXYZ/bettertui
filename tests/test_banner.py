import pytest

from bettertui import banner
from bettertui.app import build_parser
from bettertui.recipes import CATALOG


def test_help_is_branded_plain_and_fits(capsys):
    with pytest.raises(SystemExit):
        build_parser().parse_args(["--help"])
    out = capsys.readouterr().out
    assert "\x1b[" not in out  # captured stdout is not a TTY
    assert banner.BRAND_URL in out and banner.BRAND_PLUG in out
    assert f"{len(CATALOG)} guided wizards" in out
    for flag in ("--host", "--port", "--user", "--password", "--https", "--poll", "--stream"):
        assert flag in out
    assert max(len(line) for line in out.splitlines()) <= 80


def test_every_tip_fits():
    assert all(len(" tip › " + t) <= 80 for t in banner.FIELD_TIPS)


def test_textual_flag_is_accepted():
    assert build_parser().parse_args(["-T"]).textual is True


def test_color_only_on_a_tty(monkeypatch):
    class TTY:
        def isatty(self):
            return True

    monkeypatch.delenv("NO_COLOR", raising=False)
    monkeypatch.setenv("TERM", "xterm-256color")
    assert banner.color_enabled(TTY())
    monkeypatch.setenv("NO_COLOR", "1")
    assert not banner.color_enabled(TTY())
    assert "\x1b[" in banner.render_help(color=True)

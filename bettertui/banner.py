"""bettertui's --help: a parody of ettercap's, in the legit{biz} house style.

ettercap prints a bold "name version copyright" line, a Usage line, a TARGET
note and "... options:" sections. This keeps that shape, lists bettertui's real
flags and keys, and slips the legit{biz} site into the TARGET note.

Research Noir palette (shared with doxxx, govint, lockbox and amass-wizard).
Plain text when piped, when NO_COLOR is set, or when TERM is dumb. Kept free
of textual imports so --help works even before the TUI's dependencies load.
"""

from __future__ import annotations

import argparse
import os
import random
import sys
from typing import IO

from . import __version__
from .recipes import CATALOG

EMERALD = "16;185;129"
FG = "228;228;231"     # zinc-200
MUTED = "161;161;170"  # zinc-400
DIM = "113;113;122"    # zinc-500

BRAND_TAG = "legit{biz} —research"
BRAND_URL = "research.legitbiz.xyz"
BRAND_PLUG = "we find it before they do."

# One is shown per help screen. Keep each accurate for the current release.
FIELD_TIPS = (
    "select a host, then press a: arp.spoof targets only that host.",
    "w opens the wizards, each tagged safe or intrusive before you confirm.",
    "--stream swaps polling for live events. needs bettercaptui[stream].",
    "/ takes any raw bettercap command, e.g. net.show or help arp.spoof.",
)

FLAG_W = 28  # ettercap's flag column width


def color_enabled(stream: IO[str]) -> bool:
    if "NO_COLOR" in os.environ or os.environ.get("TERM") == "dumb":
        return False
    return hasattr(stream, "isatty") and stream.isatty()


def render_help(color: bool) -> str:
    def c(rgb: str, s: str, bold: bool = False) -> str:
        if not color:
            return s
        return f"\x1b[{'1;' if bold else ''}38;2;{rgb}m{s}\x1b[0m"

    def section(title: str) -> str:
        return "\n" + c(FG, title, bold=True)

    def opt(flag: str, desc: str) -> str:
        return "  " + c(EMERALD, flag.ljust(FLAG_W), bold=True) + c(MUTED, desc)

    wizards = len(CATALOG)
    lines = [
        "",
        c(EMERALD, f"bettertui {__version__}", bold=True)
        + c(MUTED, f" copyright 2026 {BRAND_TAG}"),
        "",
        "",
        c(FG, "Usage: ") + c(EMERALD, "bettertui", bold=True) + c(FG, " [OPTIONS]"),
        "",
        c(MUTED, "TARGET is your bettercap (see ")
        + c(EMERALD, BRAND_URL)
        + c(MUTED, " for further detail)"),
        section("Connection options:"),
        opt("    --host <HOST>", "bettercap REST host (default 127.0.0.1)"),
        opt("    --port <PORT>", "bettercap REST port (default 8081)"),
        opt("-u, --user <USER>", "api.rest username (default user)"),
        opt("-p, --password <PASS>", "api.rest password (default pass)"),
        opt("    --https", "talk to api.rest over https"),
        section("Sniffing and Attack options:"),
        opt("s", "net.probe on/off"),
        opt("n", "net.sniff on/off"),
        opt("a", "arp.spoof the selected host"),
        opt("k", "arp.spoof off"),
        opt("w", f"{wizards} guided wizards ({CATALOG[0].name}, ...)"),
        section("User Interface Type:"),
        opt("-T, --textual", "use the only GUI that matters"),
        opt("    --poll <SECONDS>", "refresh interval (default 2)"),
        opt("    --stream", "stream events over WebSocket instead"),
        section("Logging options:"),
        opt("c", "clear the log (that's it. we don't keep one.)"),
        section("Visualization options:"),
        opt("enter", "host detail"),
        opt("/", "any bettercap command, raw"),
        opt("r, q", "refresh, quit"),
        section("General options:"),
        opt("-h, --help", "this help screen"),
        "",
        " " + c(EMERALD, "┃ ") + c(FG, BRAND_TAG, bold=True) + "   " + c(EMERALD, BRAND_URL),
        " " + c(EMERALD, "┃ ") + c(MUTED, BRAND_PLUG),
        " " + c(EMERALD, "tip › ", bold=True) + c(DIM, random.choice(FIELD_TIPS)),
        "",
    ]
    return "\n".join(lines) + "\n"


class BrandedParser(argparse.ArgumentParser):
    """ArgumentParser whose --help is the ettercap parody above."""

    def format_help(self) -> str:
        return render_help(color=False)

    def print_help(self, file: IO[str] | None = None) -> None:
        out = file or sys.stdout
        out.write(render_help(color_enabled(out)))

# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld (byte-gleich in den fünf SC-Tools)
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       15.12.2026
# Geändert:       15.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Zeigt „Was ist neu?“ in der englischen Ansicht auf Englisch. Die gemeinsame
#   Kopfzeile (kopfzeile.py) kennt nur ein deutsches Changelog; dieses Modul
#   backt CHANGELOG.en.md daneben ein und legt beim Klick auf den Knopf den Text
#   der Seitensprache bereit. Nennen die beiden Dateien nicht dieselben
#   Versionen, bricht der Bau ab. Die Datei liegt byte-gleich in allen fünf
#   Werkzeug-Repos (md5 vergleichen); das SC Cockpit hat eine eigene Fassung.
# =============================================================================
"""English "What's new?": bakes CHANGELOG.en.md into the page and picks the text by page language."""
from __future__ import annotations

import re
from pathlib import Path

import kopfzeile as kz

#: Version headings of a changelog ("## [1.2.3] – date").
RELEASE = re.compile(r"^## \[([^\]]+)\] – (\S+)", re.M)
#: The header kit's GitHub link to the German changelog.
LINK = re.compile(r'<a (href="[^"]*/CHANGELOG)\.md"([^>]*)>.*?</a>')
#: The header kit's note for English readers, no longer true here.
NOTE = '<p class="fh-ennote fh-en">The changelog is kept in German only.</p>'

#: Runs before the header kit's own click handler (capture) and puts the text of the page language into #fhClMd.
PICK_JS = """
// "What's new?": the header kit renders #fhClMd; put the changelog of the page language there first.
(()=>{let de=null; document.addEventListener('click',e=>{if(!e.target.closest('#fhNews')) return;
  const md=document.getElementById('fhClMd'), en=document.getElementById('fhClMdEn'), root=document.documentElement;
  if(!md||!en) return; if(de===null) de=md.textContent;
  md.textContent=(root.getAttribute('data-lang')||root.getAttribute('lang'))==='en'?en.textContent:de;},true);})();
"""


def whats_new(tool: str, version: str, folder: Path) -> str:
    """Build the "What's new?" dialog with both changelogs, plus the manual texts.

    Args:
        tool: Key of the tool in the header kit.
        version: Version shown in the dialog title.
        folder: Folder with ``CHANGELOG.md``, ``CHANGELOG.en.md``, ``ANLEITUNG.md`` and ``MANUAL.md``.

    Returns:
        HTML for the ``<!--FH_DIALOG-->`` placeholder.

    Raises:
        ValueError: If the two changelogs do not list the same releases, or the header kit's HTML changed.
    """
    de, en = (RELEASE.findall((folder / f).read_text(encoding="utf-8")) for f in ("CHANGELOG.md", "CHANGELOG.en.md"))
    if de != en:
        raise ValueError(f"CHANGELOG.md und CHANGELOG.en.md nennen nicht dieselben Versionen: {sorted(set(de) ^ set(en))}")
    dialog = kz.dialog_html(tool, version)
    if dialog.count(NOTE) != 1 or len(LINK.findall(dialog)) != 1:
        raise ValueError("Der „Was ist neu?“-Dialog in kopfzeile.py hat sich geändert; changelog_en.py anpassen")
    dialog = LINK.sub(r'<a class="fh-de" \1.md"\2>Vollständiges Changelog auf GitHub ↗</a>'
                      r'<a class="fh-en" \1.en.md"\2>Full changelog on GitHub ↗</a>', dialog.replace(NOTE, ""))
    return (dialog + "\n" + kz.changelog_script(folder / "CHANGELOG.md")
            + f'\n<script id="fhClMdEn" type="application/json">{kz.changelog_json(folder / "CHANGELOG.en.md")}</script>'
            + f"\n<script>{PICK_JS}</script>")

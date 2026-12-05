"""What goes in each tray: the specifications and notes of labels, for the
"Inhoud per bakje" window and its PDF/print version.

Kept free of Qt so it can be tested on its own.  Notes are turned into
items: a text line, optionally with the web address that follows it (shown as
a ↗ link instead of the long address), or a heading (a line ending in ":").
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import timedelta

from etiknivo.model import Label
from etiknivo.storage.print_history import PrintRecord

URL = re.compile(r"https?://\S+")
#: print history records further apart than this belong to different sessions
SESSION_GAP = timedelta(minutes=15)


@dataclass(frozen=True)
class NoteItem:
    text: str
    url: str = ""
    heading: bool = False


def note_items(notes: str) -> list[NoteItem]:
    """The notes as items.  A web address on its own line belongs to the
    text line (or heading) above it; one inside a line stays with that line; an address
    with no text above it becomes an item of its own."""
    items: list[NoteItem] = []
    attachable = False  # whether the last item may still take an address
    for raw in notes.splitlines():
        line = raw.strip()
        if not line:
            attachable = False
            continue
        found = URL.search(line)
        rest = URL.sub("", line).strip(" -–—:") if found else line
        if found and not rest:
            if attachable:
                items[-1] = NoteItem(items[-1].text, found.group(0))
                attachable = False
            else:
                items.append(NoteItem("", found.group(0)))
            continue
        if found:
            items.append(NoteItem(URL.sub("", line).strip(), found.group(0)))
            attachable = False
        elif line.endswith(":"):
            # a heading, unless an address follows ("zie de volgende link:")
            items.append(NoteItem(line, heading=True))
            attachable = True
        else:
            items.append(NoteItem(line))
            attachable = True
    return items


def has_contents(lbl: Label) -> bool:
    return bool(lbl.specs) or bool(lbl.notes.strip())


def matches(lbl: Label, needle: str) -> bool:
    """Search in tray, name, category, label text, specifications and notes."""
    if not needle:
        return True
    hay = " ".join([lbl.name, lbl.tray_id, lbl.category,
                    *(lbl.display_text(ln) for _, ln in lbl.visible_lines()),
                    *lbl.specs.keys(), *lbl.specs.values(), lbl.notes]).casefold()
    return all(part in hay for part in needle.casefold().split())


def last_printed_ids(records: Sequence[PrintRecord]) -> list[str]:
    """Label ids of the most recent print session in the history, in print
    order and each once.  A session ends where two prints are more than
    :data:`SESSION_GAP` apart."""
    if not records:
        return []
    session = [records[-1]]
    for rec in reversed(records[:-1]):
        try:
            if session[-1].when - rec.when > SESSION_GAP:
                break
        except ValueError:
            break
        session.append(rec)
    return unique(r.label_id for r in reversed(session))


def unique(ids: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    return [i for i in ids if not (i in seen or seen.add(i))]

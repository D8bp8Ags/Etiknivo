"""Contents per tray: note parsing, the last print session and the window."""

from __future__ import annotations

from datetime import datetime, timedelta

from etiknivo import contents
from etiknivo.gui.contents_window import SCOPE_ALL, SCOPE_LAST, SCOPE_SELECTION, contents_html
from etiknivo.model import make_label
from etiknivo.storage.print_history import PrintRecord
from tests.test_gui import connect, window  # noqa: F401 - fixture


def test_notes_become_items_with_links() -> None:
    notes = ("Accessoire: knoppen (SKU 006525), zie ook de volgende link:\n"
             "https://example.com/knop\n\n"
             "Productlinks (niet op het etiket):\n"
             "Schuifpotmeter 10 kΩ — SKU 000873\n"
             "https://example.com/a\n"
             "Losse regel https://example.com/b\n"
             "https://example.com/c\n")
    items = contents.note_items(notes)
    assert items == [
        contents.NoteItem("Accessoire: knoppen (SKU 006525), zie ook de volgende link:",
                          "https://example.com/knop"),
        contents.NoteItem("Productlinks (niet op het etiket):", heading=True),
        contents.NoteItem("Schuifpotmeter 10 kΩ — SKU 000873", "https://example.com/a"),
        contents.NoteItem("Losse regel", "https://example.com/b"),
        contents.NoteItem("", "https://example.com/c"),
    ]


def test_card_html_shows_specs_notes_and_escapes() -> None:
    lbl = make_label("A1", "Audio", "Jack")
    lbl.specs = {"SKU's": "000123 <b>"}
    lbl.notes = "Jack 3,5 mm\nhttps://example.com/jack"
    text = contents_html(lbl, "#777", "#00f")
    assert "000123 &lt;b&gt;" in text and "Jack 3,5 mm" in text
    assert "href='https://example.com/jack'" in text and "↗" in text
    assert "Geen specificaties" in contents_html(make_label("A2", "Audio", "Leeg"), "#777", "#00f")


def test_search_finds_specs_and_notes() -> None:
    lbl = make_label("B1", "Weerstand", "1k")
    lbl.specs = {"SKU": "000299"}
    lbl.notes = "Weerstandenset van TinyTronics"
    assert contents.matches(lbl, "000299") and contents.matches(lbl, "tinytronics b1")
    assert not contents.matches(lbl, "condensator")


def test_last_print_session_from_history() -> None:
    t0 = datetime(2026, 12, 5, 18, 0)

    def rec(minutes: int, lid: str) -> PrintRecord:
        return PrintRecord((t0 + timedelta(minutes=minutes)).isoformat(), lid, lid, 1, 1)

    records = [rec(0, "old"), rec(60, "a"), rec(62, "b"), rec(63, "a"), rec(70, "c")]
    assert contents.last_printed_ids(records) == ["a", "b", "c"]
    assert contents.last_printed_ids([]) == []


def test_window_scopes_search_and_open(qtbot, window, tmp_path) -> None:  # noqa: ANN001, F811
    labels = window.library.labels
    labels[0].notes = "Onderdeel X\nhttps://example.com/x"
    window.library_panel.select_ids([labels[0].id, labels[1].id])
    window.show_contents()
    w = window._contents_window
    assert w is not None and w.isVisible()
    assert w.scope.currentIndex() == SCOPE_SELECTION  # nothing printed yet
    assert len(w.board.cards) == 2 and w.count.text() == "2 bakjes"
    assert not w.scope.model().item(SCOPE_LAST).isEnabled()

    w.scope.setCurrentIndex(SCOPE_ALL)
    assert len(w.board.cards) == len(labels)
    w.search.setText("Onderdeel X")
    assert [c.label_id for c in w.board.cards] == [labels[0].id]

    # a click opens the label; the cards stay as they are
    with qtbot.waitSignal(w.labelActivated):
        w.board.cards[0].clicked.emit(labels[0].id)
    assert window.current.id == labels[0].id and len(w.board.cards) == 1

    out = tmp_path / "inhoud.pdf"
    assert w.export_pdf(str(out)) == str(out)
    assert out.read_bytes().startswith(b"%PDF")
    w.close()


def test_printing_switches_to_printed_last(qtbot, window) -> None:  # noqa: ANN001, F811
    connect(qtbot, window)
    window.show_contents()
    w = window._contents_window
    window.print_current()
    assert w.scope.currentIndex() == SCOPE_LAST
    assert [c.label_id for c in w.board.cards] == [window.current.id]
    w.close()


def test_toolbar_and_menu_open_contents(window) -> None:  # noqa: ANN001, F811
    assert window.act_contents in window.toolbar.actions()
    window.act_contents.trigger()
    assert window._contents_window is not None and window._contents_window.isVisible()
    window._contents_window.close()


def test_slider_resizes_cards_without_making_them_anew(qtbot, window) -> None:  # noqa: ANN001, F811
    window.show_contents()
    w = window._contents_window
    w.resize(1200, 700)
    w.scope.setCurrentIndex(SCOPE_ALL)
    cards = list(w.board.cards)
    w.zoom.setValue(300)
    qtbot.waitUntil(lambda: w.board.card_width == 300, timeout=2000)
    assert w.board.cards == cards and all(c.width() == 300 for c in cards)
    w.close()

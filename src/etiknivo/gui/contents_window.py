"""Contents per tray: one card per label with what goes in that tray.

Each card shows the tray ID large, the label as it prints, the name, the
specifications and the notes (web addresses shortened to a ↗ link).  Cards
are grouped by category like the label overview.  The window can show the
labels printed last, the selection, the current category or everything, and
can be printed or saved as PDF to take along to the drawers.
"""

from __future__ import annotations

import html
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

from PySide6.QtCore import QMarginsF, QSize, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import (
    QImage,
    QMouseEvent,
    QPageLayout,
    QPageSize,
    QPdfWriter,
    QPixmap,
    QTextDocument,
)
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFileDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from etiknivo import APP_NAME, contents
from etiknivo.gui import theme
from etiknivo.gui.qt_util import pil_to_qimage, remember_size, ui_state
from etiknivo.i18n import format_date, tr
from etiknivo.model import Label
from etiknivo.rendering import overview
from etiknivo.rendering.engine import RenderEngine

CARD_RANGE = (260, 520)  # card width in screen pixels
DEFAULT_CARD = 360
GAP_PX = 14

SCOPE_LAST, SCOPE_SELECTION, SCOPE_CATEGORY, SCOPE_ALL = range(4)


@dataclass
class Sources:
    """Where the window gets its labels from (asked again on every reload)."""

    labels: Callable[[], list[Label]]
    selected: Callable[[], list[str]]
    category: Callable[[], str | None]  # category of the open label, None without one
    last_printed: Callable[[], list[str]]


def contents_html(lbl: Label, muted: str, accent: str) -> str:
    """Specifications as a small table, then the notes as a list."""
    rows = "".join(
        f"<tr><td style='color:{muted};padding-right:6px' valign='top'>{html.escape(k)}</td>"
        f"<td>{html.escape(v)}</td></tr>" for k, v in lbl.specs.items())
    parts = [f"<table cellspacing='0' cellpadding='0'>{rows}</table>"] if rows else []
    items = []
    for it in contents.note_items(lbl.notes):
        link = (f" <a href='{html.escape(it.url, quote=True)}' style='color:{accent}'>↗</a>"
                if it.url else "")
        if it.heading:
            items.append(f"<p style='color:{muted};margin:4px 0 0 0'>{html.escape(it.text)}</p>")
        elif it.text:
            items.append(f"<p style='margin:0 0 0 10px'>• {html.escape(it.text)}{link}</p>")
        else:
            items.append(f"<p style='margin:0 0 0 10px'>• <a href='{html.escape(it.url, quote=True)}'"
                         f" style='color:{accent}'>{html.escape(tr('link'))} ↗</a></p>")
    parts.extend(items)
    if not parts:
        parts.append(f"<p style='color:{muted}'><i>{html.escape(tr('Geen specificaties of notities'))}"
                     "</i></p>")
    return "".join(parts)


class ContentsCard(QFrame):
    clicked = Signal(str)

    def __init__(self, lbl: Label, pixmap_src: QImage, width: int,
                 parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.label_id = lbl.id
        self.setObjectName("contentsCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(tr("Klik om het label te openen"))
        t = theme.tokens()
        self.setStyleSheet(f"#contentsCard{{background:{t.surface};border:1px solid {t.border};"
                           f"border-radius:8px}} #contentsCard:hover{{border-color:{t.accent}}}")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(10, 10, 10, 10)
        lay.setSpacing(6)
        head = QHBoxLayout()
        # rich text: the application style sheet would override a QFont size
        tray = QLabel(f"<span style='font-size:20pt;font-weight:700'>"
                      f"{html.escape(lbl.tray_id or '—')}</span>")
        tray.setTextFormat(Qt.TextFormat.RichText)
        self._image = pixmap_src
        self.pic = pic = QLabel()
        pic.setStyleSheet(f"border:1px solid {t.border_strong};background:white")
        head.addWidget(tray, 0, Qt.AlignmentFlag.AlignTop)
        head.addStretch(1)
        head.addWidget(pic, 0, Qt.AlignmentFlag.AlignTop)
        lay.addLayout(head)
        name = QLabel(lbl.name)
        name.setTextFormat(Qt.TextFormat.PlainText)
        name.setWordWrap(True)
        nf = name.font()
        nf.setBold(True)
        name.setFont(nf)
        lay.addWidget(name)
        body = QLabel(contents_html(lbl, t.muted, t.accent))
        body.setTextFormat(Qt.TextFormat.RichText)
        body.setWordWrap(True)
        body.setOpenExternalLinks(True)
        body.setTextInteractionFlags(Qt.TextInteractionFlag.LinksAccessibleByMouse
                                     | Qt.TextInteractionFlag.TextSelectableByMouse)
        bf = body.font()
        bf.setPointSizeF(bf.pointSizeF() - 1)
        body.setFont(bf)
        lay.addWidget(body)
        lay.addStretch(1)
        self.set_width(width)

    def set_width(self, width: int) -> None:
        """Make the card *width* pixels wide; the label picture grows along."""
        pic_w = round(width * 0.42)
        self.pic.setPixmap(QPixmap.fromImage(self._image).scaled(
            QSize(pic_w, pic_w), Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation))
        self.setFixedWidth(width)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:  # noqa: N802 - Qt API
        if event.button() == Qt.MouseButton.LeftButton and self.rect().contains(
                event.position().toPoint()):
            self.clicked.emit(self.label_id)
        super().mouseReleaseEvent(event)


class CardBoard(QWidget):
    """The cards, a heading per category; the number of columns follows the width."""

    labelClicked = Signal(str)

    def __init__(self, engine: RenderEngine, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.engine = engine
        self.card_width = DEFAULT_CARD
        self.groups: list[tuple[str, list[Label]]] = []
        self._columns = 0
        self._images: dict[str, tuple[str, QImage]] = {}
        self.cards: list[ContentsCard] = []
        self._grids: list[tuple[QGridLayout, list[ContentsCard]]] = []
        self._lay = QVBoxLayout(self)
        self._lay.setContentsMargins(4, 4, 4, 4)
        self._lay.setSpacing(8)

    def set_labels(self, labels: list[Label]) -> None:
        self.groups = overview.overview_order(labels)
        self._rebuild()

    def set_card_width(self, width: int) -> None:
        """Resize the cards in place: rebuilding 50 cards per slider step is slow."""
        self.card_width = width
        self.setUpdatesEnabled(False)
        for card in self.cards:
            card.set_width(width)
        self._regrid()
        self.setUpdatesEnabled(True)

    def image(self, lbl: Label) -> QImage:
        key = lbl.render_key()
        hit = self._images.get(lbl.id)
        if hit and hit[0] == key:
            return hit[1]
        img = pil_to_qimage(self.engine.render(lbl).mono.convert("L"))
        self._images[lbl.id] = (key, img)
        return img

    def invalidate(self) -> None:
        self._images.clear()
        self._rebuild()

    def columns_for(self, width: int) -> int:
        return max(1, (width - 8 + GAP_PX) // (self.card_width + GAP_PX))

    def resizeEvent(self, event) -> None:  # noqa: N802, ANN001 - Qt API
        super().resizeEvent(event)
        self._regrid()

    def _regrid(self) -> None:
        """Spread the cards over as many columns as fit, without making them anew."""
        cols = self.columns_for(self.width())
        if cols == self._columns:
            return
        self._columns = cols
        for grid, cards in self._grids:
            for card in cards:
                grid.removeWidget(card)
            for c in range(grid.columnCount()):
                grid.setColumnStretch(c, 0)
            for n, card in enumerate(cards):
                grid.addWidget(card, n // cols, n % cols, Qt.AlignmentFlag.AlignTop)
            grid.setColumnStretch(cols, 1)

    def _rebuild(self) -> None:
        while self._lay.count():
            item = self._lay.takeAt(0)
            if item.widget() is not None:
                item.widget().deleteLater()
            elif item.layout() is not None:
                _clear(item.layout())
        self.cards = []
        self._grids = []
        self._columns = cols = self.columns_for(self.width())
        t = theme.tokens()
        if not self.groups:
            empty = QLabel(tr("Geen labels om te tonen"))
            empty.setObjectName("muted")
            empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._lay.addWidget(empty)
        for category, labels in self.groups:
            head = QLabel(f"<b>{html.escape(overview.category_title(category))}</b>"
                          f" <span style='color:{t.muted}'>· {len(labels)}</span>")
            rule = QFrame()
            rule.setFrameShape(QFrame.Shape.HLine)
            rule.setStyleSheet(f"color:{t.border}")
            self._lay.addWidget(head)
            self._lay.addWidget(rule)
            grid = QGridLayout()
            grid.setHorizontalSpacing(GAP_PX)
            grid.setVerticalSpacing(GAP_PX)
            for n, lbl in enumerate(labels):
                card = ContentsCard(lbl, self.image(lbl), self.card_width)
                card.clicked.connect(self.labelClicked)
                self.cards.append(card)
                grid.addWidget(card, n // cols, n % cols, Qt.AlignmentFlag.AlignTop)
            grid.setColumnStretch(cols, 1)
            self._grids.append((grid, self.cards[-len(labels):]))
            self._lay.addLayout(grid)
            self._lay.addSpacing(6)
        self._lay.addStretch(1)


def _clear(layout) -> None:  # noqa: ANN001 - QLayout
    while layout.count():
        item = layout.takeAt(0)
        if item.widget() is not None:
            item.widget().deleteLater()
        elif item.layout() is not None:
            _clear(item.layout())


class ContentsWindow(QDialog):
    """What goes in each tray, for the labels printed last, the selection,
    the category or all labels."""

    labelActivated = Signal(str)

    def __init__(self, engine: RenderEngine, sources: Sources,
                 parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("Inhoud per bakje"))
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.resize(1180, 800)
        remember_size(self, "contents")
        self.engine = engine
        self.sources = sources

        self.scope = QComboBox()
        self.scope.setToolTip(tr("Welke labels je ziet"))
        self.search = QLineEdit()
        self.search.setPlaceholderText(tr("Zoeken op lade-ID, naam, SKU, notitie…"))
        self.search.setClearButtonEnabled(True)
        self.count = QLabel()
        self.count.setObjectName("muted")
        self.zoom = QSlider(Qt.Orientation.Horizontal)
        self.zoom.setRange(*CARD_RANGE)
        self.zoom.setSingleStep(20)
        self.zoom.setPageStep(40)
        self.zoom.setMaximumWidth(120)
        self.zoom.setToolTip(tr("Grootte van de kaartjes"))
        saved = ui_state().value("contents/card_width")
        self.zoom.setValue(int(saved) if str(saved).isdigit() else DEFAULT_CARD)
        top = QHBoxLayout()
        top.addWidget(QLabel(tr("Toon:")))
        top.addWidget(self.scope)
        top.addWidget(self.search, 1)
        top.addWidget(self.count)
        top.addSpacing(8)
        top.addWidget(self.zoom)

        # cards follow the slider a moment after it moves, not on every pixel
        self._zoom_timer = QTimer(self)
        self._zoom_timer.setSingleShot(True)
        self._zoom_timer.setInterval(100)
        self._zoom_timer.timeout.connect(self._apply_zoom)
        self.board = CardBoard(engine)
        self.board.card_width = self.zoom.value()
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setWidget(self.board)

        hint = QLabel(tr("Klik op een kaartje om het label te openen · ↗ opent de webpagina"))
        hint.setObjectName("hint")
        self.print_btn = QPushButton(tr("Afdrukken…"))
        self.print_btn.setToolTip(tr("Op papier, om mee te nemen naar de ladekast"))
        self.pdf_btn = QPushButton(tr("Opslaan als PDF…"))
        self.pdf_btn.setToolTip(tr("A4-pagina's met per bakje het etiket en de inhoud"))
        close = QPushButton(tr("Sluiten"))
        bottom = QHBoxLayout()
        bottom.addWidget(hint, 1)
        bottom.addWidget(self.print_btn)
        bottom.addWidget(self.pdf_btn)
        bottom.addWidget(close)

        lay = QVBoxLayout(self)
        lay.addLayout(top)
        lay.addWidget(scroll, 1)
        lay.addLayout(bottom)

        self._ids: list[str] | None = None
        self.show_scope(self._default_scope())
        self.scope.currentIndexChanged.connect(self._scope_chosen)
        self.search.textChanged.connect(self.reload)
        self.zoom.valueChanged.connect(self._zoomed)
        self.board.labelClicked.connect(self.labelActivated)
        self.print_btn.clicked.connect(self.print_contents)
        self.pdf_btn.clicked.connect(lambda: self.export_pdf())
        close.clicked.connect(self.close)
        theme.manager().changed.connect(self.board.invalidate)

    # -- which labels ---------------------------------------------------------------
    #
    # The labels of the chosen scope are fixed when it is chosen: clicking a
    # card opens that label (and so changes the selection), which must not
    # change the cards under the mouse.  Edits to those labels do show.

    def _live_ids(self, scope: int) -> list[str] | None:
        """Ids for *scope* as they are now, or None for all labels."""
        if scope == SCOPE_LAST:
            return self.sources.last_printed()
        if scope == SCOPE_SELECTION:
            return self.sources.selected()
        if scope == SCOPE_CATEGORY:
            cat = self.sources.category()
            if cat is None:
                return []
            return [lbl.id for lbl in self.sources.labels() if lbl.category == cat]
        return None

    def _labels_for(self, ids: list[str] | None) -> list[Label]:
        everything = self.sources.labels()
        if ids is None:
            return everything
        by_id = {lbl.id: lbl for lbl in everything}
        return [by_id[i] for i in ids if i in by_id]

    def _default_scope(self) -> int:
        """Printed last when there is something, else the selection when it has
        more than one label, else all labels."""
        if self._labels_for(self._live_ids(SCOPE_LAST)):
            return SCOPE_LAST
        if len(self._labels_for(self._live_ids(SCOPE_SELECTION))) > 1:
            return SCOPE_SELECTION
        return SCOPE_ALL

    def _fill_scopes(self, current: int) -> None:
        """The choices with their counts; the current one keeps its labels."""
        cat = self.sources.category()
        names = [tr("Laatst geprint"), tr("Selectie"),
                 tr("Categorie {name}", name=overview.category_title(cat)) if cat is not None
                 else tr("Categorie"),
                 tr("Alle labels")]
        self.scope.blockSignals(True)
        self.scope.clear()
        for n, name in enumerate(names):
            ids = self._ids if n == current else self._live_ids(n)
            count = len(self._labels_for(ids))
            self.scope.addItem(f"{name} ({count})")
            self.scope.model().item(n).setEnabled(count > 0 or n == current)  # type: ignore[attr-defined]
        self.scope.setCurrentIndex(current)
        self.scope.blockSignals(False)

    def show_scope(self, scope: int) -> None:
        """Show *scope* with its labels as they are now."""
        self._ids = self._live_ids(scope)
        self._fill_scopes(scope)
        self.reload()

    def _scope_chosen(self, scope: int) -> None:
        self.show_scope(scope)

    def update_counts(self) -> None:
        """The selection or the open label changed: new counts, same cards."""
        self._fill_scopes(self.scope.currentIndex())

    def shown_labels(self) -> list[Label]:
        needle = self.search.text().strip()
        return [lbl for lbl in self._labels_for(self._ids) if contents.matches(lbl, needle)]

    def reload(self) -> None:
        """Show the cards anew (after an edit, a search or another scope)."""
        shown = self.shown_labels()
        self.board.set_labels(shown)
        self.count.setText(tr("{n} bakjes", n=len(shown)))
        for b in (self.print_btn, self.pdf_btn):
            b.setEnabled(bool(shown))

    def _zoomed(self, value: int) -> None:
        self._zoom_timer.start()  # remembered once the slider rests

    def _apply_zoom(self) -> None:
        value = self.zoom.value()
        ui_state().setValue("contents/card_width", value)
        self.board.set_card_width(value)

    # -- paper ----------------------------------------------------------------------

    def document(self) -> QTextDocument:
        """The shown cards as a printable document: two cards per row."""
        doc = QTextDocument()
        muted, accent = "#6e6e76", "#1d4ed8"
        parts = [f"<h2>{html.escape(tr('Inhoud per bakje'))}</h2>"
                 f"<p style='color:{muted}'>{html.escape(APP_NAME)} · "
                 f"{html.escape(format_date(date.today()))}</p>"]
        for category, labels in overview.overview_order(self.shown_labels()):
            parts.append(f"<h3>{html.escape(overview.category_title(category))}</h3>"
                         "<table width='100%' cellspacing='0' cellpadding='8' border='1' "
                         "style='border-color:#d2d2d8;border-collapse:collapse'>")
            for i in range(0, len(labels), 2):
                parts.append("<tr>")
                for lbl in labels[i:i + 2]:
                    url = f"etiknivo-label:{lbl.id}"
                    doc.addResource(QTextDocument.ResourceType.ImageResource, QUrl(url),
                                    self.board.image(lbl))
                    parts.append(
                        "<td width='50%' valign='top'><table width='100%' cellspacing='0'><tr>"
                        f"<td valign='top'><span style='font-size:18pt;font-weight:bold'>"
                        f"{html.escape(lbl.tray_id or '—')}</span></td>"
                        f"<td align='right'><img src='{url}' width='120'></td></tr></table>"
                        f"<p><b>{html.escape(lbl.name)}</b></p>"
                        f"{contents_html(lbl, muted, accent)}</td>")
                if len(labels[i:i + 2]) == 1:
                    parts.append("<td width='50%'></td>")
                parts.append("</tr>")
            parts.append("</table>")
        doc.setHtml("".join(parts))
        return doc

    def export_pdf(self, path: str | None = None) -> str | None:
        if path is None:
            path, _ = QFileDialog.getSaveFileName(self, tr("Inhoud per bakje opslaan"),
                                                  tr("etiknivo-inhoud") + ".pdf", "PDF (*.pdf)")
        if not path:
            return None
        writer = QPdfWriter(path)
        writer.setPageLayout(QPageLayout(QPageSize(QPageSize.PageSizeId.A4),
                                         QPageLayout.Orientation.Portrait,
                                         QMarginsF(12, 12, 12, 12), QPageLayout.Unit.Millimeter))
        writer.setTitle(tr("Inhoud per bakje"))
        writer.setCreator(APP_NAME)
        try:
            self.document().print_(writer)
        except OSError as exc:  # pragma: no cover - disk errors
            QMessageBox.critical(self, tr("Inhoud per bakje"), tr(
                "Het bestand kon niet worden gelezen of geschreven:\n{error}", error=exc))
            return None
        return path

    def print_contents(self) -> None:
        from PySide6.QtPrintSupport import QPrintDialog, QPrinter

        printer = QPrinter(QPrinter.PrinterMode.HighResolution)
        printer.setDocName(tr("Inhoud per bakje"))
        dlg = QPrintDialog(printer, self)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.document().print_(printer)


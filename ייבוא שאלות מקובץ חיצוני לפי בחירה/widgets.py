# Copyright: Ren Tatsumoto <tatsu at autistici.org>
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html

from typing import Iterable, Collection

from anki.notes import Note
from anki.utils import html_to_text_line
from aqt.qt import *
from aqt.utils import showInfo, showText

from .config import config
from .collection_manager import NameId
from .note_previewer import NotePreviewer

WIDGET_HEIGHT = 29


class SpinBox(QSpinBox):
    def __init__(self, min_val: int, max_val: int, step: int, value: int):
        super().__init__()
        self.setRange(min_val, max_val)
        self.setSingleStep(step)
        self.setValue(value)


class ProfileNameLabel(QLabel):
    def __init__(self, *args):
        super().__init__(*args)
        font = QFont()
        font.setBold(True)
        self.setFont(font)


class ComboBox(QComboBox):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setMaximumHeight(WIDGET_HEIGHT)

    def all_items(self) -> Iterable[str]:
        """Returns an iterable of all items stored in the combo box."""
        for i in range(self.count()):
            yield self.itemText(i)

class Next_notes_button(QPushButton):
    def __init__(self, count:int, next:bool = True):
        super().__init__()
        qconnect(self.clicked, lambda: self.on_clicked())
        self.next = next
        self.setText(">" if self.next else "<")
        self.count = count

    def on_clicked(self):
        self.max_notes = (self.count, self.count + config['max_displayed_notes'] if self.next else self.count - config['max_displayed_notes'])
        return self.max_notes

class DeckCombo(ComboBox):
    def set_decks(self, decks: Iterable[NameId]):
        self.clear()
        for deck_name, deck_id in decks:
            self.addItem(deck_name, deck_id)

    def current_deck(self) -> NameId:
        return NameId(self.currentText(), self.currentData())


# class SearchResultLabel(QLabel):
#     def __init__(self, *args, ):
#         super().__init__(*args, )
#         self.SearchResultLabel.setSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)
#
#     def set_count(self.SearchResultLabel, found: int, displayed: int):
#         if found == 0:
#             self.SearchResultLabel.setText(f'לא נמצאו רשומות')
#             self.SearchResultLabel.setStyleSheet('QLabel { color: red; }')
#         elif displayed <= found:
#             self.SearchResultLabel.setText(f'{found} רשומות נמצאו')
#             self.SearchResultLabel.setStyleSheet('QLabel { color: green; }')
#         else:
#             self.SearchResultLabel.setText(f'{found} רשומות מוצגות (נמצאו {displayed}. לייבוא כל הקובץ השתמש באפשרות הייבוא הרגילה)')
#             self.SearchResultLabel.setStyleSheet('QLabel { color: orange; }')
#         if self.SearchResultLabel.isHidden():
#             self.SearchResultLabel.show()


class StatusBar(QHBoxLayout):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._add_success_label()
        self._add_dupes_label()
        self.addStretch()
        self.hide()

    def _add_dupes_label(self):
        self._dupes_label = QLabel()
        self._dupes_label.setStyleSheet('QLabel { color: #FF8C00; }')
        self.addWidget(self._dupes_label)

    def _add_success_label(self):
        self._success_label = QLabel()
        self._success_label.setStyleSheet('QLabel { color: #228B22; }')
        self.addWidget(self._success_label)

    def hide(self):
        self._dupes_label.hide()
        self._success_label.hide()

    def set_status(self, successes: int, dupes: int):
        status_info =""
        if successes:
            status_info +=f'{successes} רשומות יובאו בהצלחה.'
            self._success_label.setText(f'{successes} רשומות יובאו בהצלחה.')
            self._success_label.show()
        else:
            self._success_label.hide()

        if dupes:
            if status_info != "":
                status_info += "\n"
            status_info += f'{dupes} רשומות דולגו מפני שהן כבר קיימות.'
            self._dupes_label.setText(f'{dupes} רשומות דולגו מפני שהן כבר קיימות.')
            self._dupes_label.show()
        else:
            self._dupes_label.hide()
        if status_info != "":
            showInfo(status_info)


class ItemBox(QWidget):
    """Displays tag-like labels with × icons. Pressing on the × deletes the tag."""

    class ItemButton(QPushButton):
        _close_icon = QIcon(QPixmap(os.path.join(os.path.dirname(__file__), 'img', 'close.png')))

        def __init__(self, item_box: 'ItemBox', text: str):
            super().__init__(text)
            self.item_box = item_box
            self.setStyleSheet('''
                QPushButton {
                    background-color: #eef0f2;
                    color: #292c31;
                    border-radius: 12px;
                    padding: 3px 6px;
                    border: 0px;
                }
            ''')
            self.setIcon(self._close_icon)
            self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
            qconnect(self.clicked, lambda: self.item_box.remove_item(text))

    def __init__(self, parent: QWidget, initial_values: list[str]):
        super().__init__(parent=parent)
        self.items = dict.fromkeys(initial_values)
        self.setLayout(self._make_layout())

    def values(self) -> list[str]:
        return list(self.items)

    def _make_layout(self) -> QLayout:
        self.layout = QHBoxLayout()
        self.layout.setContentsMargins(0, 0, 0, 0)
        for text in self.items:
            self._add_item(text)
        self.layout.addStretch()
        return self.layout

    def count(self) -> int:
        # The last element in the layout is a stretch.
        return self.layout.count() - 1

    def _add_item(self, text: str) -> None:
        b = self.items[text] = self.ItemButton(self, text)
        self.layout.insertWidget(self.count(), b)

    def remove_item(self, text: str) -> None:
        if widget := self.items.pop(text, None):
            widget.deleteLater()

    def new_item(self, edit: QLineEdit) -> None:
        separators = (',', ' ', ';')
        if (text := edit.text()).endswith(separators):
            text = text.strip(''.join(separators))
            if text and text not in self.items:
                self._add_item(text)
            edit.setText('')


class NoteList(QWidget):
    """Lists notes and previews them."""
    _role = Qt.ItemDataRole.UserRole

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._note_list = QListWidget(self)
        self._previewer = NotePreviewer(self)
        self._other_media_dir = None
        self._enable_previewer = True
        self._setup_ui()
        self.itemDoubleClicked = self._note_list.itemDoubleClicked
        qconnect(self._note_list.currentItemChanged, self._on_current_item_changed)

    def _setup_ui(self):
        self.setLayout(layout := QHBoxLayout())
        self.setSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.MinimumExpanding)

        layout.addWidget(splitter := QSplitter(Qt.Orientation.Horizontal))
        splitter.addWidget(self._note_list)
        splitter.addWidget(self._previewer)
        splitter.setCollapsible(0, False)
        splitter.setCollapsible(1, True)
        splitter.setSizes([200, 100])

        self._note_list.setAlternatingRowColors(True)
        self._note_list.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self._note_list.setContentsMargins(0, 0, 0, 0)

        self._previewer.setHidden(True)

    def _on_current_item_changed(self, current: QListWidgetItem, _previous: QListWidgetItem):
        if current is None or self._enable_previewer is False:
            self._previewer.setHidden(True)
        else:
            self._previewer.setHidden(False)
            self._previewer.load_note(current.data(self._role), self._other_media_dir)

    def selected_notes(self) -> Collection[Note]:
        return [item.data(self._role) for item in self._note_list.selectedItems()]

    def clear_selection(self):
        return self._note_list.clearSelection()

    def clear(self):
        self._note_list.clear()

    def set_notes(self, notes: Iterable[Note], hide_fields: list[str], media_dir: str, previewer: bool = True):
        self._other_media_dir = media_dir
        self._enable_previewer = previewer

        def is_hidden(field_name: str) -> bool:
            field_name = field_name.lower()
            return any(hidden_field.lower() in field_name for hidden_field in hide_fields)

        self.clear()
        for note in notes:
            item = QListWidgetItem()
            item.setText(' | '.join(
                html_to_text_line(field_content)
                for field_name, field_content in note.items()
                if not is_hidden(field_name) and field_content.strip())
            )
            item.setData(self._role, note)
            self._note_list.addItem(item)

    def add_notes(self, notes: Iterable[Note], hide_fields: list[str], media_dir: str, previewer: bool = True):
        self._other_media_dir = media_dir
        self._enable_previewer = previewer

        def is_hidden(field_name: str) -> bool:
            field_name = field_name.lower()
            return any(hidden_field.lower() in field_name for hidden_field in hide_fields)

        for note in notes:
            item = QListWidgetItem()
            item.setText(' | '.join(
                html_to_text_line(field_content)
                for field_name, field_content in note.items()
                if not is_hidden(field_name) and field_content.strip())
            )
            item.setData(self._role, note)
            self._note_list.addItem(item)

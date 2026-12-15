import json
import pathlib

from aqt import mw
from aqt.utils import showInfo, showWarning, getSaveFile
from aqt.qt import *
from PyQt6.QtCore import Qt, QSortFilterProxyModel
from PyQt6.QtWidgets import QCompleter, QComboBox
from .lib.pyluach.dates import GregorianDate
from datetime import datetime

a = {}
b = [0,0]

from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import Qt, QSortFilterProxyModel
from PyQt6.QtWidgets import QCompleter, QComboBox



class ExtendedComboBox(QComboBox):
    #lineEdit = LineEdit()
    def __init__(self, parent=None):
        super(ExtendedComboBox, self).__init__(parent)

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setEditable(True)


        # add a filter model to filter matching items
        self.pFilterModel = QSortFilterProxyModel(self)
        self.pFilterModel.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.pFilterModel.setSourceModel(self.model())

        # add a completer, which uses the filter model
        self.completer = QCompleter(self.pFilterModel, self)
        # always show all (filtered) completions
        self.completer.setCompletionMode(QCompleter.CompletionMode.UnfilteredPopupCompletion)
        self.setCompleter(self.completer)

        # connect signals

        self.lineEdit().textEdited.connect(self.pFilterModel.setFilterFixedString)
        self.completer.activated.connect(self.on_completer_activated)

    def focusInEvent(self, e):
        super().lineEdit().focusInEvent(e)
        QTimer.singleShot(0, self.lineEdit().selectAll)
        # QTimer.singleShot(0, self.showPopup)

    # on selection of an item from the completer, select the corresponding item from combobox
    def on_completer_activated(self, text):
        if text:
            index = self.findText(text)
            self.setCurrentIndex(index)
            # self.activated[str].emit(self.itemText(index))


    # on model change, update the models of the filter and completer as well
    def setModel(self, model):
        super(ExtendedComboBox, self).setModel(model)
        self.pFilterModel.setSourceModel(model)
        self.completer.setModel(self.pFilterModel)


    # on model column change, update the model column of the filter and completer as well
    def setModelColumn(self, column):
        self.completer.setCompletionColumn(column)
        self.pFilterModel.setFilterKeyColumn(column)
        super(ExtendedComboBox, self).setModelColumn(column)


class QHSeparationLine(QFrame):
    def __init__(self):
        super().__init__()
        self.setMinimumWidth(1)
        self.setFixedHeight(20)
        self.setFrameShape(QFrame.Shape.HLine)
        self.setFrameShadow(QFrame.Shadow.Sunken)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)


class DlgPrint(QDialog):
    def __init__(self, parent=mw):
        super(DlgPrint, self).__init__(parent)
        self.setWindowTitle('הדפסה')
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.MSWindowsFixedSizeDialogHint)

        self._deck_chooser = ExtendedComboBox()
        self._deck_chooser.setMaximumWidth(390)
        decks = {item["name"]: item["id"] for item in mw.col.decks.all()}
        self._deck_chooser.addItem('כל החפיסות', None)
        for name in sorted(decks.keys()):
            self._deck_chooser.addItem(name, decks[name])
        self.setdefdeck = QCheckBox("הגדר כברירת מחדל")

        self.duo_label = self._label("תאריך יעד (התאריך הוא בין המספרים לא כולל):", False)
        self.duo_label2 = self._label("עבור שאלות שהתאריך שלהן להיום יש לכתוב מיום \"1-\" עד יום \"1\".\nהגדר מיום \"0\" עד יום \"0\" כדי לכלול את כל השאלות.", False)
        self._from_day_label = self._label("מיום:", False)
        self._from_day = self._spinbox(0, '\"0\"=היום. \"1-\"=אתמול. \"1\"=מחר.')
        self._to_day_label = self._label("עד יום:" ,False)
        self._to_day = self._spinbox(0, '\"0\"=היום. \"1-\"=אתמול. \"1\"=מחר.')
        self._to_day.cleanText()
        duo_holder = QHBoxLayout()
        duo_holder.addSpacing(3)
        duo_holder.setContentsMargins(0,0,0,0)
        widgets = (self.duo_label, self._from_day_label, self._from_day, self._to_day_label, self._to_day)
        for widget in widgets:
            duo_holder.addWidget(widget)
        duo_holder.addStretch()
        duo_holder2 = QHBoxLayout()
        duo_holder2.addSpacing(3)
        duo_holder2.setContentsMargins(0,0,0,0)
        duo_holder2.addWidget(self.duo_label2)
        duo_VBox=QVBoxLayout()
        duo_VBox.addSpacing(3)
        duo_VBox.setContentsMargins(0,0,0,0)
        duo_VBox.addLayout(duo_holder)
        duo_VBox.addLayout(duo_holder2)
        self.duo_box = QGroupBox()
        self.duo_box.setLayout(duo_VBox)

        self._tag_chooser = ExtendedComboBox()
        self._tag_chooser.setMaximumWidth(390)
        self._tag_chooser.addItem('(הכל)', None)
        for tags in mw.col.tags.all():
            self._tag_chooser.addItem(tags)
        self.setdeftag = QCheckBox("הגדר כברירת מחדל")

        self._sort_chooser = ExtendedComboBox()
        self._sort_chooser.setMaximumWidth(150)
        self.sorts = {"חזרות" : "cardReps",
                        "חפיסה" : "deck",
                        "כרטיס" : "template",
                        "כרטיס השתנה" : "cardMod",
                        "מרווח-זמן" : "cardIvl",
                        "קלות" : "cardEase",
                        "רשומה" : "note",
                        "רשומה השתנתה" : "noteMod",
                        "שאלה" : "question",
                        "שגיאות" : "cardLapses",
                        "שדה מיון" : "noteFld",
                        "תאריך יעד" : "cardDue",
                        "תאריך יצירה" : "noteCrt",
                        "תגיות" : "noteTags",
                        "תשובה" : "answer"
                      }
        # self.sorts = {
        #     'תאריך יעד' : 'cardDue',
        #     'חפיסה' : 'deck' ,
        #     'כמות חזרות': 'cardReps',
        #     'מצב כרטיס': 'cardMod' ,
        #     'מרווחים': 'cardIvl' ,
        #     'קלות': 'cardEase',
        #     'תאריך יצירה': 'noteCrt' ,
        #     'שגיאות': 'cardLapses',
        #     'תאריך שינוי': 'noteMod' ,
        #     'תגית': 'noteTags',
        #     'סוג כרטיס': 'template',
        #     # 'שם כרטיס':  'note' ,
        #     # 'שדות': 'noteFld' ,
        #     # 'שאלה': 'question',
        #     #  'תשובה': 'answer'
        # }

        for sort in self.sorts.keys():
            self._sort_chooser.addItem(sort)
        self.sort_label = self._label('סדר שאלות לפי:')
        self.reverse_on = self._radio_button("סדר יורד", 95, True)
        self.reverse_off = self._radio_button("סדר עולה", 95)
        reverse_holder = QHBoxLayout()
        reverse_holder.addSpacing(3)
        reverse_holder.setContentsMargins(0,0,0,0)
        widgets = (self.sort_label, self._sort_chooser, self.reverse_on, self.reverse_off)
        for widget in widgets:
            reverse_holder.addWidget(widget)
        reverse_holder.addStretch()
        self.reverse_box = QGroupBox()
        self.reverse_box.setLayout(reverse_holder)
        ##########################################################################################

        self.format_label = self._label("עיצוב הדפסה:", 76)
        self.format_on = self._radio_button("עיצוב מלא", 105, True)
        self.format_off = self._radio_button("תוכן בלבד", 105)
        self.numer = QCheckBox("הוסף מספור")
        self.show_hint = QCheckBox("הצג רמזים ומקורות מוסתרים")
        self.add_deck = QCheckBox("הדפס שם חפיסה")
        format_holder = QGridLayout()
        # format_holder.addSpacing(1)
        spacer = QSpacerItem(5,1)
        format_holder.setContentsMargins(0,0,0,0)
        widgets = ((self.format_label,0,1),(self.format_on,0,2),(self.format_off,0,3),(QLabel(""),0,4),(self.numer,1,2),(self.show_hint,1,3),(self.add_deck,1,4))
        for widget, row, col in widgets:
            format_holder.addWidget(widget, row, col)
        # format_holder.addStretch()
        self.format_box = QGroupBox()
        self.format_box.setLayout(format_holder)

        self.ptintorfile_label = self._label("יעד הדפסה:", 76)
        self.ptintorfile_on = self._radio_button("הדפסה בלבד" ,105, True)
        self.ptintorfile_doc = self._radio_button("שמור כקובץ וורד", 110)
        self.ptintorfile_off = self._radio_button("שמור כקובץ html", 120)
        self.ptintorpdf = self._radio_button("שמור כקובץ pdf", 110)
        self.ptintorxml = self._radio_button("שמור כקובץ xml (קלזכור)", 160)
        self.ptintorfile_holder = QGridLayout()
        self.ptintorfile_holder.setContentsMargins(0,0,0,0)
        widgets = ((self.ptintorfile_on, 0, 1),(self.ptintorfile_doc, 0, 2),(self.ptintorpdf, 0, 3),(self.ptintorfile_off, 1,1),(self.ptintorxml, 0, 4),(self.ptintorfile_label, 0, 0))
        for widget, row, col in widgets:
            self.ptintorfile_holder.addWidget(widget, row, col)
        self.ptintorfile_box = QGroupBox()
        self.ptintorfile_box.setLayout(self.ptintorfile_holder)

        self._order_chooser = ExtendedComboBox()
        self._order_chooser.setMaximumWidth(390)
        orders = ["הישנים ביותר","אקראי","הגדלת מרווחי הזמן","הפחתת מרווחי הזמן","השגיאות הרבות ביותר","סדר ההוספה","תאריך יעד","נוספו לאחרונה","איחור יחסי"]
        for order in orders:
            self._order_chooser.addItem(order, None)

        self.sortqbefore_label = self._label("סדר הדפסה:", 76)
        self.sortqbefore_on = self._radio_button("שאלה ותשובה", 105, True)
        self.sortqbefore_off = self._radio_button("שאלות לחוד ותשובות לחוד", 190)
        sortqbefore_holder = QHBoxLayout()
        sortqbefore_holder.addSpacing(3)
        sortqbefore_holder.setContentsMargins(0,0,0,0)
        widgets = (self.sortqbefore_label, self.sortqbefore_on, self.sortqbefore_off)
        for widget in widgets:
            sortqbefore_holder.addWidget(widget)
        sortqbefore_holder.addStretch()
        self.sortqbefore_box = QGroupBox()
        self.sortqbefore_box.setLayout(sortqbefore_holder)

        self.create_filtered_deck = QCheckBox("צור חפיסה מסוננת המכילה את כל השאלות שיודפסו מסודרות לפי תאריך יעד בסדר יורד (לא כולל מושהים)")

        buttonBox = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttonBox.accepted.connect(self.accept)
        buttonBox.rejected.connect(self.reject)
        layout = QGridLayout()
        layout.addWidget(self._label(
'''   
   ● ניתן להדפיס לפי סינונים נוספים באמצעות יצירת חפיסה מסוננת והדפסתה מחלון זה.
   ● ניתן לייצא לקובץ וורד רק במידה ותוכנת וורד מותקנת על המחשב.
   ● טיפ: ניתן לסמן את כל הטקסט המודפס באמצעות לחיצה עליו ולאחר מכן לחיצה על צירוף המקשים Ctrl + A.
    ● ביצוא שאלות לוורד, אם בוחרים לעשות את המסמך בשני טורים או יותר, הטורים מסודרים הפוך משמאל לימין. 
      ניתן לתקן זאת בקלות בכרטיסיה פריסה בטורים נוספים.
      ● עקב תקלה,תמונות לא נשמרות לקובץ וורד. לכן נוצרת ליד הקובץ תיקיה עם כל המדיה שהכרטיסים מכילים.'''
        , False),0, 0, 1, 0)

        layout.addWidget(QHSeparationLine(), 2, 0, 1, 3)
        layout.addWidget(self._label('חפיסה להדפסה:'), 7, 0)
        layout.addWidget(self._deck_chooser, 7, 1)
        layout.addWidget(self.setdefdeck, 7, 2)
        layout.addWidget(self._label('תגית:'),9, 0)
        layout.addWidget(self._tag_chooser, 9, 1)
        layout.addWidget(self.setdeftag, 9, 2)
        layout.addWidget(self.duo_box, 10, 0, 1, 3)
        layout.addWidget(self.reverse_box, 11, 0, 1, 3)
        layout.addWidget(self.format_box, 14, 0, 1, 3)
        layout.addWidget(self.sortqbefore_box, 18, 0, 1, 3)
        layout.addWidget(self.ptintorfile_box, 19, 0, 1, 3)
        layout.addWidget(self.create_filtered_deck, 20, 0, 1, 3)
        layout.addWidget(buttonBox, 21, 0, 1, 3)
        self.setLayout(layout)

        self.update_checked()

        self.ptintorxml.toggled.connect(self.disable_buttons_on_xml)
        self.format_checked =None
        self.sortqbefore_checked =None

        if self.ptintorxml.isChecked():
            self.disable_buttons_on_xml(True)

    def disable_buttons_on_xml(self, checked):
        if not checked:
            self.format_on.setCheckable(True)
            self.format_off.setCheckable(True)
            self.sortqbefore_on.setCheckable(True)
            self.sortqbefore_off.setCheckable(True)
            if self.format_checked != None:
                self.format_checked.setChecked(True)
            if self.sortqbefore_checked != None:
                self.sortqbefore_checked.setChecked(True)
        else:
            self.format_checked = self.format_on if self.format_on.isChecked() else self.format_off
            self.sortqbefore_checked = self.sortqbefore_on if self.sortqbefore_on.isChecked() else self.sortqbefore_off
            self.format_on.setCheckable(False)
            self.format_off.setCheckable(False)
            self.sortqbefore_on.setCheckable(False)
            self.sortqbefore_off.setCheckable(False)

##########################################################################################
    # xml_file = []

    def _spinbox(self, value, tooltip):
        spinbox = QSpinBox()
        spinbox.setRange(-100, 100)
        spinbox.setValue(value)
        spinbox.setSingleStep(1)
        spinbox.setToolTip(tooltip)
        return spinbox
        
    def _label(self, text, width=90):
        label = QLabel(text)
        if width:
            label.setFixedWidth(width)
        return label
    def _radio_button(self, text, width, checked = False):
            radio_button = QRadioButton(text)
            radio_button.setFixedWidth(width)
            if checked:
                radio_button.setChecked(checked)
            return radio_button

    def checkifinlist(self):
        decks = {item["name"]: item["id"] for item in mw.col.decks.all()}
        deck = sorted(decks.keys())
        tag = []
        for item in mw.col.tags.all():
            tag.append(item)

        if self._deck_chooser.currentText() not in deck and self._deck_chooser.currentText() != 'כל החפיסות' and self._tag_chooser.currentText() not in tag and self._tag_chooser.currentText() != '(הכל)':
            return "dmabnormal"
        elif self._deck_chooser.currentText() not in deck and self._deck_chooser.currentText() != 'כל החפיסות':
            return "dabnormal"
        elif self._tag_chooser.currentText() not in tag and self._tag_chooser.currentText() != '(הכל)':
            #showInfo(str(tag))
            return "mabnormal"
        else:
            return "ok"

    def update_checked(self):
        # showWarning(str(a))
        try:
            try:
                # showInfo(str(a))
                deforder = a["deforder"]
                defdeckconf = a["defdeck"]
                deftagconf = a["deftag"]
                defsortconf = a["defsort"]
                # _from_day = a["_from_day"]
                # _to_day = a["_to_day"]
                _from_day = 0
                _to_day = 0
                format_on = a["format_on"]
                format_off = a["format_off"]
                ptintorpdf = a["ptintorpdf"]
                ptintorxml = a["ptintorxml"]
                ptintorfile_on = a["ptintorfile_on"]
                ptintorfile_off = a["ptintorfile_off"]
                ptintorfile_doc = a["ptintorfile_doc"]
                sortqbefore_on = a["sortqbefore_on"]
                sortqbefore_off = a["sortqbefore_off"]
                numer = a["numer"]
                show_hint = a["show_hint"]
                add_deck = a["add_deck"]

                # showWarning("מהמילון")
            except Exception as e:
                CONFIG = mw.addonManager.getConfig(__name__)
                deforder = CONFIG["deforder"]
                defdeckconf = CONFIG["defdeck"]
                deftagconf = CONFIG["deftag"]
                defsortconf = 'תאריך יעד'
                # _from_day = CONFIG["_from_day"]
                # _to_day = CONFIG["_to_day"]
                _from_day = 0
                _to_day = 0
                format_on = CONFIG["format_on"]
                format_off = CONFIG["format_off"]
                ptintorpdf = CONFIG["ptintorpdf"]
                ptintorxml = CONFIG["ptintorxml"]
                ptintorfile_on = CONFIG["ptintorfile_on"]
                ptintorfile_off = CONFIG["ptintorfile_off"]
                ptintorfile_doc = CONFIG["ptintorfile_doc"]
                sortqbefore_on = CONFIG["sortqbefore_on"]
                sortqbefore_off = CONFIG["sortqbefore_off"]
                numer = CONFIG["numer"]
                show_hint = CONFIG["show_hint"]
                add_deck = CONFIG["add_deck"]
                # showWarning("מהמטא")

        except Exception as e:
            # showWarning(str(traceback.format_exc()))
            defdeckconf = 'כל החפיסות'
            deftagconf = '(הכל)'
            defsortconf = 'תאריך יעד'
            deforder = 0
            _from_day = 0
            _to_day = 0
            format_on = True
            format_off = False
            ptintorfile_on = True
            ptintorpdf = False
            ptintorxml = False
            ptintorfile_off = False
            ptintorfile_doc = False
            sortqbefore_on = True
            sortqbefore_off = False
            numer = True
            show_hint = True
            add_deck = True

            # showWarning("כלום")

        self._deck_chooser.lineEdit().setText(defdeckconf)
        self._tag_chooser.lineEdit().setText(deftagconf)
        self._sort_chooser.lineEdit().setText(defsortconf)
        self._order_chooser.setCurrentIndex(deforder)
        self._from_day.setValue(_from_day)
        self._to_day.setValue(_to_day)
        self.format_on.setChecked(format_on)
        self.format_off.setChecked(format_off)
        self.ptintorfile_on.setChecked(ptintorfile_on)
        self.ptintorpdf.setChecked(ptintorpdf)
        self.ptintorxml.setChecked(ptintorxml)
        self.ptintorfile_off.setChecked(ptintorfile_off)
        self.ptintorfile_doc.setChecked(ptintorfile_doc)
        self.sortqbefore_on.setChecked(sortqbefore_on)
        self.sortqbefore_off.setChecked(sortqbefore_off)
        self.numer.setChecked(numer)
        self.show_hint.setChecked(show_hint)
        self.add_deck.setChecked(add_deck)

def open_window():
    print_dialog = DlgPrint()
    if print_dialog.exec():
        checkifinlist = print_dialog.checkifinlist()

        if print_dialog._deck_chooser.currentText() != 'כל החפיסות':
            decks = 'deck:' + '"' + print_dialog._deck_chooser.currentText().replace('"', r'\"') + '"'
        else:
            decks = ""
        if print_dialog._tag_chooser.currentText() != '(הכל)':
            tag = ' tag:' + print_dialog._tag_chooser.currentText().replace('"', r'\"') + '* '
        else:
            tag = ""

        defdeck = print_dialog.setdefdeck
        deftag = print_dialog.setdeftag

        if defdeck.isChecked():
            setdefconf(print_dialog._deck_chooser.currentText(), "defdeck")
            b[0] = print_dialog._deck_chooser.currentText()
        if deftag.isChecked():
            setdefconf(print_dialog._tag_chooser.currentText(), "deftag")
            b[1] = print_dialog._tag_chooser.currentText()

        a.clear()
        a["deforder"] = print_dialog._order_chooser.currentIndex()
        a["defdeck"] = print_dialog._deck_chooser.currentText()
        a["deftag"] = print_dialog._tag_chooser.currentText()
        a["defsort"] = print_dialog._sort_chooser.currentText()
        a["_from_day"] = print_dialog._from_day.value()
        a["_to_day"] = print_dialog._to_day.value()
        a["format_on"] = print_dialog.format_on.isChecked()
        a["format_off"] = print_dialog.format_off.isChecked()
        a["ptintorfile_on"] = print_dialog.ptintorfile_on.isChecked()
        a["ptintorfile_off"] = print_dialog.ptintorfile_off.isChecked()
        a["ptintorfile_doc"] = print_dialog.ptintorfile_doc.isChecked()
        a["ptintorpdf"] = print_dialog.ptintorpdf.isChecked()
        a["ptintorxml"] = print_dialog.ptintorxml.isChecked()
        a["sortqbefore_on"] = print_dialog.sortqbefore_on.isChecked()
        a["sortqbefore_off"] = print_dialog.sortqbefore_off.isChecked()
        a["numer"] = print_dialog.numer.isChecked()
        a["show_hint"] = print_dialog.show_hint.isChecked()
        a["add_deck"] = print_dialog.add_deck.isChecked()
        setdefconf(print_dialog._order_chooser.currentIndex(), "deforder")
        setdefconf(print_dialog.format_on.isChecked(), "format_on")
        setdefconf(print_dialog.format_off.isChecked(), "format_off")
        setdefconf(print_dialog.ptintorfile_on.isChecked(), "ptintorfile_on")
        setdefconf(print_dialog.ptintorfile_off.isChecked(), "ptintorfile_off")
        setdefconf(print_dialog.ptintorxml.isChecked(), "ptintorxml")
        setdefconf(print_dialog.ptintorfile_doc.isChecked(), "ptintorfile_doc")
        setdefconf(print_dialog.sortqbefore_on.isChecked(), "sortqbefore_on")
        setdefconf(print_dialog.sortqbefore_off.isChecked(), "sortqbefore_off")
        setdefconf(print_dialog.numer.isChecked(), "numer")
        setdefconf(print_dialog.show_hint.isChecked(), "show_hint")
        setdefconf(print_dialog.add_deck.isChecked(), "add_deck")



        if checkifinlist == "dmabnormal":
            showWarning("חפיסה ותגית לא תקינים.")
            open_window()
        elif checkifinlist == "dabnormal":
            showWarning("שם חפיסה לא תקין.")
            open_window()
        elif checkifinlist == "mabnormal":
            showWarning("תגית לא תקינה.")
            open_window()
        elif checkifinlist == "ok":
            if print_dialog._from_day.value() != 0 or print_dialog._to_day.value() != 0:
                dou1 = "prop:due>" + str(print_dialog._from_day.value()) + " "
                dou2 = "prop:due<" + str(print_dialog._to_day.value()) + " "
            else:
                dou1 = ""
                dou2 = ""
            #showWarning(str(file))

            if decks != "" or tag != "" or dou1 != "" or dou2 != "":
                findstr = decks + tag + dou1 + dou2
            elif decks != "" and tag == "" and dou1 == "" and dou2 == "":
                findstr = '"' + decks + '"'
            elif decks == "" and tag != "" and dou1 == "" and dou2 == "":
                findstr = '"' + tag + '"'
               # findstr = '"' + decks.replace('"', r'\"') + tag.replace('"', r'\"') + '"' + dou1 + dou2
            else:
                findstr = ""
            # showInfo(findstr)
            if len(mw.col.find_cards(findstr)) == 0:
                showWarning("לא נמצאו כרטיסים תואמים לסינון")
                open_window()
            else:
                if print_dialog.ptintorfile_on.isChecked():
                    filename = str(pathlib.Path(__file__).parent.resolve())
                    file = filename + '\dshfd578242.html'
                    #showInfo(str(file))
                else:
                    type=""
                    fileappend = ""
                    if print_dialog.ptintorfile_off.isChecked():
                        type="html"
                        fileappend= " להדפסה.html"
                    elif print_dialog.ptintorfile_doc.isChecked():
                        type="docx"
                        fileappend= " להדפסה.docx"
                    elif print_dialog.ptintorpdf.isChecked():
                        type="pdf"
                        fileappend= " להדפסה.pdf"
                    elif print_dialog.ptintorxml.isChecked():
                        type="xml"
                        fileappend= " להדפסה.xml"

                    file = getSaveFile(
                        DlgPrint(),
                        "בחר מיקום",
                        "export",
                        type,
                        fileappend,
                        fname=print_dialog._deck_chooser.currentText().replace("::", "."),
                    )
                    if print_dialog.ptintorfile_doc.isChecked():
                        file = file.replace(".docx", ".html")
                    elif print_dialog.ptintorpdf.isChecked():
                        file = file.replace(".pdf", ".html")
                    elif print_dialog.ptintorxml.isChecked():
                        file = file

                if not file:
                    showWarning("לא נבחר מיקום.")
                    open_window()
                else:
                    formating = print_dialog.format_on.isChecked()#עם עיצוב או ללא עיצוב
                    ptintorfile = ""
                    if print_dialog.ptintorfile_on.isChecked():
                        ptintorfile = "printonly"#קובץ או הדפסה
                    elif print_dialog.ptintorfile_off.isChecked():
                        ptintorfile = "file"#קובץ או הדפסה
                    elif print_dialog.ptintorfile_doc.isChecked():
                        ptintorfile = "doc"#קובץ או הדפסה
                    elif print_dialog.ptintorpdf.isChecked():
                        ptintorfile = "pdf"#קובץ או הדפסה
                    elif print_dialog.ptintorxml.isChecked():
                        ptintorfile = "xml"#קובץ או הדפסה

                    deckname = print_dialog._deck_chooser.currentText()
                    sortqbefore = print_dialog.sortqbefore_on.isChecked() #סדר שאלות
                    numer = print_dialog.numer.isChecked()#מספור
                    show_hint = print_dialog.show_hint.isChecked()#מספור
                    add_deck = print_dialog.add_deck.isChecked()#מספור
                    order = print_dialog.sorts.get(print_dialog._sort_chooser.currentText())
                    ascending = print_dialog.reverse_on.isChecked()
                    create_filtered_deck = False
                    if print_dialog.create_filtered_deck.isChecked():
                        create_filtered_deck = True
                    from .printer import onPrint
                    onPrint(print_dialog, file, findstr, formating, ptintorfile, sortqbefore, numer, show_hint, add_deck, deckname, order, ascending, create_filtered_deck)

    else:
        a.clear()
        a["deforder"] = print_dialog._order_chooser.currentIndex()
        a["defdeck"] = print_dialog._deck_chooser.currentText()
        a["deftag"] = print_dialog._tag_chooser.currentText()
        a["defsort"] = print_dialog._sort_chooser.currentText()
        a["_from_day"] = print_dialog._from_day.value()
        a["_to_day"] = print_dialog._to_day.value()
        a["format_on"] = print_dialog.format_on.isChecked()
        a["format_off"] = print_dialog.format_off.isChecked()
        a["ptintorfile_on"] = print_dialog.ptintorfile_on.isChecked()
        a["ptintorfile_off"] = print_dialog.ptintorfile_off.isChecked()
        a["ptintorfile_doc"] = print_dialog.ptintorfile_doc.isChecked()
        a["ptintorpdf"] = print_dialog.ptintorpdf.isChecked()
        a["ptintorxml"] = print_dialog.ptintorxml.isChecked()
        a["sortqbefore_on"] = print_dialog.sortqbefore_on.isChecked()
        a["sortqbefore_off"] = print_dialog.sortqbefore_off.isChecked()
        a["numer"] = print_dialog.numer.isChecked()
        a["show_hint"] = print_dialog.show_hint.isChecked()
        setdefconf(print_dialog._order_chooser.currentIndex(), "deforder")
        setdefconf(print_dialog.format_on.isChecked(), "format_on")
        setdefconf(print_dialog.format_off.isChecked(), "format_off")
        setdefconf(print_dialog.ptintorfile_on.isChecked(), "ptintorfile_on")
        setdefconf(print_dialog.ptintorfile_off.isChecked(), "ptintorfile_off")
        setdefconf(print_dialog.ptintorfile_doc.isChecked(), "ptintorfile_doc")
        setdefconf(print_dialog.ptintorpdf.isChecked(), "ptintorpdf")
        setdefconf(print_dialog.ptintorxml.isChecked(), "ptintorxml")
        setdefconf(print_dialog.sortqbefore_on.isChecked(), "sortqbefore_on")
        setdefconf(print_dialog.sortqbefore_off.isChecked(), "sortqbefore_off")
        setdefconf(print_dialog.numer.isChecked(), "numer")
        setdefconf(print_dialog.show_hint.isChecked(), "show_hint")


def create_filtered_deck(_filter_string, order) :
        today_heb = GregorianDate.today().to_heb().hebrew_date_string()
        now = datetime.now().strftime('%H:%M:%S')
        f_deck_name = mw.col.decks.new_filtered("שאלות שהודפסו בתאריך: " + today_heb + " " + now)
        f_deck = mw.col.decks.current()
        f_deck['resched'] = True
        f_deck['delays'] = None
        f_deck['terms'] = [[_filter_string, 10000, 7]]
        mw.col.decks.save(f_deck)
        mw.col.sched.rebuild_filtered_deck(f_deck_name)
        mw.reset()



def setdefconf(state, confVal):
    config = mw.addonManager.getConfig(__name__)
    config[confVal] = state
    mw.addonManager.writeConfig(__name__, config)


def open_window_from_menu():
    CONFIG = mw.addonManager.getConfig(__name__)
    if b[0] == 0:
        try:
            a[0] = CONFIG["defdeck"]
        except:
            pass
    else:
        try:
            a[0] = b[0]
        except:
            pass
    if b[1] == 0:
        try:
             a[1] = CONFIG["deftag"]
        except:
            pass
    else:
        try:
            a[1] = b[1]
        except:
            pass

import pathlib

from anki.decks import DeckManager
from anki.models import ModelManager
from aqt import browser
from aqt import mw
from aqt.qt import *
from aqt.utils import getFile, showWarning

from . import import_xaml

a = []
b = [0,0]


class QHSeparationLine(QFrame):
    '''
    a horizontal separation line\n
    '''
    def __init__(self):
        super().__init__()
        self.setMinimumWidth(1)
        self.setFixedHeight(20)
        self.setFrameShape(QFrame.Shape.HLine)
        self.setFrameShadow(QFrame.Shadow.Sunken)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        

class Dlg_import_xaml(QDialog):
    def __init__(self, parent=mw):
        super(Dlg_import_xaml, self).__init__(parent)
        self.setWindowTitle('xml ייבוא משו"ת בקובץ')
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.MSWindowsFixedSizeDialogHint)

        self._xml_chooser = QPushButton(self)
        self._xml_chooser.setMaximumWidth(390)
        self._xml_chooser.setText("לחץ כאן לבחירת קובץ")
        self._xml_chooser.clicked.connect(lambda: getFile(mw, "ייבוא מXML לאנקי", cb=self.duplicateCards1, filter="פלט תוכנת חזרות (*.xml)", multi=True))
        
        self._deck_chooser = ExtendedComboBox()
        self._deck_chooser.setMaximumWidth(390)
        decks = {item["name"]: item["id"] for item in mw.col.decks.all()}
        for name in sorted(decks.keys()):
            self._deck_chooser.addItem(name, decks[name])
        self._deck_chooser.activated.connect(self._changed)

        self._model_chooser = ExtendedComboBox()
        self._model_chooser.setMaximumWidth(390)

        self.import_style = QCheckBox("ייבא גם את עיצוב התוכן(תכונה ניסיונית- אנא דווח על כל תוצאה לא צפויה)")

        models = {item["name"]: item["id"] for item in mw.col.models.all()}
        for name in sorted(models.keys()):
            self._model_chooser.addItem(name, models[name])
        self._model_chooser.activated.connect(self._changed)


        self._explanation = QLabel()
        self._explanation.setWordWrap(True)
        self._changed()
        
        self.setdefdeck = QCheckBox("הגדר כברירת מחדל")
        self.setdefmodel = QCheckBox("הגדר כברירת מחדל")
        
        ##########################################################################################
        #showWarning(str(a))
        try:
            try:
                defdeckconf = a[-2]
                defmodelconf = a[-1]
            except (IndexError, KeyError, TypeError):
                CONFIG = mw.addonManager.getConfig(__name__)
                defdeckconf = CONFIG["defdeck"]
                defmodelconf = CONFIG["defmodel"]
        except (IndexError, KeyError, TypeError):
            defdeckconf = 'בחר חפיסה'


        self._deck_chooser.lineEdit().setText(defdeckconf)
        try:
            self._model_chooser.lineEdit().setText(defmodelconf)
        except (AttributeError, NameError, TypeError):  # no editable chooser / no default model
            pass


##########################################################################################
        
        buttonBox = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttonBox.accepted.connect(self.accept)
        buttonBox.rejected.connect(self.reject)

        layout = QGridLayout()
        layout.addWidget(QLabel('\n● בחר את הקובץ או הקבצים הרצוים ואת החפיסה אליה יוכנסו השאלות:\n\n● ניתן לייבא דרך חלון זה קבצי XML שיוצאו מתוכנת החזרות "קלזכור" בלבד.\n לייבוא קבצים אחרים יש להשתמש באפשרות הייבוא הרגילה.\n\n● ניתן לבחור מספר קבצים ולייבא אותם בבת אחת.\n\n● ניתן לבצע חיפוש לחפיסה וסוג הכרטיס הרצויים.\n\n● ניתן להגדיר חפיסה וסוג כרטיס כברירת מחדל כך שבפתיחה הבאה של חלון זה\n    הם יופיעו כנבחרים. \n\n● סדר הייבוא הינו שאלה-תשובה-מקור-רמז-הוספות. כך שאם יבחר סוג כרטיס\n    שיש בו פחות מ5 שדות יחסרו חלק מהפרטים לפי הסדר מהסוף להתחלה.\n    (בדרך כלל הוספות ריק כך שמספיק 4 שדות).'), 0, 0, 1, 0)
        layout.addWidget(QHSeparationLine(), 2, 0, 1, 3)
        layout.addWidget(self._label('קובץ xml:'), 3, 0)
        layout.addWidget(self._xml_chooser, 3, 1, 1, 2)
        layout.addWidget(self._label('חפיסה:'), 4, 0)
        layout.addWidget(self._deck_chooser, 4, 1, 1, 2)
        layout.addWidget(self.setdefdeck, 5, 1)
        layout.addWidget(self._label('סוג כרטיס:'), 6, 0)
        layout.addWidget(self._model_chooser, 6, 1, 1, 2)
        layout.addWidget(self.setdefmodel, 7, 1)
        layout.addWidget(self._label('עיצוב:'), 8, 0)
        layout.addWidget(self.import_style, 8, 1, 1, 2)
        layout.addWidget(QHSeparationLine(), 9, 0, 1, 3)
        layout.addWidget(self._explanation, 10, 0, 1, 3)
        layout.addWidget(QHSeparationLine(), 11, 0, 1, 3)
        layout.addWidget(buttonBox, 12, 0, 1, 3)
        self.setLayout(layout)

    xml_file = []

    def duplicateCards1(self, a):
        Dlg_import_xaml.updatetitle(self, a)
        self.xml_file = a
        # showWarning(str(self.xml_file))

    def updatetitle(self, a):
        self._xml_chooser.setText("נבחר: {})".format(a))  

    def _label(self, text):
        label = QLabel(text)
        label.setFixedWidth(90)
        return label

    def _changed(self):
        d = 'השאלות יוכנסו לחפיסה:{0}.'.format(self._deck_chooser.currentText())
        self._explanation.setText(d)


    def retxml(self):
        return (self.xml_file)

    def checkifinlist(self):
        decks = {item["name"]: item["id"] for item in mw.col.decks.all()}
        models = {item["name"]: item["id"] for item in mw.col.models.all()}
        deck = sorted(decks.keys())
        model = sorted(models.keys())
        if self._model_chooser.currentText() not in model and self._deck_chooser.currentText() not in deck:
           return "dmabnormal"
        elif self._deck_chooser.currentText() not in deck:
           return "dabnormal"
        elif self._model_chooser.currentText() not in model:
           return "mabnormal"
        else:
            return "ok"

def open_window():
    import_xaml_dialog = Dlg_import_xaml()
    if import_xaml_dialog.exec():
        xml_file = import_xaml_dialog.xml_file
        checkifinlist = import_xaml_dialog.checkifinlist()
        deck = DeckManager.id_for_name(mw.col.decks, import_xaml_dialog._deck_chooser.currentText())
        model = ModelManager.id_for_name(mw.col.models, import_xaml_dialog._model_chooser.currentText())
        defdeck = import_xaml_dialog.setdefdeck
        defmodel = import_xaml_dialog.setdefmodel
        import_style = import_xaml_dialog.import_style.isChecked()
        if defdeck.isChecked():
            setdefconf(import_xaml_dialog._deck_chooser.currentText(), "defdeck")
            b[0] = import_xaml_dialog._deck_chooser.currentText()
        if defmodel.isChecked():
            setdefconf(import_xaml_dialog._model_chooser.currentText(), "defmodel")
            b[1] = import_xaml_dialog._model_chooser.currentText()
            
        a.clear()
        a.append(import_xaml_dialog._deck_chooser.currentText())
        a.append(import_xaml_dialog._model_chooser.currentText())

        if xml_file == [] :
            showWarning("לא נבחר קובץ")
            open_window()
        elif checkifinlist == "dmabnormal" :
            showWarning("חפיסה וסוג כרטיס לא תקינים.")
            open_window()
        elif checkifinlist == "dabnormal" :
            showWarning("שם חפיסה לא תקין.")
            open_window()
        elif checkifinlist == "mabnormal" :
            showWarning("סוג כרטיס לא תקין.")
            open_window()
        elif checkifinlist == "ok" :
            import_xaml.import_xaml(xml_file, deck, model, import_style)
    else:
        a.clear()
        a.append(import_xaml_dialog._deck_chooser.currentText())
        a.append(import_xaml_dialog._model_chooser.currentText())


def setdefconf(state, confVal):
        config = mw.addonManager.getConfig(__name__)
        config[confVal] = state
        mw.addonManager.writeConfig(__name__, config)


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

def open_window_from_menu():
    CONFIG = mw.addonManager.getConfig(__name__)
    if b[0] == 0:
        try:
            a[0] = CONFIG["defdeck"]
        except (IndexError, KeyError, TypeError):
            pass
    else:
        a[0] = b[0]
    if b[1] == 0:
        try:
            a[1] = CONFIG["defmodel"]
        except (IndexError, KeyError, TypeError):
            pass
    else:
        a[1] = b[1]

def setupMenu():
    menu = mw.form.menuCol
    a = QAction('ייבוא שו"ת מקובץ XML (קלזכור)', menu)
    menu.insertAction(mw.form.menuCol.actions()[4], a)

    a.triggered.connect(open_window)
    a.triggered.connect(open_window_from_menu)
    filename = str(pathlib.Path(__file__).parent.resolve())
    icon = QIcon(filename + "/convert.png")
    a.setIcon(icon)

setupMenu()
mw.addonManager.setConfigAction(__name__, open_window)

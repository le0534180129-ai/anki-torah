from aqt import mw
from aqt.utils import showInfo, askUser
from aqt.qt import *
from anki.hooks import addHook, wrap
from anki.utils import pointVersion
from aqt import gui_hooks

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

class DlgResetEase(QDialog):
    def __init__(self, parent=mw):
        super(DlgResetEase, self).__init__(parent)
        self.setWindowTitle("איפוס קלות")
        # self.setWindowFlags(Qt.WindowType.Dialog | Qt.AlignmentFlag.MSWindowsFixedSizeDialogHint)

        self._deck_chooser = QComboBox()
        self._deck_chooser.addItem('אוסף שלם', None)
        decks = {item["name"]:item["id"] for item in mw.col.decks.all()}
        for name in sorted(decks.keys()):
            self._deck_chooser.addItem(name, decks[name])
        self._deck_chooser.activated.connect(self._changed)

        self._operator = QComboBox()
        self._operator.addItem('שווה ל', '=')
        self._operator.addItem('פחות מ או שווה ל', '<=')
        self._operator.addItem('גדול מ או שווה ל', '>=')
        self._operator.addItem('הכל', None)
        self._operator.activated.connect(self._changed)

        self._new_ease = self._spinbox(250, '250% היא ברירת המחדל של קלות ההתחלה של Anki')
        self._old_ease = self._spinbox(130, '130% הוא הערך לכרטיסים שנתקעו באנקי "קל קשה"')
 
        self._explanation = QLabel()
        self._explanation.setWordWrap(True)
        self._changed()

        buttonBox = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttonBox.accepted.connect(self.accept)
        buttonBox.rejected.connect(self.reject)

        layout = QGridLayout()
        layout.addWidget(self._label('חפיסה: '), 0, 0)
        layout.addWidget(self._deck_chooser, 0, 1, 1, 2)
        layout.addWidget(self._label('קלות ישנה: '), 1, 0)
        layout.addWidget(self._operator, 1, 1, 1, 2)
        layout.addWidget(self._old_ease, 2, 1)
        layout.addWidget(self._label('קלות חדשה: '), 3, 0)
        layout.addWidget(self._new_ease, 3, 1)
        layout.addWidget(QHSeparationLine(), 4, 0, 1, 3)
        layout.addWidget(self._explanation, 5, 0, 1, 3)
        layout.addWidget(QLabel('<font color=red>לא ניתן לבטל פעולה זו.</font>'), 6, 0, 1, 3)
        layout.addWidget(QHSeparationLine(), 7, 0, 1, 3)
        layout.addWidget(buttonBox, 8, 0, 1, 3)
        self.setLayout(layout)

    def _spinbox(self, value, tooltip):
        spinbox = QSpinBox()
        spinbox.setRange(130, 500)
        spinbox.setValue(value)
        spinbox.setSuffix("%")
        spinbox.setSingleStep(10)
        spinbox.setToolTip(tooltip)
        spinbox.valueChanged.connect(self._changed)
        return spinbox

    def _label(self, text):
        label = QLabel(text)
        label.setFixedWidth(90)
        return label

    def _changed(self):
        old_ease_specified = self._operator.currentData() is not None
        (sql, params) = self.sql('count(*)')
        n = mw.col.db.scalar(sql, *params)
        d = 'ה{0} חפיסה'.format(self._deck_chooser.currentText()) if self._deck_chooser.currentData() else 'כל חפיסה' 
        e = 'קלות {0} {1}%'.format(self._operator.currentText(), self._old_ease.value()) if old_ease_specified else 'בכל קלות שהיא'
        s = 'לחץ על אישור כדי לשנות את הקלות ל {0}% בשביל ה {1} כרטיסים ב {2} שיש כרגע {3}.\n'.format(self.new_ease(), n, d, e)
        self._explanation.setText(s)
        self._old_ease.setEnabled(old_ease_specified)
        self._old_ease.setVisible(old_ease_specified)

    def new_ease(self):
        return self._new_ease.value()

    def sql(self, what='id'):
        predicates = []
        parameters = []
    
        # don't touch cards which have not been reviwed or already have the requested new ease.
        predicates.append('factor != 0')
        predicates.append('factor != ?')
        parameters.append(self._new_ease.value() * 10)
    
        if self._operator.currentData():
            predicates.append('factor {0} ?'.format(self._operator.currentData()))
            parameters.append(self._old_ease.value() * 10)
    
        if self._deck_chooser.currentData() is not None:
            predicates.append('did = ?')
            parameters.append(self._deck_chooser.currentData())
    
        select = 'SELECT {0} FROM cards'.format(what)
        return (select + ' WHERE ' + ' AND '.join(predicates), parameters)


def open_window():
    ease_dialog = DlgResetEase()
    if ease_dialog.exec():
        (sql, params) = ease_dialog.sql()
        num_cards = 0
        # update and flush the cards so on sync they will be gracefully updated.
        for card_id in mw.col.db.list(sql, *params):
            card = mw.col.getCard(card_id)
            card.factor = ease_dialog.new_ease() * 10
            card.flush()
            num_cards += 1
        msg = "גורם קלות של {} כרטיס{} התאפס ל {}%.".format(num_cards, "ים" if num_cards != 1 else "", ease_dialog.new_ease())
        showInfo(msg, title="אפס את הקלות")

#action = QAction("איפוס &קלות", mw)
#action.triggered.connect(open_window)
#mw.form.menuTools.addAction(action)
mw.addonManager.setConfigAction(__name__, open_window)


#def onSetupMenus(self):
#    m = getMenu(self, "&איפוס קלות")
#    if not hasattr(self, "menuView"):
#        self.menuView = m
#    m.triggered.connect(open_window)
#    a = m.addAction("איפוס &קלות")
#
#
#addHook("browser.setupMenus", onSetupMenus)

def setupMenu(browser):
    menu = browser.form.menuEdit
    menu.addSeparator()
    a = menu.addAction("איפוס &קלות")
    a.triggered.connect(open_window)
    menu.addSeparator()

addHook("browser.setupMenus", setupMenu)

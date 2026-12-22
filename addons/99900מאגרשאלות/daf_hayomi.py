import datetime
import json

from PyQt6 import QtCore, QtWidgets, QtGui
from PyQt6.QtGui import QStandardItemModel

from .config import *
from .custom_importer import *
from .import_templates import getOrCreateModels
from .repo_importer import repo_notetypes_names

ask_before_import = gc("ask_before_import")
rab_name = gc("rab_name")

#######################
# daf settings window #
#######################

class settings_dialog(QDialog):
    def __init__(self, parent=mw):
        super(settings_dialog, self).__init__(parent)
        Dialog = self
        Dialog.setObjectName("Dialog")
        Dialog.resize(299, 388)
        Dialog.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
        self.gridLayout = QtWidgets.QGridLayout(Dialog)
        self.gridLayout.setObjectName("gridLayout")
        self.daf_on = QtWidgets.QCheckBox()
        self.daf_on.setObjectName("daf_on")
        self.gridLayout.addWidget(self.daf_on, 0, 0, 1, 1)
        self.groupBox = QtWidgets.QGroupBox(Dialog)
        self.groupBox.setObjectName("groupBox")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.groupBox)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.gridLayout.addWidget(self.groupBox, 1, 0, 1, 1)
        self.groupBox_2 = QtWidgets.QGroupBox(Dialog)
        self.groupBox_2.setObjectName("groupBox_2")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.groupBox_2)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.ask_before_import = QtWidgets.QCheckBox(self.groupBox_2)
        self.ask_before_import.setObjectName("ask_before_import")
        self.gridLayout_3.addWidget(self.ask_before_import, 0, 0, 1, 1)
        self.daf_allow_dupes = QtWidgets.QCheckBox(self.groupBox_2)
        self.daf_allow_dupes.setObjectName("daf_allow_dupes")
        self.gridLayout_3.addWidget(self.daf_allow_dupes, 1, 0, 1, 1)
        self.import_to_each_profile = QtWidgets.QCheckBox(self.groupBox_2)
        self.import_to_each_profile.setObjectName("import_to_each_profile")
        self.gridLayout_3.addWidget(self.import_to_each_profile, 2, 0, 1, 1)
        self.ListView = QtWidgets.QListView(self.groupBox_2)
        self.ListView.setObjectName("ListView")
        self.gridLayout_3.addWidget(self.ListView, 3, 0, 1, 1)
        self.gridLayout.addWidget(self.groupBox_2, 2, 0, 1, 1)
        self.offset_label = QtWidgets.QLabel(self.groupBox_2)
        self.offset_label.setObjectName("offset_label")
        self.gridLayout.addWidget(self.offset_label, 4, 0, 1, 1)
        self.buttonBox = QtWidgets.QDialogButtonBox(Dialog)
        self.buttonBox.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.StandardButton.Cancel|QtWidgets.QDialogButtonBox.StandardButton.Ok)
        self.buttonBox.setObjectName("buttonBox")
        self.gridLayout.addWidget(self.buttonBox, 5, 0, 1, 1)
        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept) # type: ignore
        self.buttonBox.rejected.connect(Dialog.reject) # type: ignore
        QtCore.QMetaObject.connectSlotsByName(Dialog)
        self.rab_actions = []

        self.setup_ui()

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "הגדרות דף היומי"))
        self.daf_on.setText(_translate("Dialog", "הכנס אוטומטית שאלות לפי סדר הדף היומי"))
        self.groupBox.setTitle(_translate("Dialog", "שאלות מאת:"))
        self.groupBox_2.setTitle(_translate("Dialog", "הגדרות"))
        self.ask_before_import.setText(_translate("Dialog", "שאל בכל יום לפני הוספת השאלות"))
        self.daf_allow_dupes.setText(_translate("Dialog", "ייבא גם שאלות שכבר יובאו בעבר (עלול ליצור כפילויות)"))
        self.import_to_each_profile.setText(_translate("Dialog", "הגדר לכל פרופיל בנפרד"))
        self.offset_label.setText(_translate("Dialog", "הערה: הדף היומי מתחלף לפי הזמן שנקבע בתפריט>העדפות>תזמון>היום הבא."))
        # self.groupBox_3.setTitle(_translate("Dialog", "הגדרת תפריט מאגר"))
        # self.menu_scrollable.setText(_translate("Dialog", "רשימה נגללת"))

    def setup_ui(self):
        num = 0
        rab_names = []
        conf = load_repo_struct()["children"]
        for ch in conf:
            if ch["name"] == "שס":
                for rb in ch["children"]:
                    if not rb["name"].endswith("$")  and rb["name"] != "שאלות מהלומדים":
                        rab_names.append(rb["name"])
                break
        # rab_names = ("הרב הורביץ - מקיף", "הרב הורביץ - נקודות נחוצות", "שאלות מאתר מחודדים בפיך")
        for rab in rab_names:
            if not rab.endswith("$"):
                CheckBox = QtWidgets.QCheckBox(self.groupBox)
                CheckBox.setText(rab)
                self.rab_actions.append(CheckBox)
                self.gridLayout_2.addWidget(CheckBox, num, 0, 1, 1)
                if rab in gc("rab_name"):
                    CheckBox.setChecked(True)
                num += 1
        self.model = QStandardItemModel()
        for profile in mw.pm.profiles():
            item = QtGui.QStandardItem(profile)
            item.setCheckable(True)
            checked = True if profile in gc("profiles") else False
            check = QtCore.Qt.CheckState.Checked if checked else QtCore.Qt.CheckState.Unchecked
            item.setCheckState(check)
            self.model.appendRow(item)
        self.ListView.setModel(self.model)
        self.daf_on.setChecked(gc("daf_on"))
        self.ask_before_import.setChecked(gc("ask_before_import"))
        self.import_to_each_profile.setChecked(gc("import_to_each_profile"))
        self.daf_allow_dupes.setChecked(gc("daf_allow_dupes"))
        self.ListView.setEnabled(self.import_to_each_profile.isChecked())
        self.groupBox.setEnabled(self.daf_on.isChecked())
        self.groupBox_2.setEnabled(self.daf_on.isChecked())
        self.import_to_each_profile.toggled.connect(lambda checked: self.ListView.setEnabled(
            False) if not checked else self.ListView.setEnabled(True))

        self.daf_on.toggled.connect(lambda checked: self.groupBox.setEnabled(
            False) if not checked else self.groupBox.setEnabled(True))

        self.daf_on.toggled.connect(lambda checked: self.groupBox_2.setEnabled(
            False) if not checked else self.groupBox_2.setEnabled(True))

    def accept(self) -> None:
        global ask_before_import
        config = mw.addonManager.getConfig(__name__)
        config["daf_on"] = self.daf_on.isChecked()
        config["ask_before_import"] = self.ask_before_import.isChecked()
        ask_before_import = self.ask_before_import.isChecked()
        config["import_to_each_profile"] = self.import_to_each_profile.isChecked()
        config["daf_allow_dupes"] = self.daf_allow_dupes.isChecked()
        for checkbox in self.rab_actions:
            text = checkbox.text()
            if checkbox.isChecked():
                if text in rab_name:
                    rab_name.pop(rab_name.index(text))
                rab_name.append(text)
            else:
                if text in rab_name:
                    rab_name.pop(rab_name.index(text))
        config["rab_name"] = rab_name
        i = 0
        profiles = []
        while self.model.item(i):
            text = self.model.item(i).text()
            if self.model.item(i).checkState() == QtCore.Qt.CheckState.Checked:
                if text in profiles:
                    profiles.pop(profiles.index(text))
                profiles.append(text)
            else:
                if text in profiles:
                    profiles.pop(profiles.index(text))
            i += 1
        config["profiles"] = profiles
        mw.addonManager.writeConfig(__name__, config)
        # each_profile_init()
        init_daf()
        return super().accept()


def open_settings_dialog():
    settings_dialog().exec()


# action_open_settings_dialog = QAction()
# action_open_settings_dialog.setText("הגדרות דף היומי")
# action_open_settings_dialog.setIcon(QIcon(os.path.join(os.path.dirname(__file__), "daf_icon.png")))
# action_open_settings_dialog.triggered.connect(lambda: open_settings_dialog())
# mw.form.menuCol.addAction(action_open_settings_dialog)


##########################
# auto import daf hayomi #
##########################

from .get_todays_daf import today_daf
from datetime import datetime, timedelta
# from _aqt.hooks import profile_did_open
from aqt.gui_hooks import profile_did_open

from anki.utils import pointVersion
from aqt.utils import askUser
last_day_imported = 0


def today_with_offset(dlt: timedelta=timedelta(0)):
    """Returns the current day of anki,
     i.e. the day minus the hours set for offset"""
    # prefs = mw.col.get_preferences()
    # scheduling = prefs.scheduling.rollover
    scheduling = mw.col.conf.get("rollover", 4)
    delta = timedelta(hours=scheduling)
    d = datetime.now() - delta - dlt
    return str(d).split(" ")[0]


def import_daf():
    pages_to_import = []
    def add_file_path_to_import(mesekhta, daf):
        repo_tree = load_repo_struct()

        daf_path = "מאגר השאלות\\שס"
        for rab in (gc("rab_name") or []):
            for subject in repo_tree["children"]:
                if subject["name"] == "שס":
                    for folder in subject["children"]:
                        if folder["name"] == rab:
                            rab_path = daf_path + f"\\{rab}"
                            for masechta in folder["children"]:
                                if mesekhta in masechta["name"]:
                                    masech_path = rab_path + f'\\{masechta["name"]}'
                                    for page in masechta["children"]:
                                        if "_" + daf + ".txt" in page["name"]:
                                            pages_to_import.insert(0, masech_path + f'\\{page["name"]}')
    #today's daf
    mesekhta, daf = today_daf()
    if gc("ask_before_import"):
        import_accepted = askUser(f"הדף היומי של היום הוא {mesekhta} {daf}. האם למדת אותו כבר? ")
    else:
        # Bug fix: without the question, today's daf used to be never imported.
        import_accepted = True
    # progress = mw.progress
    # progress.start(label="מייבא שאלות דף היומי")
    allow_dupes = gc("daf_allow_dupes")
    if import_accepted:
        add_file_path_to_import(mesekhta, daf)
        for n in repo_notetypes_names:  #add notetypes if missing
            getOrCreateModels(mw.col, n)
        # dapim_from_last_import_date
    dapim = get_dapim_from_last_import_date()
    if len(dapim):
        for single_daf in reversed(dapim):
            mesekhta = " ".join(single_daf.split(" ")[:-1])
            daf = single_daf.split(" ")[-1]
            add_file_path_to_import(mesekhta, daf)
    # Bug fix: the import used to run only when there were also missed days,
    # so on a regular day today's accepted daf was never imported.
    if import_accepted or len(dapim):
        # importing
        if pages_to_import:
            importFromFolder(pages_to_import, _col=mw.col, allow_dupes=allow_dupes, daf=True)
        # update date
        if gc("import_to_each_profile"):
            wc("last_day_imported", today_with_offset(), mw.pm.name)
        else:
            wc("last_day_imported", today_with_offset(), "non_profile")

def get_dapim_from_last_import_date():
    not_imported_dapim_list = []
    try:
        if gc("import_to_each_profile"):
            date_to_add = datetime.strptime(gc("last_day_imported")[mw.pm.name], '%Y-%m-%d').date()
        else:
            date_to_add = datetime.strptime(gc("last_day_imported")["non_profile"], '%Y-%m-%d').date()
    except (KeyError, TypeError, ValueError):  # never imported yet / old string format
        return []
    while date_to_add < datetime.today().date() - timedelta(days=1): # fix comperashion
        date_to_add = date_to_add + timedelta(days=1)
        not_imported_dapim_list.append(" ".join(today_daf(date_to_add)))
        # not_imported_dapim_list.append(" ".join(today_daf(datetime.strptime("2025-09-11", '%Y-%m-%d').date())))
    if len(not_imported_dapim_list) == 0:
        return []
    daf_select_dialog = dapim_from_last_import_date_dlg(not_imported_dapim_list)
    if daf_select_dialog.exec() and len(daf_select_dialog.checked_items_list) > 0:
        # update date
        if gc("import_to_each_profile"):
            wc("last_day_imported", today_with_offset(timedelta(days=-1)), mw.pm.name)
        else:
            wc("last_day_imported", today_with_offset(timedelta(days=-1)), "non_profile")
        return daf_select_dialog.checked_items_list
        # import_daf(daf_select_dialog.checked_items_list)
    else:
        return []
def each_profile_init():
    global last_day_imported
    if mw.pm.name in gc("profiles"):
        try:
            last_day_imported = str(gc("last_day_imported")[mw.pm.name])
        except (KeyError, TypeError):
            last_day_imported = 0
        daf_hayomi_init()


def non_profile_init():
    global last_day_imported
    try:
        last_day_imported = str(gc("last_day_imported")["non_profile"])
        # last_day_imported = str(gc("last_day_imported")[mw.pm.name])
    except (KeyError, TypeError):
        last_day_imported = 0
    daf_hayomi_init()


def daf_hayomi_init():
    if gc("daf_on") and last_day_imported != today_with_offset():
        import_daf()
        # get_dapim_from_last_import_date()


def init_daf():
    if pointVersion() > 54:
        if gc("import_to_each_profile"):
            profile_did_open.append(each_profile_init)
            try:profile_did_open.remove(non_profile_init)
            except ValueError:...  # was not registered
        else:
            profile_did_open.append(non_profile_init)
            # main_window_did_init.append(non_profile_init)
            try: profile_did_open.remove(each_profile_init)
            except ValueError:...  # was not registered
    else:
        profile_did_open.append(non_profile_init)


init_daf()


class dapim_from_last_import_date_dlg(QDialog):
    def __init__(self, dapim:list):
        super(dapim_from_last_import_date_dlg, self).__init__(mw)
        self.dapim = dapim
        self._explanation = QLabel(" להלן רשימת דפים מאז הפעם האחרונה שהוספת שאלות בהתאם לדף היומי. \nבאפשרותך לסמן אתה דפים שלמדת מאז כדי לצרפם לחזרות בתוכנה.\nשים לב! עיקר התועלת בחזרות היא בסמיכות ללימוד. ולכן, אם עבר זמן רב מאז שלמדת דפים אלו מומלץ ללמוד אותם שוב לפני הוספתם לסדר החזרה.\nגם לאחר סגירת חלון זה תוכל להוסיף את השאלות באופן ידני דרך חלון מאגר השאלות.")
        self._explanation.setWordWrap(True)
        self.list_view = QListView(self)
        self.list_view.setMinimumSize(465, 200)
        self.select_all_btn = QPushButton("בחר הכל")
        self.select_all_btn.clicked.connect(self.select_all)
        self.deselect_all_btn = QPushButton("בטל בחירה להכל")
        self.deselect_all_btn.clicked.connect(self.deselect_all)
        self.model = QtGui.QStandardItemModel(self.list_view)
        for line in self.dapim:
            self.item = QtGui.QStandardItem(line)
            self.item.setCheckable(True)
            self.item.setCheckState(QtCore.Qt.CheckState.Unchecked)
            self.model.appendRow(self.item)
        for row_num in range(0, self.model.rowCount()):
            row = self.model.item(row_num)
            row.setEditable(False)
        self.list_view.setModel(self.model)
        self.list_view.clicked.connect(lambda item_index:self.on_item_clicked(item_index))
        self.list_view.doubleClicked.connect(lambda item_index:self.on_item_clicked(item_index))
        self.list_view.show()

        self.acceptButton = QPushButton("&אישור")
        self.acceptButton.clicked.connect(self.checked_items_list_update)
        self.acceptButton.clicked.connect(self.accept)
        self.rejectButton = QPushButton("&ביטול")
        self.rejectButton.clicked.connect(self.reject)

        self.buttonBox = QHBoxLayout()
        self.buttonBox.addWidget(self.deselect_all_btn)
        self.buttonBox.addWidget(self.select_all_btn)
        self.buttonBox.addStretch()
        self.buttonBox.addWidget(self.acceptButton)
        self.buttonBox.addWidget(self.rejectButton)

        self.verticalLayout = QVBoxLayout(self)
        self.verticalLayout.addWidget(self._explanation)
        self.verticalLayout.addWidget(self.list_view)
        self.verticalLayout.addLayout(self.buttonBox)
        self.setLayout(self.verticalLayout)
        self.checked_items_list = []
        self.show()

    def checked_items_list_update(self):
        for index in range(self.model.rowCount()):
            item = self.model.item(index)
            if item.checkState() == QtCore.Qt.CheckState.Checked:
                self.checked_items_list.append(item.text())

    def select_all(self):
        for index in range(self.model.rowCount()):
            item = self.model.item(index)
            item.setCheckState(QtCore.Qt.CheckState.Checked)

    def deselect_all(self):
        for index in range(self.model.rowCount()):
            item = self.model.item(index)
            item.setCheckState(QtCore.Qt.CheckState.Unchecked)

    def on_item_clicked(self, item_index:QModelIndex):
        item = self.list_view.model().item(item_index.row())
        if item.checkState() == Qt.CheckState.Checked:
            item.setCheckState(Qt.CheckState.Unchecked)
        elif item.checkState() == Qt.CheckState.Unchecked:
            item.setCheckState(Qt.CheckState.Checked)



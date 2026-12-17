import json
import webbrowser
from pathlib import Path

from PyQt6 import QtCore, QtWidgets, QtGui
from aqt.import_export.importing import import_file

from .config import *
from .custom_importer import *
from .get_todays_daf import letters_to_num
from .import_templates import repo_notetypes_names, getOrCreateModels
from .prakim_and_simanim import *

path = os.path.dirname(os.path.realpath(__file__)) + "\\מאגר השאלות"
current_directory = str(Path(__file__).parent.resolve())

def open_file() -> None:
    webbrowser.open_new(f"file://{current_directory}/repo_explain.pdf")

class repo_item(QtGui.QStandardItem):
    def __init__(self, name):
        super().__init__(name)
        self.path = ""
        self.state_changed_by_child = False
        self.state_changed_by_func = False
        self.state_change_now = False


class MyTree(QDialog):
    # noinspection PyUnresolvedReferences
    def __init__(self, parent=mw):
        super(self.__class__, self).__init__(parent)
        self.setWindowTitle("מאגר השאלות")
        self.setLayoutDirection(QtCore.Qt.LayoutDirection.RightToLeft)
        self.gridLayout = QtWidgets.QVBoxLayout(self)
        self.gridLayout.setObjectName("gridLayout")

        self.explain_label = QLabel(
            '''<div style="text-align: center;"><a href="00.com"><span style=" text-decoration: underline; color:#0000ff;">להסבר על המאגרים השונים לחץ כאן</span></a></div>''')
        self.explain_label.linkActivated.connect(open_file)
        self.label = QtWidgets.QLabel(self)
        self.label.setText("הערה: אם סימנת קובץ לייבוא ולאחר מכן שינית את החיפוש, הסימון נשמר.\nבחלוקה לפרקים, הדף האחרון בפרק משויך לפרק הבא.")

        self.filterEdit = QtWidgets.QLineEdit()
        self.filterEdit.textChanged.connect(self.onTextChanged)
        self.treeView = QtWidgets.QTreeView(self)
        self.treeView.setObjectName("treeView")
        self.treeView.header().setVisible(False)
        self.treeView.clicked.connect(lambda item_index:self.on_item_clicked(item_index))
        self.treeView.doubleClicked.connect(lambda item_index:self.on_item_double_clicked(item_index))

        self.separte_by_prakim_button = QtWidgets.QCheckBox(self)
        self.separte_by_prakim_button.setText('חלק את המאגר לפי פרקים בש"ס/ענינים בשו"ע')
        self.separte_by_prakim_button.setCheckable(True)
        self.separte_by_prakim_button.setChecked(gc("repo_separte_by_prakim"))

        self.allow_dupes = QtWidgets.QCheckBox(self)
        self.allow_dupes.setText("ייבא גם שאלות שכבר קיימות (עלול ליצור כפילויות)")
        self.allow_dupes.setCheckable(True)
        self.allow_dupes.setChecked(gc("repo_allow_dupes"))

        self.matchscope_row = QHBoxLayout()
        self.matchscope_row.setContentsMargins(0,0,0,0)
        self.matchscope_row.setSpacing(3)
        self.matchscope_row.addSpacing(3)
        self.matchscope_label = QtWidgets.QLabel()
        self.matchscope_label.setText("כפול נחשב אם:  ")
        self.matchscope_notetype = QtWidgets.QRadioButton()
        self.matchscope_notetype.setText("סוג רשומה זהה")
        self.matchscope_notetype.setCheckable(True)
        self.matchscope_notetype.setChecked(gc("matchscope_notetype"))
        self.matchscope_notetype_and_deck = QtWidgets.QRadioButton()
        self.matchscope_notetype_and_deck.setText("חפיסה וסוג רשומה זהה")
        self.matchscope_notetype_and_deck.setCheckable(True)
        self.matchscope_notetype_and_deck.setChecked(gc("matchscope_notetype_and_deck"))
        self.matchscope_row.addWidget(self.matchscope_label)
        self.matchscope_row.addWidget(self.matchscope_notetype)
        self.matchscope_row.addWidget(self.matchscope_notetype_and_deck)
        self.matchscope_row.addSpacing(110)
        self.matchscope_box = QGroupBox()
        # self.matchscope_box.setContentsMargins(0,0,0,0)
        self.matchscope_box.setLayout(self.matchscope_row)

        self.shas_or_daf_row = QHBoxLayout()
        self.shas_or_daf_row.addSpacing(3)
        self.shas_or_daf_row.setSpacing(3)
        self.shas_or_daf_row.setContentsMargins(0,0,0,0)
        self.shas_or_daf_label = QtWidgets.QLabel()
        self.shas_or_daf_label.setText('ייבא שאלות ממאגר הש"ס:  ')
        self.import_to_shas_deck = QtWidgets.QRadioButton("לחפיסת שס")
        self.import_to_shas_deck.setCheckable(True)
        self.import_to_shas_deck.setChecked(gc("import_to_shas_deck"))
        self.import_to_daf_deck = QtWidgets.QRadioButton()
        self.import_to_daf_deck.setText("לחפיסת הדף היומי")
        self.import_to_daf_deck.setChecked(gc("import_to_daf_deck"))
        self.shas_or_daf_row.addWidget(self.shas_or_daf_label)
        self.shas_or_daf_row.addWidget(self.import_to_shas_deck)
        self.shas_or_daf_row.addWidget(self.import_to_daf_deck)
        self.shas_or_daf_row.addSpacing(90)
        self.shas_or_daf_box = QGroupBox()
        # self.shas_or_daf_box.setContentsMargins(0,0,0,0)
        self.shas_or_daf_box.setLayout(self.shas_or_daf_row)

        self.check_notes_row = QHBoxLayout()
        self.check_notes_row.setSpacing(3)
        self.check_notes_row.addSpacing(3)
        self.check_notes_row.setContentsMargins(0,0,0,0)
        self.all_notes = QtWidgets.QRadioButton()
        self.all_notes.setText("ייבא את כל השאלות שבקבצים המסומנים")
        self.check_notes = QtWidgets.QRadioButton()
        self.check_notes.setText("בחר אילו שאלות ברצונך לייבא")
        self.all_notes.setChecked(gc("all_notes"))
        self.check_notes.setChecked(not gc("all_notes"))
        self.check_notes_row.addWidget(self.all_notes)
        self.check_notes_row.addWidget(self.check_notes)
        self.check_notes_box = QGroupBox()
        # self.check_notes_box.setContentsMargins(0,0,0,0)
        self.check_notes_box.setLayout(self.check_notes_row)

        self.labe2 = QtWidgets.QLabel(self)
        self.labe2.setText('<div style="text-align: center;"><span style="color: rgb(255, 0, 4);">--המאגר מיועד אך ורק לחזרה לאחר שהנושא נלמד היטב--</span></div>'+'<div style="text-align: center;"><span style="color: rgb(255, 0, 4);">--השאלות לא עברו הגהה ואין לסמוך עליהן למעשה--</span></div>')

        self.gridLayout.setSpacing(0)
        self.gridLayout.addWidget(self.explain_label)
        self.gridLayout.addWidget(self.label)
        self.gridLayout.addWidget(self.filterEdit)
        self.gridLayout.addWidget(self.treeView)
        self.gridLayout.addWidget(self.separte_by_prakim_button)
        self.gridLayout.addWidget(self.allow_dupes)
        self.gridLayout.addWidget(self.matchscope_box)
        self.gridLayout.addWidget(self.shas_or_daf_box)
        self.gridLayout.addWidget(self.check_notes_box)
        self.gridLayout.addWidget(self.labe2)
        self.model = QStandardItemModel()
        self.model.itemChanged.connect(lambda a: self.selected_recursive(a))
        self.proxyModel = QtCore.QSortFilterProxyModel(self)
        self.proxyModel.setRecursiveFilteringEnabled(True)
        self.proxyModel.setAutoAcceptChildRows(True)
        self.proxyModel.setFilterKeyColumn(0)
        self.proxyModel.setSourceModel(self.model)
        self.treeView.setModel(self.proxyModel)

        self.daf_dialog = QPushButton("&ייבוא אוטומטי לפי הדף היומי")
        from .daf_hayomi import open_settings_dialog
        self.daf_dialog.clicked.connect(lambda: open_settings_dialog())
        self.acceptButton = QPushButton("&אישור")
        self.acceptButton.clicked.connect(self.accept)
        self.rejectButton = QPushButton("&ביטול")
        self.rejectButton.clicked.connect(self.reject)
        self.button_box = QHBoxLayout()
        self.button_box.addWidget(self.daf_dialog)
        self.button_box.addStretch()
        self.button_box.addWidget(self.acceptButton)
        self.button_box.addWidget(self.rejectButton)

        # self.buttonBox = QtWidgets.QDialogButtonBox(self)
        # self.buttonBox.setOrientation(QtCore.Qt.Orientation.Horizontal)
        # self.buttonBox.setStandardButtons(
        #     QtWidgets.QDialogButtonBox.StandardButton.Cancel | QtWidgets.QDialogButtonBox.StandardButton.Ok)
        # self.buttonBox.setObjectName("buttonBox")
        self.gridLayout.addLayout(self.button_box)
        # self.gridLayout.addWidget(self.buttonBox)
        self.filterEdit.setFocus()
        self.resize(270, 500)
        # self.buttonBox.accepted.connect(self.accept)  # type: ignore
        # self.buttonBox.rejected.connect(self.reject)  # type: ignore
        self.pages_to_import = []
        self.onLoadSettings()

        self.separte_by_prakim_button.clicked.connect(self.separte_by_prakim_)

    def separte_by_prakim_(self, first_run = False):
        if not self.separte_by_prakim_button.isChecked() and not first_run:
            # self.model.clear()
            # self.onLoadSettings()
            for row_num in range(0, self.model.rowCount()):
                item1 = self.model.item(row_num)
                if item1.text() in ("שס", "משנה ברורה", "שו''ע"):
                    for rav_num in range(0, item1.rowCount()):
                        rav: QStandardItem = item1.child(rav_num)
                        for masechet_num in range(0, rav.rowCount()):
                            masehet_item: QStandardItem = rav.child(masechet_num)
                            if hasattr(masehet_item, "childs_moved"):
                                for perek_or_daf_num in range(0, masehet_item.rowCount()):
                                    perek_or_daf_item: QStandardItem = masehet_item.child(0)
                                    perek_or_daf_row: QStandardItem = masehet_item.takeRow(perek_or_daf_item.row())[0]
                                    dapim = []
                                    while (daf_num := perek_or_daf_row.rowCount()) > 0:
                                        daf_item: QStandardItem = perek_or_daf_row.child(daf_num-1)
                                        dapim.append(perek_or_daf_row.takeRow(daf_item.row()))
                                    def sort_by_daf(daf):
                                        return letters_to_num(daf[0].text().split(" ")[-1])
                                    dapim.sort(key=sort_by_daf)
                                    for d in dapim:
                                        masehet_item.appendRow(d)
            return

        for row_num in range(0, self.model.rowCount()):
            item1 = self.model.item(row_num)
            if item1.text() == "שס":
                for rav_num in range(0, item1.rowCount()):
                    rav: QStandardItem = item1.child(rav_num)
                    for masechet_num in range(0, rav.rowCount()):
                        masehet_item: QStandardItem = rav.child(masechet_num)
                        masechet = masehet_item.text()[2:].split(" (")[0]
                        if shas.get(masechet):
                            masehet_item.childs_moved = True
                            current_child_rows =[]
                            for perek_or_daf_num in range(0, masehet_item.rowCount()):
                                if (row_child:=masehet_item.child(perek_or_daf_num)) is not None:
                                    current_child_rows.append(row_child)
                            def sort_by_daf(daf):
                                return letters_to_num(daf.text().split(" ")[-1])
                            current_child_rows.sort(key=sort_by_daf, reverse=True)
                            for perek, daf in reversed(shas.get(masechet).items()):
                                new_item = repo_item(perek)
                                new_item.setEditable(False)
                                new_item.setCheckable(True)
                                new_item.path = ""
                                masehet_item.insertRow(0, new_item)
                                daf_num = letters_to_num(daf)
                                while True:
                                    if len(current_child_rows) > 0 and sort_by_daf(current_child_rows[0]) >= daf_num:
                                        daf_to_move = masehet_item.takeRow(current_child_rows.pop(0).row())
                                        new_item.insertRow(0, daf_to_move)
                                    else:
                                        break
                                if new_item.rowCount()==0:
                                    masehet_item.removeRow(new_item.row())
                                if not first_run:
                                    child_checked = False
                                    child_unchecked = False
                                    for row in range(0, new_item.rowCount()):
                                        if new_item.child(row).checkState() == Qt.CheckState.Checked:
                                            child_checked = True
                                        elif new_item.child(row).checkState() == Qt.CheckState.Unchecked:
                                            child_unchecked = True
                                        elif new_item.child(row).checkState() == Qt.CheckState.PartiallyChecked:
                                            child_checked = True
                                            child_unchecked = True
                                            break
                                        if child_checked and child_unchecked:
                                            break
                                    new_item.state_changed_by_func = True
                                    if child_checked and not child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.Checked)
                                    elif not child_checked and child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.Unchecked)
                                    elif child_checked and child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.PartiallyChecked)
                                    if type(new_item.parent()) == repo_item:
                                        new_item.parent().state_changed_by_child = True
            elif item1.text() == "שו''ע":
                for rav_num in range(0, item1.rowCount()):
                    rav: QStandardItem = item1.child(rav_num)
                    for masechet_num in range(0, rav.rowCount()):
                        masehet_item: QStandardItem = rav.child(masechet_num)
                        masehet_item.childs_moved = True
                        masechet = masehet_item.text().split(" (")[0]
                        if shua.get(masechet):
                            current_child_rows = []
                            for perek_or_daf_num in range(0, masehet_item.rowCount()):
                                if (row_child := masehet_item.child(perek_or_daf_num)) is not None:
                                    current_child_rows.append(row_child)
                            def sort_by_daf(daf):
                                return letters_to_num(daf.text().replace("סימן ","").split(" ")[0])
                            current_child_rows.sort(key=sort_by_daf, reverse=True)
                            for perek, daf in reversed(shua.get(masechet).items()):
                                new_item = repo_item(perek)
                                new_item.setEditable(False)
                                new_item.setCheckable(True)
                                new_item.path = ""
                                masehet_item.insertRow(0, new_item)
                                daf_num = letters_to_num(daf)
                                while True:
                                    if len(current_child_rows) > 0 and sort_by_daf(current_child_rows[0]) >= daf_num:
                                        daf_to_move = masehet_item.takeRow(current_child_rows.pop(0).row())
                                        new_item.insertRow(0, daf_to_move)
                                    else:
                                        break
                                if new_item.rowCount()==0:
                                    masehet_item.removeRow(new_item.row())
                                if not first_run:
                                    child_checked = False
                                    child_unchecked = False
                                    for row in range(0, new_item.rowCount()):
                                        if new_item.child(row).checkState() == Qt.CheckState.Checked:
                                            child_checked = True
                                        elif new_item.child(row).checkState() == Qt.CheckState.Unchecked:
                                            child_unchecked = True
                                        elif new_item.child(row).checkState() == Qt.CheckState.PartiallyChecked:
                                            child_checked = True
                                            child_unchecked = True
                                            break
                                        if child_checked and child_unchecked:
                                            break
                                    new_item.state_changed_by_func = True
                                    if child_checked and not child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.Checked)
                                    elif not child_checked and child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.Unchecked)
                                    elif child_checked and child_unchecked:
                                        new_item.setCheckState(Qt.CheckState.PartiallyChecked)
                                    if type(new_item.parent()) == repo_item:
                                        new_item.parent().state_changed_by_child = True
            elif item1.text() == "משנה ברורה":
                for rav_num in range(0, item1.rowCount()):
                    rav: QStandardItem = item1.child(rav_num)
                    for masechet_num in range(0, rav.rowCount()):
                        masehet_item: QStandardItem = rav.child(masechet_num)
                        masehet_item.childs_moved = True
                        current_child_rows =[]
                        for perek_or_daf_num in range(0, masehet_item.rowCount()):
                            if (row_child:=masehet_item.child(perek_or_daf_num)) is not None:
                                current_child_rows.append(row_child)
                        def sort_by_daf(daf):
                            return letters_to_num(daf.text().split(" ")[1])
                        current_child_rows.sort(key=sort_by_daf, reverse=True)
                        # showText(str(current_child_rows))
                        added_prakim = []
                        for perek, daf in reversed(shua['אורח חיים'].items()):
                            daf_num = letters_to_num(daf)
                            if len(current_child_rows) == 0 or len(current_child_rows) > 0 and sort_by_daf(current_child_rows[0]) < daf_num:
                                continue
                            new_item = repo_item(perek)
                            new_item.setEditable(False)
                            new_item.setCheckable(True)
                            new_item.path = ""
                            masehet_item.insertRow(0, new_item)
                            added_prakim.append(perek)
                            while sort_by_daf(current_child_rows[0]) >= daf_num:
                                daf_to_move = masehet_item.takeRow(current_child_rows.pop(0).row())
                                new_item.insertRow(0, daf_to_move)
                                if len(current_child_rows) == 0:
                                    break
                            if new_item.rowCount() == 0:
                                masehet_item.removeRow(new_item.row())
                            if not first_run:
                                child_checked = False
                                child_unchecked = False
                                for row in range(0, new_item.rowCount()):
                                    if new_item.child(row).checkState() == Qt.CheckState.Checked:
                                        child_checked = True
                                    elif new_item.child(row).checkState() == Qt.CheckState.Unchecked:
                                        child_unchecked = True
                                    elif new_item.child(row).checkState() == Qt.CheckState.PartiallyChecked:
                                        child_checked = True
                                        child_unchecked = True
                                        break
                                    if child_checked and child_unchecked:
                                        break
                                new_item.state_changed_by_func = True
                                if child_checked and not child_unchecked:
                                    new_item.setCheckState(Qt.CheckState.Checked)
                                elif not child_checked and child_unchecked:
                                    new_item.setCheckState(Qt.CheckState.Unchecked)
                                elif child_checked and child_unchecked:
                                    new_item.setCheckState(Qt.CheckState.PartiallyChecked)
                                if type(new_item.parent()) == repo_item:
                                    new_item.parent().state_changed_by_child = True


    @QtCore.pyqtSlot(str)
    def onTextChanged(self, text):
        self.proxyModel.setFilterRegularExpression(text)
        if text != "":
            self.treeView.expandAll()
        else:
            self.treeView.collapseAll()

    def open_file(self, filename) -> None:
        import_file(mw, filename)


    def create_tree(self, conf, current_path="מאגר השאלות", root_menu=None):
        # global path
        if type(conf) == list:
            for i in conf:
                self.create_tree(i, current_path=current_path, root_menu=root_menu)
        elif conf["type"] == "directory":
            name = conf["name"]
            if conf["name"].endswith("$"):
                name = conf["name"][:-1]
            item = repo_item(name.replace("%"," "))
            item.setEditable(False)
            item.setCheckable(True)
            item.path = ""

            # item.setAutoTristate(False)
            # item.setUserTristate(False)

            root_menu.appendRow(item)
            current_path = current_path + "\\" + conf["name"]
            self.create_tree(conf['children'], current_path=current_path, root_menu=item)

        elif conf['type'] == "file":
            # if conf["name"][-5:] == ".apkg":
            if conf["name"][-4:] == ".txt":
                file_path = current_path + "\\" + conf["name"]
                item = repo_item(conf["name"][:-4].replace("_", " "))
                item.path = file_path
                item.setEditable(False)
                item.setCheckable(True)
                item.setCheckState(QtCore.Qt.CheckState.Unchecked)
                root_menu.appendRow(item)

    def onLoadSettings(self):
        conf = load_repo_struct()
        self.create_tree(conf["children"], root_menu=self.model)
        if self.separte_by_prakim_button.isChecked():
            self.separte_by_prakim_(first_run = True)

    def selected_recursive(self, item: repo_item, changed_by_click=True):

        if changed_by_click:
            item.state_change_now = True
        item_state = item.checkState()
        if item.state_changed_by_child:
            item.state_changed_by_child = False
            # if state == Qt.CheckState.PartiallyChecked:
            child_checked = False
            child_unchecked = False
            for row in range(0, item.rowCount()):
                if item.child(row).checkState() == Qt.CheckState.Checked:
                    child_checked = True
                elif item.child(row).checkState() == Qt.CheckState.Unchecked:
                    child_unchecked = True
                elif item.child(row).checkState() == Qt.CheckState.PartiallyChecked:
                    child_checked = True
                    child_unchecked = True
                    break
                if child_checked and child_unchecked:
                    break
            item.state_changed_by_func = True
            if child_checked and not child_unchecked:
                item.setCheckState(Qt.CheckState.Checked)
            elif not child_checked and child_unchecked:
                item.setCheckState(Qt.CheckState.Unchecked)
            elif child_checked and child_unchecked:
                item.setCheckState(Qt.CheckState.PartiallyChecked)
            if type(item.parent()) == repo_item:
                item.parent().state_changed_by_child = True
                self.selected_recursive(item.parent(), False)
            return

        # elif item.state_changed_by_func:
        #     item.state_changed_by_func = False
        #     return
        # self.treeView.model().sourceModel().itemFromIndex(item.index()).state_change_now = True


        if item.path != "":
            if item_state == Qt.CheckState.Checked:
                self.pages_to_import.append(item.path)
            else:
                self.pages_to_import.pop(self.pages_to_import.index(item.path))

        repo_filter = self.proxyModel.filterRegularExpression().pattern()
        for row in range(0, item.rowCount()):
            # showText(str((item.child(row).text())))
            if len(repo_filter) > 0:
                if repo_filter in item.child(row).text():
                    if item_state == Qt.CheckState.Checked:
                            item.child(row).setCheckState(Qt.CheckState.Checked)
                    elif item_state == Qt.CheckState.Unchecked:
                        item.child(row).setCheckState(Qt.CheckState.Unchecked)
            else:
                if item_state == Qt.CheckState.Checked:
                        item.child(row).setCheckState(Qt.CheckState.Checked)
                elif item_state == Qt.CheckState.Unchecked:
                    item.child(row).setCheckState(Qt.CheckState.Unchecked)

        # מכאן אמור לעבוד כדי לשנות את האב. הבעיה בזה שברגע שלוחצים וי על נושא מסומן רק התת נושא הראשון ולא כל הבאים אחריו ()
        parent = item.parent()
        if type(parent) == repo_item:
            parent.state_changed_by_child = True
            self.selected_recursive(parent, False)
            # parent.setCheckState(Qt.CheckState.PartiallyChecked)

    def on_item_clicked(self, item_index:QModelIndex):
        index = self.treeView.model().mapToSource(item_index)
        item = self.treeView.model().sourceModel().itemFromIndex(index)
        if hasattr(item, "state_change_now") and item.state_change_now:
            item.state_change_now = False
            return
        if self.treeView.isExpanded(item_index):
            self.treeView.collapse(item_index)
        else:
            self.treeView.expand(item_index)


    def on_item_double_clicked(self, item_index:QModelIndex):
        index = self.treeView.model().mapToSource(item_index)
        item = self.treeView.model().sourceModel().itemFromIndex(index)
        if item.path != "":
            # showText(item.path)
            if item.checkState() == Qt.CheckState.Checked:
                item.setCheckState(Qt.CheckState.Unchecked)
            elif item.checkState() == Qt.CheckState.Unchecked:
                item.setCheckState(Qt.CheckState.Checked)


    def accept(self) -> None:
        config = mw.addonManager.getConfig(__name__)
        separte_by_prakim = self.separte_by_prakim_button.isChecked()
        allow_dupes = 2 if self.allow_dupes.isChecked() else 1
        matchscope = 0 if self.matchscope_notetype.isChecked() else 1
        daf = self.import_to_daf_deck.isChecked()
        config["repo_allow_dupes"] = self.allow_dupes.isChecked()
        config["repo_separte_by_prakim"] = self.separte_by_prakim_button.isChecked()
        config["matchscope_notetype"] = self.matchscope_notetype.isChecked()
        config["matchscope_notetype_and_deck"] = self.matchscope_notetype_and_deck.isChecked()
        config["import_to_shas_deck"] = self.import_to_shas_deck.isChecked()
        config["import_to_daf_deck"] = self.import_to_daf_deck.isChecked()
        config["all_notes"] = self.all_notes.isChecked()
        mw.addonManager.writeConfig(__name__, config)
        # progress = mw.progress
        # progress.start(label="מייבא קבצי מאגר")
        if self.all_notes.isChecked():
            for n in repo_notetypes_names:
                getOrCreateModels(mw.col, n)
            # progress.update("מחלץ קבצים")
            if len(self.pages_to_import) > 0:
                importFromFolder(self.pages_to_import, _col=mw.col, allow_dupes=allow_dupes, daf=daf, matchscope=matchscope, progress=None, separte_by_prakim =separte_by_prakim)
        else:
            short_col_name = "temp_for_repo_import"
            name = tmpdir() + "\\" + f"{short_col_name}"
            colpath = name + "\\collection.anki2"
            if not os.path.exists(name):
                os.mkdir(name)
            try:
                mw.temp_col = Collection(colpath)
            except Exception as e:
                from .errlog import log_error
                log_error("opening the temporary collection")
                showText(str(e.args))
                return  # Bug fix: used to continue and crash on the missing mw.temp_col
            # mw.temp_col.remove_notes(mw.temp_col.find_notes(""))
            mw.temp_col.decks.remove(d["id"] for d in mw.temp_col.decks.all())
            for n in repo_notetypes_names: #add notetypes if missing
                getOrCreateModels(mw.temp_col, n)
            if len(self.pages_to_import) > 0:
                importFromFolder(self.pages_to_import, mw.temp_col, col_path=colpath, allow_dupes=allow_dupes, daf=daf, matchscope=matchscope, separte_by_prakim=separte_by_prakim)
        self.pages_to_import = []
        # The import now runs in the background with its own progress bar (see importFromFolder),
        # so the old mw.progress.finish() here would close that bar too early.
        return super().accept()


def openMyTree():
    MyTree().exec()


mw.form.menuCol.addSeparator()
action_open_settings_dialog = QAction()
action_open_settings_dialog.setText("מאגר השאלות")
action_open_settings_dialog.setIcon(QIcon(os.path.join(os.path.dirname(__file__), "inventory_2.png")))
# noinspection PyUnresolvedReferences
action_open_settings_dialog.triggered.connect(lambda: openMyTree())
mw.form.menuCol.addAction(action_open_settings_dialog)


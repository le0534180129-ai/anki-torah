import aqt.browser.browser
import aqt.fields
from anki.decks import DeckId
from anki.models import NotetypeId
from aqt import browser, gui_hooks
from aqt import mw
from aqt import addons
from aqt.browser import SidebarTreeView, SidebarStage
from aqt.reviewer import Reviewer
from aqt.utils import showInfo, qconnect
from aqt.qt import *
import webbrowser
import pathlib
from .decktorani import testFunction, alert
from anki.hooks import addHook, wrap
from aqt.utils import tr
from aqt.fields import FieldDialog
import sys



##remove actions from menus
mw.form.menuEdit.removeAction(mw.form.actionUndo)
mw.form.menuCol.removeAction(mw.form.actionExit)
mw.form.menuCol.removeAction(mw.form.action_create_backup)
mw.form.menuTools.removeAction(mw.form.actionStudyDeck)
mw.form.menuTools.removeAction(mw.form.actionCreateFiltered)
mw.form.menuTools.removeAction(mw.form.actionFullDatabaseCheck)
mw.form.menuTools.removeAction(mw.form.actionCheckMediaDatabase)
mw.form.menuTools.removeAction(mw.form.actionEmptyCards)
mw.form.menuTools.removeAction(mw.form.actionNoteTypes)
mw.form.menuTools.removeAction(mw.form.actionAdd_ons)
mw.form.menuTools.removeAction(mw.form.actionPreferences)

#add new action to file menu
edit_menu = mw.form.menuCol
action = mw.form.actionUndo
edit_menu.addAction(action)
action = mw.form.actionRedo
filename = str(pathlib.Path(__file__).parent.resolve())
icon = QIcon(filename + "/redo.png")
mw.form.actionRedo.setIcon(icon)
edit_menu.addAction(action)
sync_action = QAction(mw)
sync_action.setText(u"סינכרון")
sync_action.setIcon(QIcon(filename + "/sync.png"))
sync_action.triggered.connect(mw.onSync)
#mw.form.menuCol.addAction(sync_action)
mw.form.menuCol.insertAction(mw.form.menuCol.actions()[1], sync_action)

action_create_backup = mw.form.action_create_backup
mw.form.menuCol.insertAction(mw.form.menuCol.actions()[1], action_create_backup)


mw.form.menuCol.addAction(mw.form.actionAdd_ons)
icon = QIcon(filename + "/addon.png")
mw.form.actionAdd_ons.setIcon(icon)
mw.form.menuCol.addAction(mw.form.actionPreferences)

#יצירת תפריט כלי מאגר
mw.addon_col_menu = QMenu((u"&כלי מאגר"), mw)
icon = QIcon(filename + "/coltool.png")
mw.addon_col_menu.setIcon(icon)
mw.form.menuCol.insertMenu(
    mw.form.menuTools.menuAction(), mw.addon_col_menu)
mw.addon_col_menu.addAction(mw.form.actionFullDatabaseCheck)
mw.addon_col_menu.addAction(mw.form.actionCheckMediaDatabase)
icon = QIcon(filename + "/madiacheck.png")
mw.form.actionCheckMediaDatabase.setIcon(icon)
mw.addon_col_menu.addAction(mw.form.actionEmptyCards)
icon = QIcon(filename + "/empty.png")
mw.form.actionEmptyCards.setIcon(icon)
#הוספת אפשרות לחפיסות תורניות ריקות
action = QAction("הוסף חפיסות תורניות ריקות מסודרות", mw)
qconnect(action.triggered, testFunction)
qconnect(action.triggered, alert)
filename = str(pathlib.Path(__file__).parent.resolve())
icon = QIcon(filename + "/decktorany.png")
action.setIcon(icon)
mw.addon_col_menu.addAction(action)
action = QAction("נהל סוגי רשומות", mw)
qconnect(action.triggered, mw.onNoteTypes)
filename = str(pathlib.Path(__file__).parent.resolve())
icon = QIcon(filename + "/manage.png")
action.setIcon(icon)
mw.addon_col_menu.addAction(action)

#מחיקת תפריטי כלים ועריכה
mw.form.menuEdit.deleteLater()
mw.form.menuTools.deleteLater()
################################################################mw.form.menuTools.deleteLater()

#################
####מסך דפדוף####
#################

#מחיקת כפתורים מתפריטי מסך הדפדוף
def setupMenu(browser):
    menu = browser.form.menuEdit
    browser.form.menuEdit.setTitle("קובץ")
    action = browser.form.action_toggle_mode
    a = menu.removeAction(action)
    menu.addSeparator() 
    action = browser.form.actionManage_Note_Types
    menu.addAction(action)   
    menu.addSeparator() 
#    action = browser.form.actionSidebarFilter
#    a = menu.removeAction(action)
    #############
    menu = browser.form.menu_Help
    action = browser.form.actionGuide
    a = menu.removeAction(action)
    #############
 ##  menu = browser.form.menu_Cards
 #   menu = browser.form.menuEdit
 #   action = browser.form.action_toggle_mode
 #   a = menu.removeAction(action)
 #   action = browser.form.actionSidebarFilter
 #   a = menu.removeAction(action)
 #   action = browser.form.actionSidebar
 #   a = menu.removeAction(action)
 #   action = browser.form.actionNote
 #   a = menu.removeAction(action)
 #   action = browser.form.actionCardList
 #   a = menu.removeAction(action)
 #   #############    
    menu = browser.form.menuJump
    browser.form.menuJump.setTitle("עבור אל")
    action = browser.form.actionFind
    a = menu.removeAction(action)
    action = browser.form.actionSidebarFilter
    a = menu.removeAction(action)
    action = browser.form.actionSidebar
    a = menu.removeAction(action)
    action = browser.form.actionNote
    a = menu.removeAction(action)
    action = browser.form.actionCardList
    a = menu.removeAction(action)
    #############
    menu = browser.form.menu_Notes
    action = browser.form.actionFindDuplicates
    a = menu.removeAction(action)
    action = browser.form.actionFindReplace
    a = menu.removeAction(action)
    action = browser.form.actionManage_Note_Types
    a = menu.removeAction(action)    
    #############
    browser.form.menu_Help.setTitle("חיפוש והחלפה")
    menu = browser.form.menu_Help
    menu.addSeparator() 
    action = browser.form.actionFindDuplicates
    a = menu.addAction(action)
    action = browser.form.actionFindReplace
#    action.setTitle("חיפוש והחלפה")
    a = menu.addAction(action)

addHook("browser.setupMenus", setupMenu)

#הגדרת סרגל הצד בדפדוף בצד ימין
def setupSidebarRight(self,_old) -> None:
    dw = self.sidebarDockWidget = QDockWidget(tr.browsing_sidebar(), self)
    dw.setFeatures(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
    dw.setObjectName("Sidebar")
    dock_area = (
        Qt.DockWidgetArea.RightDockWidgetArea
        if self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        else Qt.DockWidgetArea.LeftDockWidgetArea
    )
    dw.setAllowedAreas(dock_area)

    self.sidebar = SidebarTreeView(self)
    self.sidebarTree = self.sidebar  # legacy alias
    dw.setWidget(self.sidebar)
    qconnect(
        self.form.actionSidebarFilter.triggered,
        self.focusSidebarSearchBar,
    )
    grid = QGridLayout()
    grid.addWidget(self.sidebar.searchBar, 0, 0)
    grid.addWidget(self.sidebar.toolbar, 0, 1)
    grid.addWidget(self.sidebar, 1, 0, 1, 2)
    grid.setContentsMargins(0, 0, 0, 0)
    grid.setSpacing(0)
    w = QWidget()
    w.setLayout(grid)
    dw.setWidget(w)
    self.sidebarDockWidget.setFloating(False)

    self.sidebarDockWidget.setTitleBarWidget(QWidget())
    self.addDockWidget(dock_area, dw)

    # schedule sidebar to refresh after browser window has loaded, so the
    # UI is more responsive
    self.mw.progress.timer(10, self.sidebar.refresh, False)
    #for stage in SidebarStage:
    #    showInfo(str(SidebarStage))


# aqt.browser.browser.Browser.setupSidebar = wrap(aqt.browser.browser.Browser.setupSidebar, setupSidebarRight, "around")


from aqt.filtered_deck import FilteredDeckConfigDialog
from anki.scheduler.base import FilteredDeckForUpdate
import anki

# תרגום  Filtered Deck לחפיסה מסוננת

def load_deck_and_show(self, deck: FilteredDeckForUpdate) -> None:
    deck.name = deck.name.replace("Filtered Deck", "חפיסה מסוננת")
    self.deck = deck
    self._load_deck()
    self.show()
FilteredDeckConfigDialog.load_deck_and_show = wrap(FilteredDeckConfigDialog.load_deck_and_show, load_deck_and_show)


def loadField1(self : aqt.fields.FieldDialog, idx: int, _old=None) -> None:
    f = self.form
    f.plainTextByDefault.setVisible(False)

aqt.fields.FieldDialog.loadField = wrap(aqt.fields.FieldDialog.loadField, loadField1, "after")
# aqt.forms.preferences.Ui_Preferences.ignore_accents_in_search
def hide_ignore_accents_in_search(self:aqt.preferences.Preferences):
    self.form.ignore_accents_in_search.setVisible(False)

aqt.preferences.Preferences.setup_collection = wrap(aqt.preferences.Preferences.setup_collection, hide_ignore_accents_in_search)


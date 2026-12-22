import aqt.fields
from PyQt6 import QtCore
from anki.hooks import addHook
from aqt import mw, gui_hooks
from aqt.qt import *
from aqt.theme import theme_manager
from aqt.utils import showText


def is_night_mode():
    return theme_manager.night_mode

night_mode_on = is_night_mode


def menu_style(m):
    try:
        m.setWindowFlags(
            m.windowFlags() | QtCore.Qt.WindowType.FramelessWindowHint
        )
        m.setWindowFlags(
            m.windowFlags() | QtCore.Qt.WindowType.NoDropShadowWindowHint
        )
        m.setAttribute(QtCore.Qt.WidgetAttribute.WA_TranslucentBackground)
    except (AttributeError, RuntimeError):  # menu missing or already deleted
        pass



menu_style(mw.form.menuCol)
menu_style(mw.form.menuEdit)
menu_style(mw.form.menuTools)
menu_style(mw.form.menuCol)
menu_style(mw.form.menuqt_accel_view)
menu_style(mw.form.menuHelp)
menu_style(mw.addon_col_menu)

mw.form.menuqt_accel_view.setTitle("גודל תצוגה")


def borwser_menu_style(browser):
    menu_style(browser.form.menuEdit)
    menu_style(browser.form.menu_Cards)
    menu_style(browser.form.menu_Notes)
    menu_style(browser.form.menuJump)
    menu_style(browser.form.menu_Help)
    menu_style(browser.form.menuFlag)
    menu_style(browser.form.menuqt_accel_view)
    menu_style(browser.form.menuLayout)
    # browser.form.menuEdit.setIcon(QIcon(images + "/icon.png"))
    # browser.form.menuEdit.setTitle("213456")


def table_context_menu(m):
    menu = QMenu()
    menu_style(menu)


addHook("browser.setupMenus", table_context_menu)


# aqt.browser.table.table._on_context_menu = wrap(aqt.browser.table.table._on_context_menu, table_context_menu, "after")

def on_context_menu_event(web, menu):
    menu_style(menu)


def Deck_menu_event(menu, web):
    menu_style(menu)


def ssDeck_menu_event(w, menu, e, r):
    menu_style(menu)


def setup_hooks():
    addHook('AnkiWebView.contextMenuEvent', on_context_menu_event)
    addHook('EditorWebView.contextMenuEvent', on_context_menu_event)
    # addHook("browser.setupMenus", on_context_menu_event)
    addHook("browser.setupMenus", borwser_menu_style)
    # addHook("PyQt5.QtWidgets.QMenu.QMenu.__init__", on_context_menu_event)
    addHook("browser.onContextMenu", on_context_menu_event)
    addHook("showDeckOptions", Deck_menu_event)
    gui_hooks.reviewer_will_show_context_menu.append(on_context_menu_event)
    gui_hooks.add_cards_will_show_history_menu.append(on_context_menu_event)
    gui_hooks.browser_header_will_show_context_menu.append(Deck_menu_event)
    gui_hooks.browser_sidebar_will_show_context_menu.append(ssDeck_menu_event)
    gui_hooks.browser_will_show_context_menu.append(on_context_menu_event)
    #  gui_hooks.deck_browser_will_show_options_menu.append(on_context_menu_event)
    gui_hooks.editor_will_show_context_menu.append(on_context_menu_event)
    gui_hooks.reviewer_will_show_context_menu.append(on_context_menu_event)
    gui_hooks.webview_will_show_context_menu.append(on_context_menu_event)


setup_hooks()


def new_menu_style():
    if night_mode_on():
        return ("""
                    QMenu{
        background-color: #272828!important;
                              border: solid 2px rgba(0, 0, 0, 1);
                          border-radius: 8px;
                           
                    }
                    QMenu::item {
                            background-color: transparent;
                            font-size:12px;
                            padding:3px 15px;
                            margin:5px 10px;
        color:  #d7d7d7;
                            font-weight: 460;
                    }
                    QMenu::item:selected {
                            background-color: rgb(195, 195, 195);
                            border-radius: 4px;
                    } """)
    else:
        return ("""
                    QMenu{
                          background-color: hsla(0,0%,98%,.9);
                          border: solid 2px rgba(0, 0, 0, 1);
                          border-radius: 8px;
                           
                    }
                    QMenu::item {
                            background-color: transparent;
                            font-size:12px;
                            padding:3px 15px;
                            margin:5px 10px;
                            color: rgb(26, 26, 26);
                            font-weight: 460;
                    }
                    QMenu::item:selected {
                            background-color: rgb(195, 195, 195);
                            border-radius: 4px;
                    }
                """)


def new_menubar_style():
    if night_mode_on():
        return ("""QMenuBar {
        background-color: #272828!important;
        /* spacing: 3px; /* spacing between menu bar items */
    }

    QMenuBar::item {
                            background-color: transparent;
                            font-size:12px;
                            padding:3px;
                            margin:5px;
        color:  #d7d7d7;
                            font-weight: 460;
    }

    QMenuBar::item:selected { /* when selected using mouse or keyboard */
                            background-color: #EAEAEA;
                            border-radius: 4px;
    }

    QMenuBar::item:pressed {
        background: #888888;
    }""")
    else:
        return ("""QMenuBar {
        background-color: #F3F3F3;
        /* spacing: 3px; /* spacing between menu bar items */
    }

    QMenuBar::item {
                            background-color: transparent;
                            font-size:12px;
                            padding:3px;
                            margin:5px;
                            color: rgb(26, 26, 26);
                            font-weight: 460;
    }

    QMenuBar::item:selected { /* when selected using mouse or keyboard */
                            background-color: #EAEAEA;
                            border-radius: 4px;
    }

    QMenuBar::item:pressed {
        background: #888888;
    }""")


app = aqt.mw.app
#showInfo(str(aqt.mw.app.styleSheet()))

stylesheet = aqt.mw.app.styleSheet()
# showText(stylesheet, copyBtn=True)
app.setStyleSheet(stylesheet.replace("""    QMenu {
        background-color: #fcfcfc;
        border: 1px solid #e4e4e4;
        padding: 4px;
    }
    QMenu::item {
        background-color: transparent;
        padding: 3px 14px;
        margin-bottom: 4px;
    }
    QMenu::item:selected {
        background-color: rgba(37, 99, 235, 0.5);
        border-radius: 5px;
    }""", new_menu_style())
.replace("""QMenuBar {
    border-bottom: 1px solid #e4e4e4;
}
 QMenuBar {
        border-bottom: 1px solid #e4e4e4;
    }
    QMenuBar::item {
        background-color: transparent;
        padding: 2px 4px;
        border-radius: 5px;
    }
    QMenuBar::item:selected {
        background-color: white;
    }""", new_menubar_style())
# QCheckBox אם לא ניתן ללחיצה צבע אפור לא עובד
# .replace("""QCheckBox,
# QRadioButton {
#     spacing: 8px;
#     margin: 2px 0;
# }""", """QCheckBox,
# QRadioButton {
#     spacing: 8px;
#     margin: 2px 0;
# }
# QCheckBox::indicator:disabled {
# color:#d0d0d0;
# background-color:#d0d0d0;
# }""")
# QGroupBox צמצום השטח שתופס
.replace("""padding: 0.75em 0 0.75em 0;""",
"""padding: 1px 0 0 0;""")
.replace("""QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top left;
        margin: 0 2px;
        left: 15px;
    }""",
"""QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top left;
        margin: 0;
        left: 15px;
    }
 """)
                  )
                  
#app.setStyleSheet("")

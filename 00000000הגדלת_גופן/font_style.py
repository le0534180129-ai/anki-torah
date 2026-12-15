from typing import Optional
from PyQt6 import QtCore
from anki.hooks import addHook
from aqt import mw, gui_hooks
from aqt.editor import Editor
from aqt.gui_hooks import webview_will_set_content
from aqt.qt import *
from aqt.theme import theme_manager
from aqt.utils import showInfo, showText

RECENT_FONTS_LIMIT = 14

DARK_SHADE = "rgb(26, 26, 26)"
LIGHT_SHADE = "#d7d7d7"


def get_colors():
    background_color = (
        "#272828!important" if theme_manager.night_mode else "hsla(0, 0%, 98%, .9)"
    )
    foreground_color = LIGHT_SHADE if theme_manager.night_mode else DARK_SHADE
    hover_color = DARK_SHADE
    return (background_color, foreground_color, hover_color)


menu_stylesheet_template = """\
QMenu {{
    background-color: {background};
    border: solid 2px rgba(0, 0, 0, 1);
    border-radius: 8px;
}}
QMenu::item {{
    background-color: transparent;
    font-size: 12px;
    padding: 3px 15px;
    margin: 5px 10px;
    color: {foreground};
    font-weight: 400;
}}
QMenu::item:selected {{
    background-color: rgb(195, 195, 195);
    color: {hover_color};
    border-radius: 4px;
}}"""

font_label_stylesheet_template = """\
QLabel {{
    color: {foreground_color};
    font-family: {font_name};
    background-color: transparent;
    font-size:14px;
    padding:1px 15px;
    margin:2px 10px;
}}
QLabel:hover {{
    color: {hover_color};
    background-color: rgb(195, 195, 195);
    border-radius: 4px;
}}"""


class ExtraEditorCommands:
    def __init__(self, editor) -> None:
        self.editor: Editor = editor
        self.create_buttons()

        self.config = mw.addonManager.getConfig(__name__)

    def set_style(self, style, val):
        arg = f'"{str(val)}"' if style == "font-family" else f'{str(val)}'
        self.editor.web.eval("""
            var root = document.querySelectorAll(".rich-text-editable");
            root.forEach((sel) => {
            sr = sel.shadowRoot;
            try {
                fontsi(sr.getSelection(), """ + str('"' + style + '",') + arg + """);
                gText("e");
            } catch (e) {
                console.log(e);
            }
            });
        """)

    def ensure_selection(self):
        if not self.editor.web.selectedText():
            self.editor.web.eval("setFormat('selectAll');")
        return self.editor.web.selectedText()

    def set_size(self, size, menu):
        if size != '"unset"' and size > 1600:
            showInfo("גודל מירבי: 1600")
            return
        if self.ensure_selection():
            #mw.checkpoint("שינוי גודל")
            self.set_style("font-size" ,size)
            menu.close()

    def set_font(self, font_name):
        self.config["prev_font"] = font_name
        if self.ensure_selection():
            #mw.checkpoint("שינוי סוג כתב")
            self.set_style("font-family" ,font_name)

    def disable_action(self, menu, lineedit):
        if lineedit.text() != "":
            menu.lineedited =True

    def show_size_menu(self, editor):
        menu = ExtraMenu()
        custom_size = QLineEdit(menu.q_menu)
        custom_size.setMaximumWidth(60)
        custom_size.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        custom_size.setValidator(QIntValidator(0,1600))
        custom_size.returnPressed.connect(lambda: self.set_size(int(custom_size.text()), menu))
        custom_size_widget = QWidgetAction(menu.q_menu)
        custom_size_widget.setDefaultWidget(custom_size)
        menu.q_menu.addAction(custom_size_widget)
        for size in [8, 9, 10, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72]:
            menu.add_action(
                f"{size}",
                func=lambda _, sz=size: self.set_size(sz, menu),
                stylesheet=None,
            )
        menu.add_action(
            "אפס",
            func=lambda _, sz='"unset"': self.set_size(sz, menu),
            stylesheet=None)
        custom_size.textEdited.connect(lambda: self.disable_action(menu, custom_size))
        custom_size.setFocus()
        menu.installEventFilter(menu)
        menu.show()



    def show_font_menu(self, _editor):
        menu = ExtraMenu()
        (_, foreground_color, hover_color) = get_colors()
        menu.add_action(
            "איפוס עיצוב",
            func=lambda _, fnt="'none'": self.set_font(fnt),
            stylesheet=None)
        for font_name in self.config["recent_fonts"]:
            menu.add_action(
                "אבגדהוזח   " + font_name,
                lambda _, fnt=font_name: self.set_font(fnt),
                stylesheet=font_label_stylesheet_template.format(
                    foreground_color=foreground_color,
                    font_name=font_name,
                    hover_color=hover_color,
                ),
                )
        font_combo = QFontComboBox(menu.q_menu)
        font_combo.setCurrentFont(QFont(self.config["prev_font"]))
        font_combo.currentFontChanged.connect(
            lambda new_font: self.on_font_changed(new_font, menu.q_menu)
        )
        font_widget = QWidgetAction(menu.q_menu)
        font_widget.setDefaultWidget(font_combo)
        menu.q_menu.addAction(font_widget)
        menu.show()

    def save_font_config(self):
        mw.addonManager.writeConfig(
            __name__,
            self.config,
        )

    def on_font_changed(self, new_font: QFont, font_menu: QMenu):
        new_font_name = new_font.family()
        self.set_font(new_font_name)
        font_menu.close()
        self.add_recent_font(new_font_name)
        self.save_font_config()

    def add_recent_font(self, font_name):
        recent_fonts = self.config["recent_fonts"]
        if font_name not in recent_fonts:
            recent_fonts.append(font_name)
            while len(recent_fonts) > RECENT_FONTS_LIMIT:
                del recent_fonts[0]

    def setupShortcut(self):
        self.config = mw.addonManager.getConfig(__name__)
        a = QAction()
        a.setShortcut(QKeySequence(self.config["size_Shortcut"]))
        a.triggered.connect(self.show_size_menu)
        a = QAction()
        a.setShortcut(QKeySequence(self.config["font_Shortcut"]))
        a.triggered.connect(self.show_font_menu)

    def create_buttons(self) -> None:
        self.config = mw.addonManager.getConfig(__name__)
        size_button = self.editor.addButton(
            icon="",
            cmd="גודל כתב",
            func=self.show_size_menu,
            tip=f"גודל כתב {self.config['size_Shortcut']}",
            keys=self.config['size_Shortcut'],
            id="size",
        )
        font_button = self.editor.addButton(
            icon="",
            cmd="גופן",
            func=self.show_font_menu,
            tip=f"גופן {self.config['font_Shortcut']}",
            keys=self.config['font_Shortcut'],
            id="font",
        )
        clean_button = self.editor.addButton(
            icon="",
            cmd="נקה עיצוב",
            func=lambda editor: editor.web.eval("setFormat('removeFormat')"),
            tip="נקה את כל העיצוב של הטקסט הנבחר",
            id="clear",
        )

        self.buttons = [size_button, font_button, clean_button]

class ExtraMenu(QMenu):
    def __init__(self, *__args) -> None:
        super().__init__(*__args)
        self.q_menu = self
        self.set_style()

    def set_style(self):
        self.q_menu.setWindowFlags(
            self.q_menu.windowFlags()
            | QtCore.Qt.WindowType.FramelessWindowHint
            | QtCore.Qt.WindowType.NoDropShadowWindowHint
        )
        self.q_menu.setAttribute(QtCore.Qt.WidgetAttribute.WA_TranslucentBackground)
        (background_color, foreground_color, hover_color) = get_colors()
        stylesheet = menu_stylesheet_template.format(
            background=background_color,
            foreground=foreground_color,
            hover_color=hover_color,
        )
        self.q_menu.setStyleSheet(stylesheet)

    def add_action(self, label, func, stylesheet: Optional[str]):
        if stylesheet:
            label = QLabel(label)
            label.setStyleSheet(stylesheet)
            action = QWidgetAction(self.q_menu)
            action.setDefaultWidget(label)
        else:
            action = QAction(label, self.q_menu)
        action.triggered.connect(func)
        self.q_menu.addAction(action)

    def show(self):
        self.q_menu.exec(QCursor.pos())


def setupEditorButtons(buttons, editor):
    extraEditorCommands = ExtraEditorCommands(editor)
    buttons.append(extraEditorCommands.buttons[0])
    buttons.append(extraEditorCommands.buttons[1])
    buttons.append(extraEditorCommands.buttons[2])

gui_hooks.editor_did_init_buttons.append(setupEditorButtons)

# מוסיף js גם כדי לעדכן את כפתורי התפריט במאפייני הטקסט שנבחר 
mw.addonManager.setWebExports(__name__, r"js/.+(\.js|)")
ADDON_PACKAGE = mw.addonManager.addonFromModule(__name__)
def insert_js(web_content, context):
    if isinstance(context, Editor):
        web_content.js.append(f"/_addons/{ADDON_PACKAGE}/js/editor.js")
        web_content.js.append(f"/_addons/{ADDON_PACKAGE}/js/jquery.min.js")


webview_will_set_content.append(insert_js)



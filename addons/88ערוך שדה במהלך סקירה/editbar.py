import os

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QAction, QIcon, QPixmap, QColor, QCursor
from PyQt6.QtWidgets import QToolBar, QColorDialog
from aqt import mw, gui_hooks
from aqt.reviewer import Reviewer

config = mw.addonManager.getConfig(__name__)
icons_dir = os.path.join(os.path.dirname(__file__), 'color_icons')
color_buttons = {}


def get_config(arg, fail=False):
    conf = mw.addonManager.getConfig(__name__)
    if conf:
        if arg == "fontcolor":
            return conf["צבע טקסט סרגל"]
        elif arg == "fontbgcolor":
            return conf["צבע מילוי"]
        else:
            return conf
    else:
        return fail


def getnewcolor(button=""):
    if button == "fontcolor":
        action = color_buttons[0]
        current_ = get_config("fontcolor")
        icon = "border_color.png"
    else:
        action = color_buttons[1]
        current_ = get_config("fontbgcolor")
        icon = "format_color_fill.png"
    color_window = QColorDialog()
    qcolor = QColor(0, 0, 0)
    qcolor.setNamedColor(current_)
    color = color_window.getColor(qcolor)
    if color.isValid():
        color = color.name()
        changebuttoncolor(action, color, icon)
        conf = get_config("")
        if button == "fontcolor":
            conf["צבע טקסט סרגל"] = color
            mw.addonManager.writeConfig(__name__, conf)
        else:
            conf["צבע מילוי"] = color
            mw.addonManager.writeConfig(__name__, conf)


def changebuttoncolor(action, color, icon):
    if isinstance(icon, str):
        pixmap = QPixmap(20, 20)
        pixmap.load(os.path.join(icons_dir, icon))
    else:
        pixmap = icon
    qcolour = QColor(50, 100, 0)
    qcolour.setNamedColor(color)
    tmp = pixmap.toImage()
    height = 0
    while height < tmp.height():
        width = 0
        while width < tmp.width():
            qcolour.setAlpha(tmp.pixelColor(width, height).alpha())
            tmp.setPixelColor(width, height, qcolour)
            width += 1
        height += 1
    pixmap = QPixmap.fromImage(tmp)
    action.setIcon(QIcon(pixmap))


def execCommand(command, color):
    return f'document.execCommand("{command}", false, "{color}")'


def fnt_clr_btn(reviewer, command, action, arg):
    color = get_config(arg)
    if arg == "fontcolor":
        color_buttons[0] = action
        icon = "border_color.png"
        action.triggered.connect(lambda: reviewer.web.eval(f"{execCommand(command, get_config(arg))}"))
    else:
        color_buttons[1] = action
        icon = "format_color_fill.png"
        action.triggered.connect(lambda: reviewer.web.eval(f"{execCommand(command, get_config(arg))}"))
    changebuttoncolor(action, color, icon)
    return action


special_formatting = {
    "קו תחתון": {
        "arg": None,
        "command": "underline",
        "icon": "format_underlined.png"
    },
    "נטוי": {
        "arg": None,
        "command": "italic",
        "icon": "format_italic.png"
    },
    "מודגש": {
        "arg": None,
        "command": "bold",
        "icon": "format_bold.png"
    },
    "Separator6": "",
    "טקסט תחתון": {
        "arg": None,
        "command": "subscript",
        "icon": "subscript.png"
    },
    "טקסט עליון": {
        "arg": None,
        "command": "superscript",
        "icon": "superscript.png"
    },
    "Separator3": "",
    "צבע רקע לטקסט": {
        "arg": None,
        "command": "hiliteColor",
        "icon": "fontbgcolor"
    },
    "בחר צבע רקע לטקסט": {
        "arg": "func",
        "command": lambda: getnewcolor("fontbgcolor"),
        "icon": "arrow_drop_down.png"
    },
    "צבע טקסט": {
        "arg": None,
        "command": "foreColor",
        "icon": "fontcolor"
    },
    "בחר צבע טקסט": {
        "arg": "func",
        "command": lambda: getnewcolor("fontcolor"),
        "icon": "arrow_drop_down.png"
    },
    "Separator2": "",
    "הסר עיצוב": {
        "arg": None,
        "command": "removeFormat",
        "icon": "format_clear.png"
    },
    "Separator4": "",
    "יישור לשני הצדדים": {
        "arg": None,
        "command": "justifyFull",
        "icon": "format_align_justify.png"
    },
    "יישור לימין": {
        "arg": None,
        "command": "justifyRight",
        "icon": "format_align_right.png"
    },
    "יישור למרכז": {
        "arg": None,
        "command": "justifyCenter",
        "icon": "format_align_center.png"
    },
    "יישור לשמאל": {
        "arg": None,
        "command": "justifyLeft",
        "icon": "format_align_left.png"
    },
    "Separator1": "",
    "רשימה": {
        "arg": None,
        "command": "insertUnorderedList",
        "icon": "format_list_bulleted.png"
    },
    "רשימה ממוספרת": {
        "arg": None,
        "command": "insertOrderedList",
        "icon": "format_list_numbered.png"
    },
    "הגדל הזחה(פועל רק ברשימה)": {
        "arg": None,
        "command": "indent",
        "icon": "format_indent_decrease.png"
    },
    "הקטן הזחה(פועל רק ברשימה)": {
        "arg": None,
        "command": "outdent",
        "icon": "format_indent_increase.png"
    },
    "Separator5": "",
    "קו באמצע אות": {
        "arg": None,
        "command": "strikeThrough",
        "icon": "format_strikethrough.png"
    }  # ,
    # "הוסף קישור": {
    #     "arg": None,
    #     "command": "createLink",
    #     "icon": "add_link.png"
    # },
    # "הסר קישור": {
    #     "arg": None,
    #     "command": "unlink",
    #     "icon": "link_off.png"
    # }
}
non_colors_actions = []

def tb_add_action(reviewer, toolbar, icon, tooltip, command, arg):
    action = QAction(mw)
    if icon == "fontbgcolor":
        action = fnt_clr_btn(reviewer, command, action, icon)
        action.setToolTip(tooltip)
        toolbar.addAction(action)
        return
    elif icon == "fontcolor":
        action = fnt_clr_btn(reviewer, command, action, icon)
        action.setToolTip(tooltip)
        toolbar.addAction(action)
        return
    else:
        # action.setIcon(QIcon(os.path.join(icons_dir, icon)))
        non_colors_actions.append(action)
        if theme_manager.night_mode:
            color = "white"
        else:
            color = "black"
        changebuttoncolor(action, color, icon)
    action.setToolTip(tooltip)

    if arg == "func":
        action.triggered.connect(command)
    elif arg is not None:
        execCommand = f'document.execCommand("{command}", false, "{arg}")'
        action.triggered.connect(lambda: reviewer.web.eval(f"{execCommand}"))
    else:
        execCommand = f'document.execCommand("{command}", false)'
        action.triggered.connect(lambda: reviewer.web.eval(f"{execCommand}"))
    toolbar.addAction(action)


def add_more_toolbar(web_content, context):
    if isinstance(context, Reviewer):
        try:
            mw.reviewer.more_toolbar = QToolBar()
        except AttributeError:
            return
        toolbar = mw.reviewer.more_toolbar
        toolbar.setObjectName('more_toolbar')
        toolbar.setIconSize(QSize(20, 20))
        toolbar.setFloatable(True)
        toolbar.setMovable(True)
        for text in special_formatting:
            if text[:-1] == "Separator":
                toolbar.addSeparator()
            else:
                format = special_formatting[text]["command"]
                icon = special_formatting[text]["icon"]
                arg = special_formatting[text]["arg"]
                tb_add_action(reviewer=context,
                              toolbar=toolbar,
                              icon=icon,
                              tooltip=text,
                              command=format,
                              arg=arg)

        toolbar.addSeparator()
        menus = setupmenusButtons(context)
        for menu in menus:
            toolbar.addAction(menu)

        mw.mainLayout.insertWidget(2, toolbar)
        toolbar.hide()


gui_hooks.webview_will_set_content.append(add_more_toolbar)


# font style menus

from typing import Optional
from PyQt6 import QtCore
from aqt import mw
from aqt.editor import Editor
from aqt.qt import *
from aqt.theme import theme_manager
from aqt.utils import showInfo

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
    text-align: center;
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
        self.config = mw.addonManager.getConfig("00000000הגדלת_גופן")

    def set_style(self, style, val):
        arg = f'"{str(val)}"' if style == "font-family" else f'{str(val)}'
        self.editor.web.eval(f'setstyle("{style}", {arg});')

    def ensure_selection(self):
        if not self.editor.web.selectedText():
            self.editor.web.eval("setFormat('selectAll');")
        return self.editor.web.selectedText()

    def set_size(self, size, menu):
        if size != '"unset"' and size > 1600:
            showInfo("גודל מירבי: 1600")
            return
        if self.ensure_selection():
            self.set_style("font-size" ,size)
            menu.close()

    def set_font(self, font_name):
        self.config["prev_font"] = font_name
        if self.ensure_selection():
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
            "00000000הגדלת_גופן",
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

    def create_buttons(self) -> None:
        self.config = mw.addonManager.getConfig(__name__)
        if theme_manager.night_mode:
            color = "white"
        else:
            color = "black"

        size_button = QAction("סוג כתב",mw)
        size_button.setToolTip("סוג כתב")
        size_button.setShortcut(self.config["reviewer_font_shortcut"])
        size_button.setIcon(QIcon(os.path.join(icons_dir, "abc.png")))
        size_button.triggered.connect(lambda :self.show_font_menu(""))
        changebuttoncolor(size_button, color, "abc.png")

        font_button = QAction("גודל כתב", mw)
        font_button.setToolTip("גודל כתב")
        font_button.setShortcut(self.config["reviewer_size_shortcut"])
        font_button.setIcon(QIcon(os.path.join(icons_dir, "text_fields.png")))
        font_button.triggered.connect(lambda :self.show_size_menu(self.editor))
        changebuttoncolor(font_button, color, "text_fields.png")


        self.buttons = [size_button, font_button]
        non_colors_actions.extend(self.buttons)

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


def setupmenusButtons(editor):
    extraEditorCommands = ExtraEditorCommands(editor)
    return extraEditorCommands.buttons


def on_night_mode():
    if theme_manager.night_mode:
        color = "white"
    else:
        color = "black"
    for action in non_colors_actions:
            changebuttoncolor(action, color, action.icon().pixmap(QSize(20, 20)))


gui_hooks.theme_did_change.append(on_night_mode)
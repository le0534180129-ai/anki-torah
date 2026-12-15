import aqt.preferences
from anki.decks import DeckId
from anki.hooks import wrap
from aqt import mw, gui_hooks, VideoDriver, qt, toolbar
from aqt.operations.deck import add_deck_dialog
from aqt.reviewer import Reviewer
from aqt.toolbar import HideMode
from aqt.utils import *

from .utils import AddCard
from .deck_browser import nav #,DECK_NAME_TODAY



def top_bar_hide_mode(*args):
    if mw.pm.top_bar_hide_mode() == 1:
        mw.reviewer.web.eval('''
                    document.getElementsByClassName("anki-navbar")[0].className = document
                        .getElementsByClassName("anki-navbar")[0]
                        .className.replace("fullscreen", " ");
                    //document.getElementsByClassName("bar")[0].className = document
                    //	.getElementsByClassName("bar")[0]
                    //	.className.replace("fullscreen", " ");
                    ''')

gui_hooks.reviewer_did_init.append(top_bar_hide_mode)


# set_reduce_motion_as_default
# mw.pm.set_reduce_motion(True)
# def remove_reduce_motion(self:aqt.preferences.Preferences):
#     self.form.reduce_motion.setVisible(False)
#     #self.form.hide_bottom_bar.stateChanged.disconnect(self.form.bottomBarComboBox.setVisible)
#     #self.form.bottomBarComboBox.setVisible(False)
#     #self.mw.pm.set_bottom_bar_hide_mode(HideMode.ALWAYS)
# aqt.preferences.Preferences.setup_global = wrap(aqt.preferences.Preferences.setup_global, remove_reduce_motion, "after")
#


# def showAnswerButton(self):
#     if not self.typeCorrect:
#         self.bottom.web.setFocus()
#     middle = """
# <span class=stattxt>%s</span><br>
# <button style='color: {THEME[buttons-label-color]} ;background-color:{THEME[buttons-color]}' class='btn btn-sm' title="%s" id=ansbut onclick='pycmd("ans");'>%s</button>""".format(THEME=THEME) % (
#         self._remaining(),
#         "Shortcut key: Space",
#         "Show Answer",
#     )
#     # wrap it in a table so it has the same top margin as the ease buttons
#     middle = (
#         "<tr><td class=stat2 align=center>%s</td></tr>"
#         % middle
#     )
#     if self.card.shouldShowTimer():
#         maxTime = self.card.timeLimit() / 1000
#     else:
#         maxTime = 0
#     self.bottom.web.eval("showQuestion(%s,%d);" % (json.dumps(middle), maxTime))
#     self.bottom.web.adjustHeightToFit()
#
#
# # def adjust_bottom_height(c):
#     def _onHeight(qvar: Optional[int]) -> None:
#         from aqt import mw
#
#         # if qvar is None:
#         #     mw.progress.single_shot(1000, mw.reset)
#         #     return
#         #
#         self.bottom.web.setFixedHeight(int(qvar + 10))
#
#     self.bottom.web.evalWitdddhCallback("document.documentElement.offsetHeight", _onHeight)
#     self.bottom.web.setFixedHeight(int(200))
#
# def answerButtons(self):
#     default = self._defaultEase()
#
#     def but(i, label):
#         if i == default:
#             extra = "id=defease"
#         else:
#             extra = ""
#         due = self._buttonTime(i)
#
#         return """
# <td align=center>%s<button class='btn btn-sm ' %s title="%s" data-ease="%s" onclick='pycmd("ease%d");'>\
# %s</button></td>""" % (
#             due,
#             extra,
#             f"מקש קיצור {i}",
#             i,
#             i,
#             label,
#         )
#
#     buf = "<center><table cellpading=0 cellspacing=0><tr>"
#     for ease, label in self._answerButtonList():
#         buf += but(ease, label)
#     buf += "</tr></table>"
#     script = """
# <script>$(function () { $("#defease").focus(); });</script>"""
#     return buf + script


def _revHtml(self) -> str:
    extra = self.mw.col.conf.get("reviewExtra", "")
    fade = ""
    hide_nav_script = ""
    if mw.pm.top_bar_hide_mode() == 1:
        hide_nav_script = '<script>document.getElementsByClassName("anki-navbar")[0].className += " fullscreen"; document.body.style.marginTop = "1vw";</script>'
    if self.mw.pm.video_driver() == VideoDriver.Software:
        fade = "<script>qFade=0;</script>"
    return nav("reviewer") +f"""
    <div id="_mark" hidden>&#x2605;</div>
    <div id="_flag" hidden>&#x2691;</div>
    {fade}
    <div id="qa"></div>
    {extra}
    {hide_nav_script}
    """

def hide_top_bar():
    mw.reviewer.web.eval('''
                document.getElementsByClassName("anki-navbar")[0].classList.toggle("fullscreen", true);
                document.body.style.marginTop = "1vw";
                ''')

def show_top_bar():
    mw.reviewer.web.eval('''
                document.getElementsByClassName("anki-navbar")[0].classList.toggle("fullscreen", false);
                document.body.style.marginTop = "unset";
                    ''')


def update_top_bar_hide_mode(self=None, _old=None) -> None:
    if mw.state != "review":
        return
    if mw.pm.hide_top_bar():
        if (
            mw.pm.top_bar_hide_mode() == HideMode.FULLSCREEN
            and not mw.windowState() & Qt.WindowState.WindowFullScreen
        ):
            show_top_bar()
            return
        else:
            hide_top_bar()

        return
    show_top_bar()


toolbar.TopWebView.hide_if_allowed = wrap(toolbar.TopWebView.hide_if_allowed, update_top_bar_hide_mode, "around")
gui_hooks.body_classes_need_update.append(update_top_bar_hide_mode)


def _link_Handler(self, url: str) -> None:
        if ":" in url:
            (cmd, arg) = url.split(":", 1)
        else:
            cmd = url
        if cmd == "menuCol":
            mw.form.menuCol.exec(QCursor.pos())
        elif cmd == "deckBrowser":
            mw.moveToState("deckBrowser")
        elif cmd == "add_deck":
            if op := add_deck_dialog(parent=mw):
                op.run_in_background()
        elif cmd == "FilteredDialog":
            aqt.dialogs.open("FilteredDeckConfigDialog", aqt.mw)
        elif cmd == "AddCard":
            mw.onAddCard()
        elif cmd == "onBrowse":
            aqt.dialogs.open("Browser", mw, card=self.card)
        elif cmd == "Stats":
            mw.onStats()
        elif cmd == "menu_Help":
            mw.form.menuHelp.exec(QCursor.pos())
        elif cmd == "browser_search":
            inBrowser(str(arg))
        elif cmd == "Add_deck_Card":
            AddCard(DeckId(int(arg)))
        else:
            return #_old(self, url)

def inBrowser(find):
    browser = aqt.dialogs.open("Browser", aqt.mw)
    browser.search_for(f"{find}")
    browser.update_history()


def renderReviewer():
    # Reviewer._bottomHTML = wrap (Reviewer._bottomHTML , bottomHTML)
    # Reviewer._showAnswerButton = wrap (Reviewer._showAnswerButton , showAnswerButton)
    # Reviewer._answerButtons = wrap (Reviewer._answerButtons , answerButtons)
    Reviewer.revHtml = wrap (Reviewer.revHtml , _revHtml)
    Reviewer._linkHandler = wrap (Reviewer._linkHandler , _link_Handler, "before")
    # Reviewer.nextCard = wrap (Reviewer.nextCard , _nextCard, "around")

################$%^&*&^%$



#הסתרת הסרגל מתצוגה מקדימה בדפדוף ומתוצגת פריסת הכרטיסים

from aqt.sound import AVPlayer
from aqt.webview import AnkiWebView


av_player = AVPlayer()

def _setup_preview(self, _old) -> None:
    pform = self.pform
    self.preview_web = AnkiWebView(title="card layout")
    pform.verticalLayout.addWidget(self.preview_web)
    pform.verticalLayout.setStretch(1, 99)
    pform.preview_front.isChecked()
    qconnect(pform.preview_front.clicked, self.on_preview_toggled)
    qconnect(pform.preview_back.clicked, self.on_preview_toggled)
    pform.preview_settings.setText(
        f"{tr.card_templates_preview_settings()} {downArrow()}"
    )
    qconnect(pform.preview_settings.clicked, self.on_preview_settings)

    self.preview_web.stdHtml(
        self.mw.reviewer.revHtml().replace(nav("reviewer"), ""),
        css=["css/reviewer.css"],
        js=[
            "js/mathjax.js",
            "js/vendor/mathjax/tex-chtml.js",
            "js/reviewer.js",
        ],
        context=self,
    )
    self.preview_web.set_bridge_command(self._on_bridge_cmd, self)

    if self._isCloze():
        nums = list(self.note.cloze_numbers_in_fields())
        if self.ord + 1 not in nums:
            # current card is empty
            nums.append(self.ord + 1)
        self.cloze_numbers = sorted(nums)
        self.setup_cloze_number_box()
    else:
        self.cloze_numbers = []
        self.pform.cloze_number_combo.setHidden(True)

aqt.clayout.CardLayout.setup_preview = wrap(aqt.clayout.CardLayout.setup_preview, _setup_preview, "around")


def setup_web_view(self, _old) -> None:
    self._web.stdHtml(
        self.mw.reviewer.revHtml().replace(nav("reviewer"), ""),
        css=["css/reviewer.css"],
        js=[
            "js/mathjax.js",
            "js/vendor/mathjax/tex-chtml.js",
            "js/reviewer.js",
        ],
        context=self,
    )
    self._web.set_bridge_command(self._on_bridge_cmd, self)

aqt.browser.previewer.Previewer._setup_web_view = wrap(aqt.browser.previewer.Previewer._setup_web_view, setup_web_view, "around")

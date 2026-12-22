# Copyright (C) 2020 Hyun Woo Park
#
# 
# הזכויות על השינוים בתוסף זה שמורות להפצת אנקי ואין לעשות בהם שימוש מסחרי
import base64
import mimetypes

import aqt
from anki.hooks import wrap, addHook
from aqt import AnkiQt, gui_hooks
from aqt import mw
from aqt.qt import *
from aqt.reviewer import Reviewer
from aqt.utils import showInfo

from .mobileSupport.modelModifier import registerMobileScript
from .utils.JSCallable import JSCallable
from .utils.configrw import getConfig
from .utils.resource import readResource, updateMedia

addHook("profileLoaded", registerMobileScript)


@JSCallable
def isActiveWindowAnki():
    return aqt.mw.app.activeWindow() != None


def afterInitWeb(self):
    js = readResource("js/main.min.js")
    self.web.settings().setAttribute(
        QWebEngineSettings.WebAttribute.PlaybackRequiresUserGesture, False
    )
    updateMedia("_at_resume.mp3", readResource("sfx/resume.mp3", binary=True), False)

    def cb2(res):

        if getConfig("idleAlarm"):
            self.web.eval("window._atInstance.enableIdleAlarm(true)")

        fname = getConfig("alarmFile")
        if fname:
            updateMedia(
                "_at_alert.mp3", readResource("sfx/alert.mp3", binary=True), False
            )
            if os.path.isfile(fname):
                with open(fname, "rb") as f:
                    content = f.read()
                mimetype = mimetypes.guess_type(fname)[0]

                if mimetype == "audio/mpeg":
                    updateMedia("_at_alert.mp3", content)
                    # Reload _at_alert.mp3 on JS side
                    self.web.eval(f'window._atInstance.setAlarmSound("_at_alert.mp3")')
                else:
                    b64 = base64.b64encode(content).decode("ascii")
                    dataURI = f"data:{mimetype};base64,{b64}"
                    self.web.eval(f'window._atInstance.setAlarmSound("{dataURI}")')
            else:
                showInfo('[Anki Time] unknown file "%s"' % fname)

        else:
            updateMedia(
                "_at_alert.mp3", readResource("sfx/alert.mp3", binary=True), True
            )

    self.web.evalWithCallback(js, cb2)
    # answer_buttons()


def _answerCard1(self, oo, ooo) -> None:
    self.web.eval('window._idle.isIdle_();')
def _answerCard2(self) -> None:
    try:
        _answerCard1(self, "oo", "ooo")
    except:
        pass
def disposeAnkiTime(self, _old):
    self.web.evalWithCallback(
        "if (window._atInstance) window._atInstance.dispose();", lambda res: _old(self)
    )

##


def AnkiTime_pref(self:aqt.preferences.Preferences):
    config = mw.addonManager.getConfig(__name__)
    self.form.alarm_toggle = QCheckBox('מסייע לריכוז - השמע צליל לאחר דקה של חוסר פעילות', mw)
    self.form.alarm_toggle.setChecked(config['alarm_toggle'])
    self.form.verticalLayout_16.addWidget(self.form.alarm_toggle)
    qconnect(self.form.alarm_toggle.stateChanged, lambda state, confVal = 'alarm_toggle': menu_select(state, confVal))
    qconnect(self.form.alarm_toggle.stateChanged, alert)

aqt.preferences.Preferences.setup_global = wrap(aqt.preferences.Preferences.setup_global, AnkiTime_pref, "after")

def alert():
    showInfo("""על מנת להחיל את השינוי, הפעל את התוכנה מחדש.""")



def menu_select(state, confVal):
    config = mw.addonManager.getConfig(__name__)
    config[confVal] = state
    mw.addonManager.writeConfig(__name__, config)

def on_anki_start(*args):
    config = mw.addonManager.getConfig(__name__)
    if config['alarm_toggle']:
        # stats_toggle_action.setChecked(True)
        Reviewer._initWeb = wrap(Reviewer._initWeb, afterInitWeb, "after")
        aqt.reviewer.Reviewer._showAnswer = wrap(aqt.reviewer.Reviewer._showAnswer, _answerCard2, "after")
        # aqt.reviewer.Reviewer._showQuestion = wrap(aqt.reviewer.Reviewer._showQuestion, _answerCard2, "after")
        gui_hooks.reviewer_did_answer_card.append(_answerCard1)
        AnkiQt.unloadProfileAndExit = wrap(
            AnkiQt.unloadProfileAndExit, disposeAnkiTime, "around"
        )

    # else:
    #     stats_toggle_action.setChecked(False)


    mw.addonManager.writeConfig(__name__, config)


mw.addonManager.setConfigUpdatedAction(__name__, on_anki_start)

on_anki_start()
##



# Fixes issue #3
# Anki doesn't cleanly dispose child widgets when exiting the program.
# This code forces disposal










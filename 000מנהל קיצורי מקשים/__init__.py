##התוסף של הקיצורי דרך המקורי
import aqt

from . import custom_shortcuts
from . import cs_functions

#######
from aqt import mw
from aqt.qt import *
from anki.collection import _Collection
from . import Settings

config = mw.addonManager.getConfig(__name__)

################
#קיצורי מקשים לשינוי צבעים


from anki.hooks import addHook, wrap


def updateColour(editor, colour):
    editor.fcolour = colour
    editor.onColourChanged()
    editor._wrapWithColour(editor.fcolour)

def onSetupShortcuts(cuts, editor):
    # add colours
    for code, key in config['keys']:
        cuts.append((key, lambda c=code: updateColour(editor, c)))

addHook("setupEditorShortcuts", onSetupShortcuts)


from. import haf_h_sc

# הסתרת הגדרת קיצורי המקשים בחלון ההגדרות. כדי לרכז הכל בחלון קיצורי המקשים
def remove_reduce_motion(self: aqt.preferences.Preferences):
    self.form.preferences_answer_keys.setVisible(False)
    #self.form.hide_top_bar.deleteLater()

aqt.preferences.Preferences.setup_global = wrap(aqt.preferences.Preferences.setup_global, remove_reduce_motion, "after")
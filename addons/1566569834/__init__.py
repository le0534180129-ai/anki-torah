from PyQt6.QtGui import QAction, QKeySequence
from aqt import mw
from aqt import gui_hooks
from anki.hooks import addHook, wrap
from aqt.reviewer import Reviewer
from aqt.utils import showInfo, showText

#def buttonColours(buttons_tuple, reviewer_, card):
#    # change button "Easy" to "Try Again"
#    buttons = list(buttons_tuple)
#    buttons = buttons[:-1]
#    buttons.append((5, "Try Again"))
#    return tuple(buttons)
#
#
#def dontproceed(stuff, reviewer, card):
#    # don't proceed and show question if button with ease 4 is pressed
#    proceed, ease = stuff
#    if ease == 4:
#        reviewer._showQuestion()
#        return (False, ease)
#    else:
#        return (True, ease)



def gc(arg, fail=False):
    conf = mw.addonManager.getConfig(__name__)
    if conf:
        return conf.get(arg, fail)
    return fail


def add_entry(reviewer, menu):
    # add context menu entry
    # work in progress, adding a shortcut for the entry doesn't work
    entry = [["הסתר תשובה", gc('shortcut'), reviewer._showQuestion]]
    reviewer._addMenuItems(menu, entry)
    #  shortcuts = reviewer._shortcutKeys()
    #  shortcuts.append(("8", reviewer._showQuestion))
    #  reviewer.mw.setStateShortcuts(shortcuts)


#gui_hooks.reviewer_will_init_answer_buttons.append(buttonColours)
#gui_hooks.reviewer_will_answer_card.append(dontproceed)
#gui_hooks.reviewer_will_show_context_menu.append(add_entry)

def showContextMenu(r, m):
        a=m.addAction("הסתר תשובה")
        a.setShortcut(QKeySequence(gc('shortcut')))
        a.triggered.connect(r._showQuestion)

addHook("Reviewer.contextMenuEvent", showContextMenu)

# Uses the official hook instead of monkeypatching the private Reviewer._shortcutKeys.
def add_review_shortcut(state, shortcuts):
    if state == "review":
        shortcuts.append((QKeySequence(gc('shortcut')), lambda: mw.reviewer._showQuestion()))


unicode = str
gui_hooks.state_shortcuts_will_change.append(add_review_shortcut)

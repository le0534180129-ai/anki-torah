"""
Copyright (C) 2018- ignd

This add-on is a nicer skin for some functions of
   ReMemorize, Copyright (C) 2018 lovac42
   https://ankiweb.net/shared/info/323586997


This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as
published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""


# from aqt import gui_hooks
from aqt import mw
from aqt.utils import tooltip, showInfo
from anki.hooks import addHook, runHook, wrap

from .config import gc
from .mydialog import MultiPrompt


def add_reviewer_shortcuts(shortcuts):
    cut = gc('access_dialog_from_reviewer')
    if cut:
        shortcuts.append((cut, promptNewInterval))


def reviewer_context_menu(view, menu):
    if mw.state != "review":
        return
    a = menu.addAction("reschedule")
    a.triggered.connect(promptNewInterval)


# TODO 
# gui_hooks.state_shortcuts_will_change.append("review", addShortcuts) ?
# webview_will_show_context_menu
addHook("reviewStateShortcuts", add_reviewer_shortcuts)
if gc('add_entry_to_context_menu'):
    addHook('AnkiWebView.contextMenuEvent', reviewer_context_menu)


def promptNewInterval():
    card = mw.reviewer.card
    carddue = card.due
    m = MultiPrompt()

    if m.exec():
        print(f"m.days is {m.days}")
        if m.days == 0:
            runHook("ReMemorize.forget", card)
            tooltip("forgetting card")
        elif m.days < 0:
            runHook("ReMemorize.changeDue", card, abs(m.days))
            if gc('show_tooltip'):
                message = (f'changed due date by about {abs(m.days)} days '
                            "(small randomization may apply), "
                            "future intervals will be hardly affected"
                           )
                tooltip(message)
        elif m.days > 0:
            runHook("ReMemorize.reschedule", card, m.days)
            if gc('show_tooltip'):
                message = (f'card rescheduled with interval of about {abs(m.days)} '
                            'days (small randomization may apply)'
                           )
                tooltip(message)
        mw.reviewer._answeredIds.append(card.id)
        mw.autosave()
        mw.reset()

        if carddue == mw.col.getCard(card.id).due:
            showInfo("rescheduling didn't change the due date of the card. "
                     "Is the add-on ReMemorized installed and activated?"
                     )
    else:
        tooltip('declined')

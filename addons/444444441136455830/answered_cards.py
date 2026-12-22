import aqt
from PyQt6.QtWidgets import QMenu
from anki.cards import Card
from anki.hooks import addHook
from anki.utils import html_to_text_line
from aqt import gui_hooks


answered_cards = {}
is_parent_menu_closed = True


def in_browser(find):
    browser = aqt.dialogs.open("Browser", aqt.mw)
    browser.search_for(f"{find}")
    browser.update_history()


def menu_update(menu: QMenu):
    global answered_cards, is_parent_menu_closed
    if is_parent_menu_closed:
        for cid, label in answered_cards.items():
            a = menu.addAction(label[:36] + "...")
            a.triggered.connect(lambda: in_browser(f"cid:{cid}"))
        is_parent_menu_closed = False
    else:
        return


def update_is_parent_menu_closed():
    global is_parent_menu_closed
    is_parent_menu_closed = True


def show_context_menu(r, m):
    m.aboutToHide.connect(lambda: update_is_parent_menu_closed())
    answered_menu = m.addMenu("שאלות שנענו במבחן זה")
    answered_menu.aboutToShow.connect(lambda menu=answered_menu: menu_update(menu))


addHook("Reviewer.contextMenuEvent", show_context_menu)


def show_hide_after_reload(self, card: Card, ease):
    label = html_to_text_line(card.note().fields[0])
    cid = card.id
    answered_cards[cid] = label


gui_hooks.reviewer_did_answer_card.append(show_hide_after_reload)


def clear_answered_cards(state, old_state):
    global answered_cards
    answered_cards = {}


gui_hooks.state_will_change.append(clear_answered_cards)

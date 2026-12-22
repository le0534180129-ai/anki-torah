from __future__ import annotations

import datetime
import time
from typing import Optional

import aqt
from anki.collection import OpChangesWithId
from anki.decks import DeckId, DeckCollapseScope
from aqt import mw
from aqt.operations import CollectionOp
from aqt.operations.deck import set_deck_collapsed, add_deck
from aqt.utils import showInfo, getOnlyText, tr
from aqt.qt import *


def openmanual(arg):
    import webbrowser
    filename = str(mw.addonManager.addonsFolder().replace("\\", "/") + "/99הוספת מדריכים")
    if arg == "write":
        webbrowser.open_new(r'file://' + filename + '/tutor1write.pdf')
    elif arg == "maagar":
        webbrowser.open_new(r'file://' + filename + '/tutor2useq.pdf')
    elif arg == "full":
        webbrowser.open_new(r'file://' + filename + '/tutor3long.pdf')
    elif arg == "explanation":
        webbrowser.open_new(r'file://' + filename + '/explanation.pdf')


def retlen(deck_name) -> int:
    return len(mw.col.find_cards(deck_name))


def inBrowser(find=""):
    try:
        if retlen("") == 0:
            showInfo(
                " אין כרגע שאלות במאגר. \n עיין במדריכים שבתפריט \"עזרה\" למידע כיצד להשתמש בתוכנה בצורה טובה ויעילה. \nלבירורים ושאלות ניתן לפנות למייל התמיכה הטכנית: anki4tora@gmail.com\nבהצלחה!")
            return
        elif retlen(find) == 0:
            showInfo("לא נמצאו כרטיסים תואמים לחיפוש")
            return
        browser = aqt.dialogs.open("Browser", aqt.mw)
        browser.search_for(f"{find}")
    except Exception as e:
        showInfo(f"שגיאה: {e}")
    # browser.update_history()


def safe_division(n, d):
    return n / d if d else 0


def get_timezone_offset():
    utc_now = datetime.datetime.utcnow()
    local_now = datetime.datetime.now()
    offset = local_now - utc_now
    offset_seconds = offset.total_seconds()
    return offset_seconds


def get_beginning_of_current_day_epoch():
    current_date = datetime.datetime.now()
    offset_seconds = get_timezone_offset()
    if datetime.datetime.now().hour < mw.col.conf.get("rollover", 4):
        current_date -= datetime.timedelta(days=1)
    # Calculate the beginning of the day by replacing the time with 00:00:00
    beginning_of_day = current_date.replace(hour=mw.col.conf.get("rollover", 4), minute=0, second=0, microsecond=0)

    # Convert the datetime object to epoch time (in seconds)
    # epoch_time = int((beginning_of_day - datetime.datetime(1970, 1, 1)).total_seconds() - offset_seconds)
    epoch_time = int((beginning_of_day - datetime.datetime(1970, 1, 1)).total_seconds())
    return epoch_time



# פונקציות לחפיסות ספציפיות

def collapse_deck(did):
        set_deck_collapsed(
            parent=mw,
            deck_id=did,
            collapsed=False,
            scope=DeckCollapseScope.REVIEWER,
        ).run_in_background()
        mw.moveToState("deckBrowser")
def add_sub_deck_dialog(
        did: int,
        *,
        parent: QWidget,
        default_text: str = "",
) -> Optional[CollectionOp[OpChangesWithId]]:
    deck = aqt.mw.col.decks.get(did)
    deckName = deck['name']
    if name := getOnlyText(
            tr.decks_new_deck_name(), default=default_text, parent=parent
    ).strip():
        collapse_deck(did)
        return add_deck(parent=parent, name=deckName + "::" + name)
    else:
        return None


def on_create(did: int) -> None:
    if op := add_sub_deck_dialog(did, parent=mw):
        op.run_in_background()

def AddCard(did):
    mw.col.decks.select(did)
    mw.onAddCard()

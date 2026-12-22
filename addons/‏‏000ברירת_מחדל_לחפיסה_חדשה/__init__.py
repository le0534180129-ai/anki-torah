import pathlib

from aqt import gui_hooks,mw
from aqt.utils import askUser
from aqt.qt import *

def update_deck_prefs():
    for conf in mw.col.decks.all_config():
        conf["new"]["perDay"] = 9999
        conf["rev"]["perDay"] = 9999
        mw.col.decks.save(conf)
        mw.reset()

def check_or_ask_deck_prefs(*args):
    # profile_settings = mw.pm.profile
    profile_settings = mw.col.conf
    conf_key = "update_deck_prefs_first_time"
    if not mw.col.conf.get(conf_key):
        profile_settings[conf_key] = True
        if mw.col.card_count() > 0: #למשתמש ותיק
            if not askUser("שים לב! התוכנה כברירת מחדל מגבילה את כמות החזרות היומית ל20 שאלות לחפיסה. \nהאם ברצונך לבטל מגבלה זאת לכל החפיסות? \n תוכל לשנות הגדרה זו באפשרויות החפיסה מאוחר יותר.\nשים לב שבאפשרויות החפיסה - כל חפיסה משויכת לקבוצת הגדרות ושינוי הגדרה משפיע על כל החפיסות שתחת קבוצה זו."):
                return
    else: #כבר בוצע עדכון בעבר
        return
    update_deck_prefs()
    mw.reset()

gui_hooks.profile_did_open.append(check_or_ask_deck_prefs)



def add_menu_action():
    action = QAction("בטל מגבלת חזרות יומית", mw)
    qconnect(action.triggered, lambda :update_deck_prefs())
    filename = str(pathlib.Path(__file__).parent.resolve())
    icon = QIcon(filename + "/slash-circle.svg")
    action.setIcon(icon)
    mw.addon_col_menu.addAction(action)

add_menu_action()
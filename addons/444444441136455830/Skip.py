
from aqt import mw
from aqt import gui_hooks
from aqt.utils import showInfo
from aqt.reviewer import Reviewer

#// getting config information

skipped_cards = []
#// Bury and mark for unburying
def burySkipped():
    skipped_cards.append(mw.reviewer.card.id)
    mw.checkpoint("Bury")
    config = mw.addonManager.getConfig(__name__)
    config['skipped_cards'][mw.pm.name] = skipped_cards
    mw.addonManager.writeConfig(__name__, config)
    mw.col.sched.buryCards([mw.reviewer.card.id])
    mw.reset()

def try_unburySkipped():
    global skipped_cards
    try:
        # showInfo("try_unburySkipped")
        mw.col.sched.unbury_cards(skipped_cards)

    except:
        pass
    skipped_cards=[]
    config = mw.addonManager.getConfig(__name__)
    config['skipped_cards'][mw.pm.name] = []
    mw.addonManager.writeConfig(__name__, config)
    mw.reset()
    
def try_unburySkipped_review_end():
    global skipped_cards
    try:
        # showInfo("try_unburySkipped_review_end")
        mw.col.sched.unbury_cards(skipped_cards)
    except:
        pass
    skipped_cards=[]
    config = mw.addonManager.getConfig(__name__)
    config['skipped_cards'][mw.pm.name] = []
    mw.addonManager.writeConfig(__name__, config)

#// Unbury skipped cards upon exiting review screeen
gui_hooks.reviewer_will_end.append(try_unburySkipped_review_end)
gui_hooks.profile_will_close.append(try_unburySkipped_review_end)

#// Unbury skipped cards when exiting anki
def try_unbury_Skipped_on_restart(state, _oldstate):
    if state == "deckBrowser":
        config = mw.addonManager.getConfig(__name__)
        if mw.pm.name in config['skipped_cards']:
            # showInfo("try_unbury_Skipped_on_restart")
            skipped_bured_conf = config['skipped_cards'].get(mw.pm.name)
            # for card in skipped_bured_conf:
            mw.col.sched.unbury_cards(skipped_bured_conf)
            config['skipped_cards'][mw.pm.name] = []
            mw.addonManager.writeConfig(__name__, config)
            # mw.reset()

gui_hooks.state_will_change.append(try_unbury_Skipped_on_restart)

def test():
    config = mw.addonManager.getConfig(__name__)
    showInfo("{}".format(config['skipped_cards'].get(mw.pm.name)))


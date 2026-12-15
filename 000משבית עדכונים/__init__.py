import aqt
from anki.hooks import wrap
from aqt.update import check_for_update


def update_disable(_old):
    pass

aqt.update.check_for_update = wrap(aqt.update.check_for_update , update_disable, "around")

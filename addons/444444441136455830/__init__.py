#// auth_ Mohamad Janati
#// Copyright (c) 2019-2021 Mohamad Janati (freaking stupid, right? :|)

from aqt import mw
from anki import version
config = mw.addonManager.getConfig(__name__)

anki_version = int(version.replace('.', ''))
from . import Bottom_Bar
from . import Tooltip

from . import answered_cards


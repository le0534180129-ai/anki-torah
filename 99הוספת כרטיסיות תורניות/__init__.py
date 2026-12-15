# Multiple Choice for Anki
#
# Copyright (C) 2018-2021  zjosua <https://github.com/zjosua>
#
# This file is based on __init__.py from Glutanimate's
# Cloze Overlapper Add-on for Anki
#
# Copyright (C)  2016-2019 Aristotelis P. <https://glutanimate.com/>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version, with the additions
# listed at the end of the license file that accompanied this program
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# NOTE: This program is subject to certain additional terms pursuant to
# Section 7 of the GNU Affero General Public License.  You should have
# received a copy of these additional terms immediately following the
# terms and conditions of the GNU Affero General Public License that
# accompanied this program.
#
# If not, please request a copy through one of the means of contact
# listed here: <https://glutanimate.com/contact/>.
#
# Any modifications to this file must keep this entire header intact.
import time
import webbrowser
from pathlib import Path

import aqt
from PyQt6 import QtCore
from anki.collection import OpChanges
from anki.hooks import wrap
from anki.models import ChangeNotetypeRequest
from aqt import studydeck, tr, modelchooser, notetypechooser, changenotetype
from aqt.notetypechooser import NotetypeChooser
from aqt.operations.notetype import change_notetype_of_notes, update_notetype_legacy
from aqt.qt import *
from aqt.utils import tooltip, askUser

from .old_notetypes_updater import ask_before_update_old_notetypes
from .config import *
from .packaging import version
from .main_templates import *

from .js_bridge_for_shm15 import *


def delayedInit():
    """Setup add-on config and templates, update if necessary"""
    getSyncedConfig()
    getLocalConfig()
    getOrCreateModels()
    if version.parse(mw.col.get_config("mc_conf")['version']) < version.parse(default_conf_syncd['version']):
        updateSyncedConfig()
    if version.parse(mw.pm.profile['mc_conf'].get('version', 0)) < version.parse(default_conf_syncd['version']):
        updateLocalConfig()
    ask_before_update_old_notetypes()
    # showText(str(mw.col.models.get(mw.col.models.id_for_name("11 השלם את החסר - תמונה"))), copyBtn=True)


gui_hooks.profile_did_open.append(delayedInit)


#  add link to explain about notetypes
def __init__(self: studydeck.StudyDeck, mw, names, accept, title, help, current, cancel, parent, dyn, buttons, geomKey,
             callback, ) -> None:
    if title == tr.qt_misc_choose_note_type():
        label = QLabel(
            '''<a href="00.com"><span style=" text-decoration: underline; color:#0000ff;">להסבר על סוגי הכרטיסים לחץ כאן</span></a>''')
        label.linkActivated.connect(open_file)
        self.form.verticalLayout.insertWidget(0, label, alignment=QtCore.Qt.AlignmentFlag.AlignCenter)


current_directory = str(Path(__file__).parent.resolve())


def open_file() -> None:
    webbrowser.open_new(f"file://{current_directory}/הסבר על סוגי רשומות.pdf")

studydeck.StudyDeck.__init__ = wrap(studydeck.StudyDeck.__init__, __init__, "after")


# change text in add card window from "type" to "q type"
def translate_q_type(self: NotetypeChooser, show_label: bool):
    if show_label:
        self.label.setText("סוג שאלה:")


notetypechooser.NotetypeChooser._setup_ui = wrap(notetypechooser.NotetypeChooser._setup_ui, translate_q_type, "after")

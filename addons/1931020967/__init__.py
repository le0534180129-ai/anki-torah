# -*- coding: utf-8 -*-
# 2021 - Matthias Metelka @kleinerpirat

import json

import aqt
from anki.hooks import wrap
from aqt import mw
from aqt.fields import FieldDialog
from aqt.gui_hooks import (
    webview_will_set_content,
    editor_did_init_buttons,
    editor_did_load_note,
    editor_did_paste
)
from aqt.editor import Editor
from aqt.webview import WebContent
from typing import Any

mw.addonManager.setWebExports(__name__, r"(user_files)/.*\.(css|js)|(web)/.*\.(js)")
config = mw.addonManager.getConfig(__name__)

def append_webcontent(webcontent : WebContent, context : Any):
    if isinstance(context, Editor):
        addon_package = context.mw.addonManager.addonFromModule(__name__)
        base_path = f"/_addons/{addon_package}"

        webcontent.js.append(f"{base_path}/web/hide.js")


def hide_stuff(buttons : str, editor : Editor):
    editor.web.eval(f"Hider.hide({json.dumps(config)});")


def run_hide_stuff(editor: Editor, *args):
    editor.web.eval(f"Hider.hide_buttons();")

webview_will_set_content.append(append_webcontent)
editor_did_init_buttons.append(hide_stuff)
editor_did_load_note.append(run_hide_stuff)

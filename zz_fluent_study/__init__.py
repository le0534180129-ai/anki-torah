"""Fluent Study: one visual layer (Word 365 / Fluent structure, deep-teal + pastel palette,
glass only on floating chrome) on top of every Anki screen.

Design rules (70-20-10): 70% clean sharp surfaces for study content, 20% functional pastels
(tags, counts, progress), 10% glass (sticky header, floating bars). Light and dark tokens are
both defined in web/fluent_study.css; dark is picked automatically from Anki's night-mode class.

The add-on only adds CSS. It wraps nothing, so disabling it restores the previous look.
"""
from aqt import gui_hooks, mw

_addon = mw.addonManager.addonFromModule(__name__)
mw.addonManager.setWebExports(__name__, r"web/.*\.(css|woff2?)")
_WEB = f"/_addons/{_addon}/web"
_registered = False


def _inject(web_content, context) -> None:
    conf = mw.addonManager.getConfig(__name__) or {}
    if not conf.get("enabled", True):
        return
    # Bundled fonts (Heebo for the interface, Noto Sans Hebrew for study text): no internet needed.
    web_content.css.append(f"{_WEB}/fonts.css")
    web_content.css.append(f"{_WEB}/fluent_study.css")
    if conf.get("study_font", True):
        web_content.css.append(f"{_WEB}/study_font.css")


def _register(*_args) -> None:
    """Register once, after every other add-on has loaded, so this layer comes last."""
    global _registered
    if not _registered:
        gui_hooks.webview_will_set_content.append(_inject)
        _registered = True
        # Screens rendered before registration (e.g. the toolbar) pick the theme up on redraw.
        mw.toolbar.draw()


gui_hooks.profile_did_open.append(_register)

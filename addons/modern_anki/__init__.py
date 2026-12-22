from .deck_browser import updateRenderingMethods
from .deck_overview import updateRenderingDeckOverview
from .reviewer import renderReviewer
import aqt
from aqt import gui_hooks
from typing import Optional, Any
# from .config import *
from aqt import mw
from aqt.qt import *
import os

updateRenderingMethods()
updateRenderingDeckOverview()
renderReviewer()

addon = mw.addonManager.addonFromModule(__name__)
base = "/_addons/" + addon

# add the assests folder to the media server
mw.addonManager.setWebExports(__name__,
                              r"user_files/assets/.+(\.svg|\.png|\.css|\.woff|\woff2|\.jpeg|\.gif|\.tiff|\.bmp|\.jpg|\.js|\.TTF|\.ttf|\.otf)")



# add my css and js
def on_webview_will_set_content(web_content: aqt.webview.WebContent, context: Optional[Any]):
    # add css and js to all contexts
    if isinstance(context, (aqt.deckbrowser.DeckBrowser, aqt.overview.Overview)):
        web_content.css.append(base + "/user_files/assets/css/bootstrap.min.css")
        web_content.css.append(base + "/user_files/assets/css/anki_modern.css")

        # web_content.js.append(base + "/user_files/assets/js/plotly-latest.min.js")
        web_content.js.append(base + "/user_files/assets/js/bootstrap.bundle.min.js")

    # add css and js to deck overview
        if isinstance(context, aqt.overview.Overview):
            web_content.css.append (base+"/user_files/assets/css/overview.css")
    #         web_content.css.remove("overview.css")
    #         try:
    #             web_content.js.remove(base+"/user_files/assets/js/plotly-latest.min.js")
    #         except:...
    #         web_content.js.append (base+"/user_files/assets/js/plotly-latest.min.js")

    # add css and js to deck browser
    if isinstance(context, aqt.deckbrowser.DeckBrowser):
        web_content.css.append(base + "/user_files/assets/css/deckbrowser.css")


#    # add css and js to deck browser bottom bar
#    if isinstance (context , ( aqt.deckbrowser.DeckBrowserBottomBar,aqt.overview.OverviewBottomBar)):
#        web_content.css.append (base+"/user_files/assets/css/bottombar.css")
#        # web_content.css.remove("webview.css")

#        if NIHGT_MODE:
#            web_content.css.append (base+"/user_files/assets/css/bottombar_dark.css")

#    # add css and js to reviewer bottom bar
#     if isinstance (context , (aqt.reviewer.Reviewer)):
#         # gc.collect()
#         web_content.css.append(base + "/user_files/assets/css/bootstrap.min.css")
#         web_content.css.append(base + "/user_files/assets/css/universal.css")
#         web_content.css.append(base + "/user_files/assets/css/reviewer.css")


  # add css and js to reviewer bottom bar
    if isinstance (context , (aqt.reviewer.Reviewer)):
        # gc.collect()
        web_content.css.append(base + "/user_files/assets/css/bootstrap.min.css")
        web_content.css.append(base + "/user_files/assets/css/anki_modern.css")
        web_content.css.append(base + "/user_files/assets/css/reviewer.css")
        web_content.js.append(base + "/user_files/assets/js/bootstrap.bundle.min.js")



gui_hooks.webview_will_set_content.append(on_webview_will_set_content)

## Add images to actions we already have. I skip a few where no icon
## really fits.
icons_dir = os.path.join(os.path.dirname(__file__), 'color_icons')

mw.form.actionAbout.setIcon(QIcon(os.path.join(icons_dir, 'anki.png')))
mw.form.actionUndo.setIcon(QIcon(os.path.join(icons_dir, 'undo.png')))
mw.form.actionRedo.setIcon(QIcon(os.path.join(icons_dir, 'redo.png')))
mw.form.actionSwitchProfile.setIcon(QIcon(os.path.join(icons_dir, 'switch-profile.png')))
mw.form.actionImport.setIcon(QIcon(os.path.join(icons_dir, 'import.png')))
mw.form.actionExport.setIcon(QIcon(os.path.join(icons_dir, 'export.png')))
mw.form.action_create_backup.setIcon(QIcon(os.path.join(icons_dir, 'backup.png')))
mw.form.actionFullDatabaseCheck.setIcon(QIcon(os.path.join(icons_dir, 'check-db.png')))
mw.form.actionPreferences.setIcon(QIcon(os.path.join(icons_dir, 'preferences.png')))

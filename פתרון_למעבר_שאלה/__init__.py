from aqt import mw, gui_hooks


def refresh_reviewer_by_zoom(card):
    mw.web.setZoomFactor(mw.web.zoomFactor() + 0.1),
    mw.web.setZoomFactor(mw.web.zoomFactor() - 0.1),


gui_hooks.reviewer_did_show_question.append(refresh_reviewer_by_zoom)

#// auth_ Mohamad Janati
#// Copyright (c) 2019-2021 Mohamad Janati (freaking stupid, right? :|)
import json
from typing import List, cast

import aqt
from anki.hooks import addHook, wrap
from anki.tags import MARKED_TAG
from aqt import mw
from aqt.qt import *
from aqt.reviewer import Reviewer
from aqt.utils import downArrow

from . import Card_Info
from .Skip import burySkipped
from .Skip import try_unburySkipped

#// getting config information
config = mw.addonManager.getConfig(__name__)
speedFocus_addOn = config['  Speed Focus Add-on']
skipMethod = config['  Skip Method']
skip_shortcut = config ['Button_ Shortcut_ Skip Button'].lower()
showSkipped_shortcut = config ['Button_ Shortcut_ Show Skipped Button'].lower()
info_shortcut = config['Button_ Shortcut_ Info Button'].lower()
undo_shortcut = config['Button_ Shortcut_ Undo Button'].lower()

info_label = config['Button Label_ Info']
skip_label = config['Button Label_ Skip']
undo_label = config['Button Label_ Undo']



#// adding shortcuts to _shortcutKeys function in anki
# Uses the official hook instead of monkeypatching the private Reviewer._shortcutKeys.
def add_review_shortcuts(state, original):
    if state != "review":
        return
    self = mw.reviewer
    sched_ver = mw.col.sched.version
    if sched_ver > 2 or skipMethod == 1:
        original.append((skip_shortcut, lambda: burySkipped()))
        original.append((showSkipped_shortcut, lambda: try_unburySkipped()))
    else:
        original.append((skip_shortcut, lambda: self.nextCard()))
    original.extend([
    (info_shortcut, lambda: Card_Info._cs.toggle()),
    (undo_shortcut, lambda: mw.onUndo())
    ])


def inBrowser():
    current_deck = mw.col.decks.current()
    name =current_deck["name"]
    find= f'"deck:{name}"'
    if not mw.col.decks.is_filtered(current_deck["id"]):
        find += f' (rated:1 or is:due or is:new) -is:suspended'
    browser = aqt.dialogs.open("Browser", aqt.mw)
    browser.search_for(f"{find}")
    browser.update_history()

#add to context menu
def showSkipped_():
    try_unburySkipped()

def showContextMenu(r, m):
        a=m.addAction("הצג כרטיסים שדולגו")
        a.setShortcut(QKeySequence(showSkipped_shortcut))
        a.triggered.connect(showSkipped_)

addHook("Reviewer.contextMenuEvent", showContextMenu)

#// adding button links to link handler function
def linkHandler_wrap(reviewer, url):
    # sched_ver = mw.col.sched.version
    if url == "card_info":
        Card_Info._cs.toggle()
    elif url == "skip":
        burySkipped()
    elif url == "showSkipped":
        try_unburySkipped()
    elif url == "undo":
        mw.onUndo()
    elif url == "mark":
        mw.reviewer.onMark()
    elif url == "start_muted":
        mw.onUndo()
    elif url == "bury":
        mw.reviewer.onBuryNote()
    elif url == "replay":
        mw.reviewer.replayAudio()
    elif url == "browse_review":
        inBrowser()
    else:
        Review_linkHandelr_Original(reviewer, url)

Review_linkHandelr_Original = Reviewer._linkHandler
Reviewer._linkHandler = linkHandler_wrap

#// Speed focus remove conflicts
if speedFocus_addOn:
    SF_bottomHTML = """
var autoAnswerTimeout = 0;
var autoAgainTimeout = 0;
var autoAlertTimeout = 0;

var setAutoAnswer = function(ms) {
    clearTimeout(autoAnswerTimeout);
    autoAnswerTimeout = setTimeout(function () { pycmd('ans') }, ms);
}
var setAutoAgain = function(ms) {
    clearTimeout(autoAgainTimeout);
    autoAgainTimeout = setTimeout(function () { pycmd("ease1"); }, ms);
}
var setAutoAlert = function(ms) {
    clearTimeout(autoAlertTimeout);
    autoAlertTimeout = setTimeout(function () { pycmd("autoalert"); }, ms);
}"""
else:
    SF_bottomHTML = ""


def _update_mark_icon(self) -> None:
    self.bottom.web.eval(f"starclick({json.dumps(self.card.note().has_tag(MARKED_TAG))});")

#// Review Screen Bottombar HTML
def _bottomHTML(self):
    time_color = ""
    return f"""
    <style>
    button {{
        border-radius: 10px !important;
        }}
.buttonbar1 {{
border-radius: var(--border-radius-large);
  background-color: white; 
  color: black; 
  padding: 0px !important;
  min-width: 0px;
  position: absolute;
  top: -20px;
  min-height: 22px;
  width: 22px;
  box-shadow:none !important;
  display: block;
  border: 2px solid #ededed00 !important;
  }}

.buttonbar1:hover {{
  border: 2px solid #ededed !important;
}}

.nightMode .buttonbar1 {{
  background-color: rgb(44, 44, 44) !important; 
  color: black !important;
  padding: 0px !important;
  min-width: 0px !important;
  position: absolute !important;
  top: -11px !important;
  height: 22px  !important;
  width: 22px  !important;
  display: block !important;
  border: 2px solid #ededed00 !important;
  }}

.nightMode .buttonbar1:hover {{
  border: 2px solid #ededed !important;
}}
.nightMode svg {{
  fill: white;
}}

</style>

<center id=outer>
    <table id=innertable width=100% cellspacing=0 cellpadding=0>
        <tr>

            <!--options bar-->

            <td>
                <button type="button" class="buttonbar1" id="star" onclick="pycmd('mark');"
                    title="סמן או הסר את הסימון של הרשומה הנוכחית" style="right: 0px;">
                    <svg xmlns="http://www.w3.org/2000/svg" height="26" width="26" viewBox="-4 0 25 25">
                        <path stroke="null" id="svg_1"
                            d="m6.07975,16.6688l3.92807,-2.46982l3.92807,2.49609l-1.05082,-4.67689l3.4527,-3.15296l-4.55356,-0.42039l-1.77639,-4.41415l-1.77639,4.38787l-4.55356,0.42039l3.4527,3.15296l-1.05082,4.67689zm-2.25176,3.28434l1.62627,-7.38319l-5.45426,-4.96591l7.20563,-0.65687l2.80219,-6.96279l2.80219,6.96279l7.20563,0.65687l-5.45426,4.96591l1.62627,7.38319l-6.17983,-3.91493l-6.17983,3.91493zm6.17983,-9.32751z" />
                    </svg>
                </button>

                <button type="button" class="buttonbar1" onclick="pycmd('resched');" title="תזמון מחדש"
                    style="right: 27px;">
                    <svg xmlns="http://www.w3.org/2000/svg" height="25" width="25" viewBox="-2 0 25 25">
                        <path
                            d="M12,5V1L7,6l5,5V7c3.31,0,6,2.69,6,6s-2.69,6-6,6s-6-2.69-6-6H4c0,4.42,3.58,8,8,8s8-3.58,8-8S16.42,5,12,5z" />
                    </svg>
                </button>

                <button type="button" class="buttonbar1" onclick="pycmd('bury');" title="הטמן כרטיס (דחה את השאלה למחר)"
                    style="right: 55px;">
                    <svg  xmlns="http://www.w3.org/2000/svg" height="21" width="21"  viewBox="0 0 511.999 511.999" xml:space="preserve" fill="#000000">
                    <path d="M89.759,239.644l-45.647,45.647C-9.546,338.949-14.247,423.011,29.984,482.01 c58.999,44.231,143.059,39.529,196.719-14.129l45.648-45.647L89.759,239.644z"></path>
                    <path d="M29.984,482.011c58.999,44.231,143.059,39.529,196.719-14.129l45.648-45.647l-91.296-91.294 L29.984,482.011z"></path>
                    <path d="M395.163,147.262L113.67,428.754c-8.404,8.404-22.028,8.405-30.433,0.001l0,0 c-8.404-8.404-8.403-22.028,0.001-30.431l281.494-281.493L395.163,147.262z"></path>
                    <path d="M83.238,428.755c8.405,8.404,22.03,8.404,30.433-0.001l273.886-273.885l-15.217-15.216 L83.238,428.755z"></path>
                    <path d="M447.334,125.525c-16.807,16.807-44.056,16.807-60.863,0c-16.809-16.807-16.809-44.056,0-60.864 l-22.825-22.824c-29.413,29.413-29.413,77.099,0,106.511c29.413,29.413,77.099,29.413,106.511,0L447.334,125.525z"></path>
                    <path d="M386.47,125.525C386.469,125.524,386.469,125.524,386.47,125.525l-22.825,22.824l0,0 c29.413,29.413,77.099,29.413,106.511,0l-22.824-22.824C430.527,142.332,403.277,142.332,386.47,125.525z"></path>
                    <rect x="405.209" y="-6.187" transform="matrix(-0.7071 0.7071 -0.7071 -0.7071 794.1403 -169.1716)" width="53.795" height="172.146"></rect> <rect x="435.651" y="67.272" transform="matrix(-0.7071 0.7071 -0.7071 -0.7071 867.6194 -138.7625)" width="53.795" height="86.073"></rect>
                    </svg>
                </button>

                <button type="button" class="buttonbar1" onclick="pycmd('undo');" title="בטל" style="right: 90px;">
                    <svg xmlns="http://www.w3.org/2000/svg" height="25" width="25" viewBox="-2 0 25 25">
                        <path
                            d="M18.4 10.6C16.55 8.99 14.15 8 11.5 8c-4.65 0-8.58 3.03-9.96 7.22L3.9 16c1.05-3.19 4.05-5.5 7.6-5.5 1.95 0 3.73.72 5.12 1.88L13 16h9V7l-3.6 3.6z" />
                    </svg>
                </button>

                <button type="button" class="buttonbar1" onclick="pycmd('replay');"
                    title="השמע את האודיו או הווידאו של כרטיס" style="right: 120px;">
                    <svg xmlns="http://www.w3.org/2000/svg" height="25" width="25" viewBox="-2 1 25 25">
                        <path
                            d="M12,2C6.48,2,2,6.48,2,12s4.48,10,10,10s10-4.48,10-10S17.52,2,12,2z M12,20c-4.41,0-8-3.59-8-8s3.59-8,8-8s8,3.59,8,8 S16.41,20,12,20z M9.5,16.5l7-4.5l-7-4.5V16.5z" />
                    </svg>
                </button>
                
                <!-- <button type="button" class="buttonbar1" onclick="pycmd('start_muted');" title="כבה זמנית צלילים"
                    style="right: 150px;">
                    <svg xmlns="http://www.w3.org/2000/svg" height="25" width="25" viewBox="-4 0 25 25">
                        <path stroke="null" id="svg_1"
                            d="m12.21104,19.6367l0,-1.70862q2.57641,-0.77163 4.20991,-2.96252t1.6335,-4.97428q0,-2.78339 -1.62022,-4.98806q-1.62022,-2.20467 -4.22319,-2.94874l0,-1.70862q3.29355,0.77163 5.36531,3.45857q2.07175,2.68694 2.07175,6.18684t-2.07175,6.18684q-2.07175,2.68694 -5.36531,3.45857zm-11.68681,-6.31086l0,-6.614l4.24975,0l5.31218,-5.51167l0,17.63733l-5.31218,-5.51167l-4.24975,0zm11.15559,1.3228l0,-9.28716q1.46085,0.46849 2.32408,1.76373t0.86323,2.89362q0,1.57082 -0.87651,2.86607t-2.3108,1.76373zm-3.18731,-9.2596l-3.00138,2.9763l-3.37324,0l0,3.307l3.37324,0l3.00138,3.00386l0,-9.28716zm-2.49673,4.6298z" />
                    </svg>
                </button> -->

            </td>

            <!--end of options bar-->

            <td width=50 align=left valign=top id=edit class=stat>
                <button title="מקש קיצור: E" onclick="pycmd('edit');">
                    עריכה
                </button>

            </td>

            <td width=50 align=left valign=top id=info class=stat>
                <button title="מקש קיצור: {info_shortcut.upper()}" onclick="pycmd('card_info');" {info_label}>מידע
                </button>
            </td>

            <td align=center valign=top id=middle>
            </td>

            <td width=50 align=right valign=top class=stat>
                <button title="מקש קיצור: {skip_shortcut.upper()}" onclick="pycmd('skip');" {skip_label}>דלג
                </button>
            </td>
            <td width=50 align=right valign=top class=stat> <button title="מקש קיצור: {undo_shortcut}"
                    onclick="pycmd('undo');" {undo_label}>בטל פעולה<br>אחרונה / חזור<br>לשאלה קודמת</button> </td>
            <td width=50 align=right valign=top class=stat style='color: {time_color}'>
                                <span id=time class=stattxt style="    top: 26px !important; left: 34px;   position: fixed;"></span>
                <button onclick="pycmd('more');">
                    אפשרויות <br> נוספות {downArrow()}

                </button>
            </td>
        </tr>
    </table>
</center>
<script>
function starclick(star_checked) {{
    let notetypeelement = document.getElementById("star");
    if (star_checked == true) {{
        notetypeelement.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" height="27" width="26" viewBox="-2 3 25 25">
                        <path stroke="null" id="svg_1"
                            d="M5.825,22 L7.45,14.975 2,10.25 9.2,9.625 12,3 14.8,9.625 22,10.25 16.55,14.975 18.175,22 12,18.275Z" />
                    </svg>`;
      }} else {{
        notetypeelement.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" height="26" width="26" viewBox="-4 0 25 25">
                        <path stroke="null" id="svg_1"
                            d="m6.07975,16.6688l3.92807,-2.46982l3.92807,2.49609l-1.05082,-4.67689l3.4527,-3.15296l-4.55356,-0.42039l-1.77639,-4.41415l-1.77639,4.38787l-4.55356,0.42039l3.4527,3.15296l-1.05082,4.67689zm-2.25176,3.28434l1.62627,-7.38319l-5.45426,-4.96591l7.20563,-0.65687l2.80219,-6.96279l2.80219,6.96279l7.20563,0.65687l-5.45426,4.96591l1.62627,7.38319l-6.17983,-3.91493l-6.17983,3.91493zm6.17983,-9.32751z" />
                    </svg>`;
      }}
  }}
time = {self.card.time_taken() // 1000};
{SF_bottomHTML}

</script>
"""
#// replacing/wrapping functions
from aqt import gui_hooks
gui_hooks.state_shortcuts_will_change.append(add_review_shortcuts)
Reviewer._update_mark_icon = wrap(Reviewer._update_mark_icon, _update_mark_icon, 'after')
Reviewer._bottomHTML = _bottomHTML


#הסתרת הפלוס בין המספרים של השאלות שנשארו במסך מבחן
# TODO: להעביר לתוסף של מראה כפתורי תשובה
def _remaining_(self) -> str:
    if not self.mw.col.conf["dueCounts"]:
        return ""

    counts: List[Union[int, str]]
    if v3 := self._v3:
        idx, counts_ = v3.counts()
        counts = cast(List[Union[int, str]], counts_)
    else:
        # v1/v2 scheduler
        if self.hadCardQueue:
            # if it's come from the undo queue, don't count it separately
            counts = list(self.mw.col.sched.counts())
        else:
            counts = list(self.mw.col.sched.counts(self.card))
        idx = self.mw.col.sched.countIdx(self.card)

    counts[idx] = f"<u>{counts[idx]}</u>"

    return f"""

    <span class=remains style='cursor: pointer; z-index:2;' onclick='event.stopPropagation(); return pycmd("browse_review")'  id="ad"
    onmouseenter="remain_styling(this)"
    onmouseleave="a =document.getElementById('ad'); a.style.textDecoration = ''; a.style.border = ''">
<span class=new-count>{counts[0]}</span>&nbsp 
<span class=learn-count>{counts[1]}</span>&nbsp
<span class=review-count>{counts[2]}</span>
</span>

    <script>
    function remain_styling(obj) {{
        obj.style.cursor ='pointer';
        obj.style.border = '4px solid gray';
        obj.style.borderRadius = '10px';"
    }}

</script>
    
"""

aqt.reviewer.Reviewer._remaining = wrap(aqt.reviewer.Reviewer._remaining, _remaining_)

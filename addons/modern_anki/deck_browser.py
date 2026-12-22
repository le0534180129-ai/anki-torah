import html

import aqt.main
from anki.decks import DeckTreeNode, DeckId, DeckCollapseScope
from anki.hooks import wrap
from anki.utils import pointVersion
from aqt import gui_hooks
from aqt.deckbrowser import DeckBrowser, RenderDeckNodeContext, DeckBrowserBottomBar
from aqt.operations.deck import add_deck_dialog, set_current_deck
from aqt.utils import *

from .sql_querys import *
from .html_s import *
from .config import *
from .utils import *

DECK_NAME_TODAY = "%^$$מבחן_היום_או_באיחור$$^%"

addon = mw.addonManager.addonFromModule(__name__)
base = "/_addons/" + addon
last_overdue_alert = lambda: get_config()["last_overdue_alert"]
alert_overdue = lambda: get_config()["alert_overdue"]
in_search = False
search_str = ""
search_len = 0

current_epoch = 0
start_of_anki_epoche_day = 0
next_anki_day_start = 0
days_from_crt = 0

all_decks_stats: {int: dict} = {}
sub_decks_html = {}
_body = nav() + f"""
<div class="d-flex">
    <!-- main container -->
    <div class="mx-sm-0 mx-lg-auto container d-flex flex-sm-nowrap flex-wrap ">
        <!-- decks container -->
        %(tree)s
        <!-- end decks container -->
        <!-- עמודת סטטיסטיקות -->
        %(stats)s
        <!--סוף עמודת סטטיסטיקות -->
    </div>
</div>  
<script> 
let row;
let parent;
let child;
</script> 
  """


def update_times():
    global current_epoch, start_of_anki_epoche_day, next_anki_day_start, days_from_crt
    current_epoch = int(time.time())
    start_of_anki_epoche_day = get_beginning_of_current_day_epoch()
    next_anki_day_start = start_of_anki_epoche_day + 86400
    days_from_crt = (start_of_anki_epoche_day - mw.col.crt) // 86400


def update_decks_stats():
    global all_decks_stats
    sql_query = decks_stats_query.format(
        days_from_crt=days_from_crt,
        current_epoch_1200=current_epoch + 1200,
        next_anki_day_start=next_anki_day_start,
        next_anki_day_start_86400=next_anki_day_start + 86400,
        days_from_crt_1=days_from_crt + 1,
        start_of_anki_epoche_day=start_of_anki_epoche_day
    )
    db_decks_stats = mw.col.db.all(sql_query)
    # Bug fix: start from scratch each render, otherwise a deck that became empty
    # (no row returned by the GROUP BY) kept showing its old numbers.
    all_decks_stats = {}
    for deck in db_decks_stats:
        stats = {}
        stats["overdue"] = deck[1] or 0
        stats["total_cards"] = deck[2] or 0
        stats["tomorrow"] = deck[3] or 0
        stats["today"] = deck[4] or 0
        stats["suspended"] = deck[5] or 0
        stats["answered"] = deck[6] or 0
        stats["new"] = deck[7] or 0
        all_decks_stats[deck[0]] = stats


def renderStats(self, _old):
    # כלל הכרטיסים לפי סוג
    # שייך להיום ולעוגה
    update_times()
    sql = stats_query.format(
        tommorow_days_from_crt=days_from_crt + 1,
        next_anki_day_start=next_anki_day_start,
        days_from_crt=days_from_crt,
        current_epoch_1200=current_epoch + 1200,
        start_of_anki_epoche_day=start_of_anki_epoche_day
    )
    # showText(sql, copyBtn=True)
    res = mw.col.db.first(sql)
    new = res[0] or 0
    learn = res[1] or 0
    review = res[2] or 0
    buried = res[3] or 0
    suspended = res[4] or 0
    young = res[5] or 0
    mature = res[6] or 0
    due = res[7] or 0
    overdue = res[8] or 0
    added = res[9] or 0

    # total = new+learn+review

    # חזרות היום
    sql = f"""
    SELECT COUNT(cid) FROM revlog WHERE id >= {start_of_anki_epoche_day}000
    """
    studied_rescheduled = mw.col.db.first(sql)[0] or 0
    total = due + overdue + new + studied_rescheduled
    _p = safe_division(100, total)

    def progress_width(count):
        if count == 0:
            return "max-width: 0% !important; min-width: 0% !important;"
        else:
            return f"width:{count * _p}%"

    new_p = progress_width(new)
    due_p = progress_width(due)
    overdue_p = progress_width(overdue)
    studied_rescheduled_p = progress_width(studied_rescheduled)
    stats_continer = (stats_conatiner_first_row.format(
        total=due + overdue + new,
        added=added,
        studied_rescheduled_p=studied_rescheduled_p,
        studied_rescheduled=studied_rescheduled if studied_rescheduled != 0 else "",
        due_p=due_p,
        due=due if due != 0 else "",
        overdue_p=overdue_p,
        overdue=overdue if overdue != 0 else "",
        new_p=new_p,
        new=new if new != 0 else ""
    )
                      + stats_conatiner_second_row
                      + stats_conatiner_third_row)

    total_vals = sum([new, learn, review, buried, suspended, young, mature])
    stats_script = stats_js.format(mature=mature,
                                   mature_percent=round(safe_division(mature, total_vals) * 100, 2),
                                   young=young,
                                   young_percent=round(safe_division(young, total_vals) * 100, 2),
                                   new=new,
                                   new_percent=round(safe_division(new, total_vals) * 100, 2),
                                   learn=learn,
                                   learn_percent=round(safe_division(learn, total_vals) * 100, 2),
                                   suspended=suspended,
                                   suspended_percent=round(safe_division(suspended, total_vals) * 100, 2),
                                   buried=buried,
                                   buried_percent=round(safe_division(buried, total_vals) * 100, 2)
                                   )

    return _old(self) + stats_continer + stats_script


def renderDeckTree(self, top: DeckTreeNode, _old) -> str:
    update_times()
    update_decks_stats()
    global in_search
    buf = deck_tree_top
    if in_search:
        buf += reset_search_button
    buf += search_row
    ctx = RenderDeckNodeContext(current_deck_id=self.mw.col.conf["curDeck"])

    if top.children[0].name == "ברירת-מחדל" and retlen("") == 0:  # new user
        buf += deck_browser_new_user
    else:
        update_times()

        for child in top.children:
            buf += self._render_deck_node(child, ctx)[0]

    buf += deck_tree_buttom

    if in_search and search_len == 0:
        showInfo(f'לא נמצאו חפיסות תואמות לחיפוש "{search_str}"')
        mw.moveToState("deckBrowser")
    in_search = False
    return buf


def render_deck_node(self, node: DeckTreeNode, ctx: RenderDeckNodeContext, _old) -> str:
    return renderdecknode(node, ctx)


def renderdecknode(node: DeckTreeNode, ctx: RenderDeckNodeContext, parent_name="") -> (
str, int, int, int, int, int, int, int):
    global in_search, search_str, search_len

    stats: dict = all_decks_stats.get(node.deck_id)
    if stats:
        overdue = stats["overdue"]
        all_deck_cards = stats["total_cards"]
        tomorrow = stats["tomorrow"]
        today = stats["today"]
        suspended = stats["suspended"]
        studied_rescheduled = stats["answered"]
        new_c = stats["new"]
    else:
        # showText(f"""{full_deck_name} לא נמצא get""")
        overdue, all_deck_cards, tomorrow, today, suspended, studied_rescheduled, new_c = 0, 0, 0, 0, 0, 0, 0

    full_deck_name = parent_name + node.name
    childs_buf = ""
    for child in node.children:
        c_buf, child_overdue, child_all_deck_cards, child_tomorrow, child_today, child_suspended, child_studied_rescheduled, child_new_c = renderdecknode(
            child, ctx, full_deck_name)
        if not in_search:
            childs_buf += c_buf
        overdue += child_overdue
        all_deck_cards += child_all_deck_cards
        tomorrow += child_tomorrow
        today += child_today
        suspended += child_suspended
        studied_rescheduled += child_studied_rescheduled
        new_c += child_new_c
    # name, collapse, icon
    if node.collapsed and not in_search:
        prefix = "collapsed"
    else:
        prefix = ""

    if in_search:
        indent = "&nbsp;"
    else:
        indent = "&nbsp;" * 6 * (node.level - 1)

    if node.deck_id == ctx.current_deck_id:
        klass = "current"
    else:
        klass = ""

    if parent_name != "":
        parent_name += ""
    if in_search:
        if search_str not in node.name:
            buf = ""
            for child in node.children:
                buf += renderdecknode(child, ctx)[0]
            return buf, overdue, all_deck_cards, tomorrow, today, suspended, studied_rescheduled, new_c
        else:
            search_len += 1

    total = safe_division(100, (studied_rescheduled + node.new_count + node.review_count + node.learn_count))
    total_due_limited = node.new_count + node.review_count + node.learn_count  # limited by deck options

    due_unlimited = today + overdue - node.learn_count - node.review_count if today + overdue - node.learn_count > node.review_count else 0

    buf = f"""
        <div class="deck ui-draggable ui-draggable-handle ui-droppable" did="{node.deck_id}">
        <div
                 class="row me-0 rounded accordion-button collapsed  p-1 border border-1 border-secondary-subtle button {klass}" 
                        onclick="return pycmd('open:{node.deck_id}')"
                        oncontextmenu='return pycmd("opts:{node.deck_id}");'
                        id="{node.deck_id}"
                        did="{node.deck_id}"
                        onclick='if(event.shiftKey) return pycmd("select:{node.deck_id}")'>
        """

    # deck link
    if node.children and not in_search:
        collapse = (f"""<a
                    class="collapse-button {prefix}"
                    onclick='event.stopPropagation();this.classList.toggle("collapsed"); return pycmd(\"collapse:{node.deck_id} \")' 
                    ></a>""")
    else:
        collapse = """<a  class="non-collapse-button"></a>"""

    if node.filtered:
        extraclass = "filtered"
        def_img = "CustomStudySession"
    else:
        extraclass = ""
        def_img = "default"

    buf += """
    <div class="col-5 %s row" href=#" style="flex-grow: unset; padding: unset; width: 47%%" did=%d>
        <div class="col p-0" style="flex: 0;">
        %s 
        </div>
        <div class="col">        
            <img src="%s/user_files/assets/deck_icons/%s.png"
            alt=""
            class="rounded img-fluid deck_img"> 
            %s
            %s
    """ % (extraclass,
           node.deck_id,
           indent,
           base,
           def_img,
           collapse,
           #mark the letters of search in search result
           html.escape(node.name).replace(search_str, f"""<span style="background-color: rgba(99, 113, 165, 0.5);">{search_str}</span>""")
                      if in_search else html.escape(node.name)
            )

    if all_deck_cards and all_deck_cards > 0:
        if suspended > 0:
            suspended_border_style = "style= 'border-color: rgb(154, 229, 229); border-width: 2px;'"
            suspended_tooltip = """<br><span style="color:rgb(154, 229, 229)"> מתוכן שאלות מושהות: %d</span>""" % (
                suspended)
        else:
            suspended_border_style = ""
            suspended_tooltip = ""

        buf += """<span class='col count totaldeck-count tooltip_bar' %s>
                        %s
                    <span class="tooltiptext tooltip-top">סך הכל שאלות בחפיסה זו: %s %s""" % (
            suspended_border_style, all_deck_cards, all_deck_cards, suspended_tooltip)
        buf += """ </span>
                </span>"""

    buf += """        </div>
    </div>"""

    def progress_width(count):
        if count == 0:
            return "max-width: 0% !important; min-width: 0% !important;"
        else:
            return f"width:{count * total}%"

    studied_rescheduled_precent = progress_width(studied_rescheduled)
    new_precent = progress_width(node.new_count)
    review_precent = progress_width(node.review_count)
    learn_precent = progress_width(node.learn_count)

    # new_c = nonzeroColour(node.new_count, "new-count")
    # review = nonzeroColour(node.review_count, "review-count")
    # learn = nonzeroColour(node.learn_count, "learn-count")
    buf += '<div class="col-1 tooltip_bar" style="padding: 0px; width: 12%;">'
    if all_deck_cards == 0:  # חפיסה ריקה
        buf += empty_icon
    elif total_due_limited == 0:  # הושלם
        buf += finished_icon
    elif node.filtered:  # מסונן
        buf += filtered_icon
    elif overdue:  # באיחור
        buf += overdue_icon(overdue)
    else:  # נותרו מהיום
        buf += due_icon

    buf += "</div>"
    # deck progress
    buf += """    <div class="col-3"  style="padding-right: calc(var(--bs-gutter-x) * .2);  padding-left: calc(var(--bs-gutter-x) * .2)";>
                <div class="progress" style="height: 1.5rem; width: 100%;">
    """

    def progress_bar_part(background, style, part_tooltip, num):
        return f"""
        <div class="progress-bar {background}  tooltip_bar" style="{style}">
            <span class="tooltiptext tooltip-top">{part_tooltip}</span>
            {num}
        </div>
        """

    if sum([node.new_count, node.review_count, node.learn_count]) > 0:
        buf += progress_bar_part("bg-secondary", studied_rescheduled_precent, "חזרות שנעשו היום",
                                 studied_rescheduled if studied_rescheduled != 0 else "")

        buf += progress_bar_part("bg-new", new_precent, f"""
                        כרטיסים חדשים:{node.new_count if node.new_count != 0 else ""}
                        {f"<br>({new_c - node.new_count} מעבר למגבלה היומית)" if new_c - node.new_count > 0 else ""}""",
                                f"{node.new_count if node.new_count > 0 else ''} {'(' + str(new_c - node.new_count) +')' if new_c - node.new_count > 0 else ''}")

        buf += progress_bar_part("bg-learn", learn_precent, "בלימוד",
                                 node.learn_count if node.learn_count != 0 else "")

        buf += progress_bar_part("bg-review", review_precent, f"""
                        כרטיסים המתוזמנים לחזרה:{node.review_count if node.review_count != 0 else ""}
                        {f"<br>({due_unlimited} מעבר למגבלה היומית)" if due_unlimited != 0 else ""}
                        {f"<br><span style='color:#0d6efd'>({new_c - node.new_count} חדשים מעבר למגבלה היומית)</span>" if node.new_count == 0 and new_c - node.new_count > 0 else ""}""",
                                 node.review_count if node.review_count >= due_unlimited and node.review_count > 0 else "" + f"{node.review_count} ({due_unlimited})" if node.review_count != 0 else "")

    elif studied_rescheduled > 0:
        if tomorrow > 0 and not node.filtered:
            buf += progress_bar_part("bg-secondary", "width:50%", "חזרות שנעשו היום",
                                     studied_rescheduled if studied_rescheduled != 0 else "")
            buf += progress_bar_part("bg-info", "width:50%", "כמות השאלות שמתוזמנות למחר (לא כולל חדשים ובלימוד)",
                                     tomorrow if tomorrow != 0 else "")
        else:
            buf += progress_bar_part("bg-secondary", "width:100%", "חזרות שנעשו היום",
                                     studied_rescheduled if studied_rescheduled != 0 else "")
    elif tomorrow > 0 and not node.filtered:
        buf += progress_bar_part("bg-info", "width:100%", "כמות השאלות שמתוזמנות למחר (לא כולל חדשים ובלימוד)",
                                 tomorrow if tomorrow != 0 else "")

    buf += deck_row_buttons.format(deck_id=node.deck_id)
    buf += """
              </div>
              """  # </h2>""" % node.deck_id


    all_childs_buf = f"""
<div  id="collapse{node.deck_id}"
class="" style="transition:transform 0.1s ease-out 0s; transform:scaleY(0); transform-origin: center top;">
{childs_buf}
</div>
"""

    if not node.collapsed or in_search:
        buf += all_childs_buf.replace('transform:scaleY(0);', 'transform:scaleY(1);', 1)
    # else:
    #     buf += f"""<div  id="collapse{node.deck_id}"
    #                     class="accordion-collapse collapse" style="transition: height 0.2s ease;"
    #                     >"""
    #
    # buf +=
    buf += """"""
    #
    sub_decks_html[node.deck_id] = all_childs_buf

    buf += """</div>"""
    return buf, overdue, all_deck_cards, tomorrow, today, suspended, studied_rescheduled, new_c
    # return buf


# hide menubar
def _show_menubar(*args) -> None:
    mw.form.menubar.setMaximumSize(0, 0)
    mw.form.menubar.setMinimumSize(0, 0)


def open_stats_on_all_decks():
    stats_dialog: aqt.stats.NewDeckStats = aqt.dialogs.open("NewDeckStats", mw)
    stats_dialog.form.web.eval("""setTimeout(() => {
                                document.querySelector("label>input[value='2']").click();},1000)""")

# <<<<<<<<<<<<<<<<<<<<<<--------->>>>>>>>>>>>>>>>>>>>>
def linkHandler(self:DeckBrowser, url: str, _old) -> Any:
    mw.hide_menubar()
    mw.form.menubar.setMaximumSize(0, 0)
    # print(url)
    arg = ""
    if ":" in url:
        (cmd, arg) = url.split(":", 1)
    else:
        cmd = url
    if cmd == "collapse":
        # self._collapse(DeckId(int(arg)))
        did = int(arg)
        if pointVersion() > 231001:
            node = self.mw.col.decks.find_deck_in_tree(self._render_data.tree, did)
        else:
            node = self.mw.col.decks.find_deck_in_tree(self._dueTree, did)
        # for child in node.children:
        if node:
            node.collapsed = not node.collapsed
            mw.col.decks.set_collapsed(deck_id=did, collapsed=node.collapsed, scope=DeckCollapseScope.REVIEWER)
        if not mw.pm.reduce_motion():
            if node.collapsed:
                self.web.eval(f'''
                row = document.getElementById("collapse{arg[:-1]}");
                            row.style.transform = "scaleY(0)";
                            setTimeout(() => {{
                row.remove()
                }}, "100");''')
            else:
                ctx = RenderDeckNodeContext(current_deck_id=self.mw.col.conf["curDeck"])
                self._render_deck_node(node, ctx)
                self.web.eval(f"""
                row = document.getElementById({arg});
                parent = row.parentElement;
                parent.insertAdjacentHTML('beforeend', `{sub_decks_html[int(arg)]}`);
                round_bars();
                window.getComputedStyle(parent.children[parent.childElementCount-1]).transform
                setTimeout(() => {{
                    parent.children[parent.childElementCount-1].style.transform = "scaleY(1)";
                    const deckElement = $("div.deck");
                    if (deckElement.hasClass("ui-draggable")) {{
                        try {{
                            deckElement.draggable("destroy");
                        }} catch (error) {{
                            console.error("Error destroying draggable:", error);
                        }}
                    }}
                    const topLevelDragRowElement = $("div.top-level-drag-row");
                    if (topLevelDragRowElement.hasClass("ui-droppable")) {{
                        try {{
                            topLevelDragRowElement.droppable("destroy");
                        }} catch (error) {{
                            console.error("Error destroying droppable:", error);
                        }}
                    }}
                }}, "1");
                 setTimeout(() => {{
                drag_drop ();
                }}, "1");
            """)
        else:
            if node.collapsed:
                self.web.eval(f"""
                row = document.getElementById("collapse{arg[:-1]}");
                row.remove();
                """)
            else:
                ctx = RenderDeckNodeContext(current_deck_id=self.mw.col.conf["curDeck"])
                self._render_deck_node(node, ctx)
                self.web.eval(f"""
                row = document.getElementById({arg});
                parent = row.parentElement;
                parent.insertAdjacentHTML('beforeend', `{sub_decks_html[int(arg)].replace('transform:scaleY(0);', 'transform:scaleY(1);', 1)}`);
                window.getComputedStyle(parent.children[parent.childElementCount-1]).transform;
                round_bars();
                setTimeout(() => {{
                    const deckElement = $("div.deck");
                    if (deckElement.hasClass("ui-draggable")) {{
                        try {{
                            deckElement.draggable("destroy");
                        }} catch (error) {{
                            console.error("Error destroying draggable:", error);
                        }}
                    }}
                    const topLevelDragRowElement = $("div.top-level-drag-row");
                    if (topLevelDragRowElement.hasClass("ui-droppable")) {{
                        try {{
                            topLevelDragRowElement.droppable("destroy");
                        }} catch (error) {{
                            console.error("Error destroying droppable:", error);
                        }}
                    }}
                }}, "1");
                 setTimeout(() => {{
                drag_drop ();
                }}, "1");
                """)
    elif cmd == "Stats":
        open_stats_on_all_decks()
        # mw.onStats()  # סטטיסטיקות
    elif cmd == "select":
        set_current_deck(parent=self.mw, deck_id=DeckId(int(arg))).run_in_background()
    ############
    elif cmd == "filtoday":
        alert_if_too_much_overdue("is:due -prop:due=0")
        create_temp_filtered_deck("prop:due=0")
    elif cmd == "filoverdue":
        create_temp_filtered_deck("is:due -prop:due=0")
    elif cmd == "filall":
        create_temp_filtered_deck("is:due -is:suspended -is:buried -rated:1")
    elif cmd == "filall_with_new":
        create_temp_filtered_deck("(is:due or is:new) -is:suspended -is:buried -rated:1")
    elif cmd == "rev_new":
        create_temp_filtered_deck("is:new -is:suspended -is:buried")
    ############
    elif cmd == "menuCol":
        mw.form.menuCol.exec(QCursor.pos())
    elif cmd == "deckBrowser":
        mw.moveToState("deckBrowser")
    elif cmd == "add_deck":
        if op := add_deck_dialog(parent=mw):
            op.run_in_background()
    elif cmd == "FilteredDialog":
        aqt.dialogs.open("FilteredDeckConfigDialog", aqt.mw)
    elif cmd == "AddCard":
        mw.onAddCard()
    elif cmd == "onBrowse":
        mw.onBrowse()
    elif cmd == "menu_Help":
        mw.form.menuHelp.exec(QCursor.pos())  ############
    elif cmd == "browser_search":
        inBrowser(str(arg))
    elif cmd == "search_decks":
        in_deck_search(str(arg))
    ################
    elif cmd == "Add_deck_Card":
        AddCard(DeckId(int(arg)))
    elif cmd == "browser_deck":
        deck = aqt.mw.col.decks.get(int(arg))
        deckName = deck['name']
        browser = aqt.dialogs.open("Browser", aqt.mw)
        browser.search_for(f"\"deck:{deckName}\"")
    elif cmd == "add_sub_deck":
        on_create(DeckId(int(arg)))
    ################
    elif cmd == "manual":
        openmanual(str(arg))
    ################
    elif cmd == "v2upgradeinfo":
        if self.mw.col.sched_ver() == 1:
            link_to_web = "https://faqs.ankiweb.net/the-anki-2.1-scheduler.html"
        else:
            link_to_web = "https://faqs.ankiweb.net/the-2021-scheduler.html"
        showInfo(f"""
מתזמן V3 הוא מתזמן חדש יותר הקובע את סדר החזרות של אנקי.<br />גרסא זו תומכת רק בשיטת התזמון החדשה ולכן נצרך לעדכן אליה.&nbsp;<br /><a href="{link_to_web}" target="_blank" rel="noopener">לפרטים נוספים באתר אנקי באנגלית לחץ כאן</a>
        """, textFormat="rich", title="מתזמן V3")
    else:
        return _old(self, url)


def updateRenderingMethods():
    DeckBrowser._body = _body
    DeckBrowser._renderDeckTree = wrap(DeckBrowser._renderDeckTree, renderDeckTree, 'around')
    DeckBrowser._render_deck_node = wrap(DeckBrowser._render_deck_node, render_deck_node, 'around')
    DeckBrowser._renderStats = wrap(DeckBrowser._renderStats, renderStats, 'around')
    mw.show_menubar = wrap(mw.show_menubar, _show_menubar, 'after')
    # <<<<<<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>
    DeckBrowser._linkHandler = wrap(DeckBrowser._linkHandler, linkHandler, 'around')
    DeckBrowser._drawButtons = wrap(DeckBrowser._drawButtons, drawButtons, 'around')


# helpers
# מחיקת הסרגל העליון
def drawButtons(self, _old):
    self.bottom.web.stdHtml("""<style>
#outer{{
 height:0px;
}}
 </style>
      <script>
document.body.style.margin=0
</script>""", css=[], js=[], context=DeckBrowserBottomBar(self), )
    self.bottom.web.setFixedHeight(int(0))


mw.toolbar.web.setVisible(False)


def in_deck_search(find):
    if retlen("") == 0:
        showInfo(
            " אין כרגע שאלות במאגר. \n עיין במדריכים שבתפריט \"עזרה\" למידע כיצד להשתמש בתוכנה בצורה טובה ויעילה. \nלבירורים ושאלות ניתן לפנות למייל התמיכה הטכנית: anki4tora@gmail.com\nבהצלחה!")
        return
    global in_search, search_str, search_len
    search_len = 0
    in_search = True
    search_str = find
    mw.moveToState("deckBrowser")

    # search_str = ""
    # search_len = 0


def create_temp_filtered_deck(_filter_string):
    if retlen(_filter_string) > 0:
        if (old_f_deck := mw.col.decks.id_for_name(DECK_NAME_TODAY)) != None:
            mw.col.decks.remove([old_f_deck])
        f_deck_id = mw.col.decks.new_filtered(DECK_NAME_TODAY)
        f_deck = mw.col.decks.current()
        f_deck['resched'] = True
        f_deck['delays'] = None
        f_deck['terms'] = [[_filter_string, 10000, 6]]
        mw.col.decks.save(f_deck)
        mw.col.sched.rebuild_filtered_deck(f_deck_id)
        try:
            mw.moveToState("review")
        except Exception:
            from .errlog import log_error
            log_error("moving to review after creating the temporary filtered deck")
    else:
        if _filter_string == "prop:due=0":
            showInfo("סיימת את החזרה על הכרטיסים המתוזמנים להיום.")
        elif _filter_string == "is:due -prop:due=0":
            showInfo("אין כרטיסים באיחור.")
        elif _filter_string == "is:due -is:suspended -is:buried -rated:1":
            showInfo("סיימת את החזרה על כל הכרטיסים שתוזמנו עד עכשיו.")
        else:
            pass


def save_conf(state, confVal):
    config = mw.addonManager.getConfig(__name__)
    config[confVal] = state
    mw.addonManager.writeConfig(__name__, config)


def too_much_overdue_alert_set(self: aqt.preferences.Preferences):
    config = mw.addonManager.getConfig(__name__)
    self.form.alert_overdue = QCheckBox('הצג התרעה אם מתחילה חזרה על היום ויש יותר מ50 שאלות באיחור', mw)
    self.form.alert_overdue.setChecked(config['alert_overdue'])
    self.form.verticalLayout_16.addWidget(self.form.alert_overdue)
    qconnect(self.form.alert_overdue.stateChanged, lambda state, confVal='alert_overdue': save_conf(state, confVal))


aqt.preferences.Preferences.setup_global = wrap(aqt.preferences.Preferences.setup_global, too_much_overdue_alert_set,
                                                "after")


def alert_if_too_much_overdue(deck_name):
    today_str = str(datetime.date.today())
    if alert_overdue():
        if last_overdue_alert() != today_str:
            if str(last_overdue_alert()) != today_str:
                save_conf(today_str, 'last_overdue_alert')
                overdue_count = len(mw.col.find_cards(deck_name))
                if overdue_count > 50:
                    showWarning(
                        f"שים לב! כרגע יש באיחור {overdue_count} שאלות. מומלץ להשלים אותן כדי לא לשכוח את הנלמד.\n \n(הודעה זו מופיעה פעם ביום וניתן לבטלה בתפריט \"קובץ\">\"העדפות\">\"חזרה\").")


def remove_temp_filtered_deck_in_main(state, _oldstate):
    if state == "deckBrowser":
        if (old_f_deck := mw.col.decks.id_for_name(DECK_NAME_TODAY)) is not None:
            mw.col.decks.remove([old_f_deck])
        try:  # hide reviewer edit bar
            mw.reviewer.more_toolbar.hide()
        except AttributeError:  # the toolbar exists only if the "Edit Field During Review" add-on created it
            pass


gui_hooks.state_will_change.append(remove_temp_filtered_deck_in_main)

sql_to_get_count_of_cards_n_decks = """
SELECT count(*) FROM cards 
UNION
SELECT count(id) FROM decks """
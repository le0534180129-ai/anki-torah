from __future__ import annotations

from aqt import mw


def nav(context: None | str =None):
    write = ""
    if context == "reviewer":
        if mw.state == "review":
            curr_name = mw.col.decks.current()["id"]
        else:
            curr_name = ""

        write = f"""
                    <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("Add_deck_Card:{curr_name}")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" enable-background="new 0 0 24 24" height="24px"
                        viewBox="-3 0 24 24" width="24px" fill="var(--bs-body-color)">
                        <rect fill="none" height="24" width="24" />
                        <path
                            d="M3,10h11v2H3V10z M3,8h11V6H3V8z M3,16h7v-2H3V16z M18.01,12.87l0.71-0.71c0.39-0.39,1.02-0.39,1.41,0l0.71,0.71 c0.39,0.39,0.39,1.02,0,1.41l-0.71,0.71L18.01,12.87z M17.3,13.58l-5.3,5.3V21h2.12l5.3-5.3L17.3,13.58z" />
                    </svg> <span class="d-none d-lg-inline">כתוב שאלה</span>
                    <span class="tooltiptext tooltip-bottom">הוסף שאלה ותשובה</span> </span>
            </li>"""
    return f""" 

<nav class="navbar navbar-expand fixed-top bg-body-tertiary w-100 anki-navbar sticky-top"   id="navbar">
    <div class="container-fluid p-0">
        <ul class="navbar-nav mb-auto" style="list-style-type: none; padding-inline-start:0px; margin-bottom:0px;">
            <li class="nav-item" href=# onclick='pycmd("menuCol")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="24px" height="24px" viewBox="0 0 24 24"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path d="M3 18h18v-2H3v2zm0-5h18v-2H3v2zm0-7v2h18V6H3z" />
                    </svg>
                    <span class="d-none d-lg-inline">תפריט</span>
                    <span class="tooltiptext tooltip-bottom">תפריט<br> "קובץ"</span>
                </span>
            </li>
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("deckBrowser")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="24px" height="24px" viewBox="-2 0 24 24"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path
                            d="M19 15v4H5v-4h14m1-2H4c-.55 0-1 .45-1 1v6c0 .55.45 1 1 1h16c.55 0 1-.45 1-1v-6c0-.55-.45-1-1-1zM7 18.5c-.82 0-1.5-.67-1.5-1.5s.68-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5zM19 5v4H5V5h14m1-2H4c-.55 0-1 .45-1 1v6c0 .55.45 1 1 1h16c.55 0 1-.45 1-1V4c0-.55-.45-1-1-1zM7 8.5c-.82 0-1.5-.67-1.5-1.5S6.18 5.5 7 5.5s1.5.68 1.5 1.5S7.83 8.5 7 8.5z" />
                    </svg>
                    <span class="d-none d-lg-inline ">מסך ראשי</span>
                    <span class="tooltiptext tooltip-bottom">עבור למסך הראשי</span> </span>
            </li>
           <!-- <li class="nav-item" href=# onclick='pycmd("add_deck")'>
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20px" height="20px" viewBox="-3 -4 26 26"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path
                            d="M3 5H1v16c0 1.1.9 2 2 2h16v-2H3V5zm18-4H7c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V3c0-1.1-.9-2-2-2zm0 16H7V3h14v14z" />
                    </svg>
                    <span class="d-none d-lg-inline">צור חפיסה</span>
                    <span class="tooltiptext tooltip-bottom">צור נושא חדש.<br>יש ליצור נושא כדי לשמור על סדר בין השאלות שבמאגר כגון שס,הלכה.</span> </span>
            </li>--->
            {write}
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("onBrowse")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="24px" height="24px" viewBox="-3 0 24 24"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path
                            d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z" />
                    </svg>
                    <span class="d-none d-lg-inline">דפדף בכרטיסים</span>
                    <span class="tooltiptext tooltip-bottom">פתח את חלון דפדוף בכרטיסים</span> </span>
            </li>
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("FilteredDialog")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" enable-background="new 0 0 24 24" width="24px" height="24px"
                        viewBox="0 0 24 24" fill="var(--bs-body-color)">
                        <g>
                            <path d="M0,0h24 M24,24H0" fill="none" />
                            <path
                                d="M7,6h10l-5.01,6.3L7,6z M4.25,5.61C6.27,8.2,10,13,10,13v6c0,0.55,0.45,1,1,1h2c0.55,0,1-0.45,1-1v-6 c0,0,3.72-4.8,5.74-7.39C20.25,4.95,19.78,4,18.95,4H5.04C4.21,4,3.74,4.95,4.25,5.61z" />
                            <path d="M0,0h24v24H0V0z" fill="none" />
                        </g>
                    </svg>
                    <span class="d-none d-lg-inline">סנן שאלות</span>
                    <span class="tooltiptext tooltip-bottom">צור חפיסה עם שאלות מסוננות לפי הגדרה מסוימת</span> </span>
            </li>
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("Stats")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="24px" height="24px" viewBox="0 -2 24 24"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path d="M5 9.2h3V19H5V9.2zM10.6 5h2.8v14h-2.8V5zm5.6 8H19v6h-2.8v-6z" />
                    </svg>
                    <span class="d-none d-lg-inline">הצג סטטיסטיקות</span>
                    <span class="tooltiptext tooltip-bottom">פתח את חלון הסטטיסטיקות</span>
                </span>
            </li>
            <li class="d-none d-lg-block" style="padding-top: 10px;">|</li>
            <li class="nav-item" href=# onclick='pycmd("menu_Help")'>
                <span class="nav-link statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" height="22px" viewBox="-3 -2 26 26" width="22px"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path
                            d="M11 18h2v-2h-2v2zm1-16C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm0-14c-2.21 0-4 1.79-4 4h2c0-1.1.9-2 2-2s2 .9 2 2c0 2-3 1.75-3 5h2c0-2.25 3-2.5 3-5 0-2.21-1.79-4-4-4z" />
                    </svg>
                    <span class="d-none d-lg-inline">עזרה</span>
                    <span class="tooltiptext tooltip-bottom">תפריט "עזרה"</span>
                </span>
            </li>
        </ul>
        """ + """
        <form class="d-flex me-auto" role="search">
            <input id="searchcards" type="text"
                style="background:transparent; border-radius: 20px; color: var(--bs-body-color); direction: rtl; text-align: right;"
                placeholder="חיפוש כרטיסים..." value="" class="form-control me-2" size="20">
        </form>
        <script>
            var input = document.getElementById("searchcards");
            input.addEventListener("keypress", function (event) {
                if (event.key === "Enter") {
                    event.preventDefault();
                    pycmd("browser_search:" + this.value)
                    this.value = ""
                }
            });

        </script>
    </div>
</nav>
"""

# **-deck_table-**
deck_tree_top = """
        <div class="col-sm-6 col-12 my-4 ms-3">
            <div class="stats_row">
            <div class="top-level-drag-row">
                <div class="accordion-item" style="border-radius: 20px 20px 0px 0px; padding: 0.2rem!important;">
                    <div class="d-flex justify-content-between">
                         <button href=# onclick='pycmd("add_deck")' style="padding: 0px 8px;">
                            <span class="statscursor tooltip_bar">
                                <svg xmlns="http://www.w3.org/2000/svg" width="20px" height="20px" viewBox="-3 -4 26 26"
                                    fill="var(--bs-body-color)">
                                    <path d="M0 0h24v24H0V0z" fill="none" />
                                    <path
                                        d="M3 5H1v16c0 1.1.9 2 2 2h16v-2H3V5zm18-4H7c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V3c0-1.1-.9-2-2-2zm0 16H7V3h14v14z" />
                                </svg>
                                <span>צור חפיסה</span>
                                <span class="tooltiptext tooltip-bottom">צור נושא חדש כגון שס,הלכה.</span>
                            </span>
                         </button>
                """
reset_search_button = """ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
            <a class="decktd filtered"
            href=# onclick="return pycmd('deckBrowser')">איפוס חיפוש</a>
         """
search_row = """
                        <input id="searchdecks"
                        type="text" 
                        size="10" 
                        style="background:transparent; border-radius: 20px; color: var(--bs-body-color); direction: rtl; display: inline-block;
                            text-align: right; font-size: 12px; width: 30%" 
                        placeholder="חיפוש חפיסות..."  
                        value="" 
                        class="form-control" 
                        >

                         <script>
                            var input = document.getElementById("searchdecks");
                            input.addEventListener("keypress", function(event) {
                                if (event.key === "Enter") {
                                    event.preventDefault();
                                    pycmd("search_decks:" + this.value)
                                    this.value = ""
                              }
                            });
                         </script>  
                    </div>
                    </div>
                </div>"""
deck_tree_buttom = """
                <div class="accordion-item" style="border-radius: 0px 0px 20px 20px;">
                    <div class="ms-3" style="text-align: end;">
                        &nbsp;&nbsp;
                        <span><span class="rounded-circle dots bg-secondary"></span> חזרות שנעשו היום </span>
                        <span><span class="rounded-circle dots bg-new"></span> חדשים </span>
                        <span><span class="rounded-circle dots bg-learn"></span> בלימוד </span>
                        <span><span class="rounded-circle dots bg-review"></span> חזרה </span>
                     </div>                     
                 </div>      
        </div>
        </div>
        """
deck_browser_new_user = f"""
              <tr style="text-align: center !important;">
        <td>
          <a style="text-align: center !important;">

            <div class="Firstrunlabel" > ברוכים הבאים לתוכנת אנקי לזכירת התורה! </div>
            <br>
            <div style="font-size: 18px !important; font-weight: 500; font-family: SecularOne-Regular; color:var(--fg);">
              על מנת להשתמש בתוכנה, צור חפיסה(נושא) שעליו תרצה לכתוב שאלות ותשובות באמצעות הכפתור שלמעלה.<br>
              אחרי כן, כתוב שאלות ותשובות ומקם אותן בנושא המתאים.<br>
              לאחר מכן, לחץ על החפיסה שיצרת והתחל לחזור על השאלות שכתבת לפי שיטת החזרות של אנקי,<br>
                 וכך תזכה לזכור את למודך!
            </div>
            <br>
            <div class='Firstrun' href=# onclick="return pycmd('manual:explanation')">
              לחץ כאן לפתיחת הסבר על שיטת החזרות של התוכנה
            </div>
            <div class='Firstrun' href=# onclick="return pycmd('manual:write')">
              לחץ כאן לפתיחת המדריך המקוצר לכתיבת שאלות
            </div>
            <!-- div class='Firstrun' href=# onclick="return pycmd('manual:maagar')">
              לחץ כאן לפתיחת המדריך המקוצר לשימוש במאגר השאלות
            </div --->
            <div class='Firstrun' href=# onclick="return pycmd('manual:full')">
              לחץ כאן לפתיחת המדריך המלא
            </div>
            <br>
            <b>
            <div style=" color:var(--fg);">
            ניתן להגיע לכל המדריכים דרך תפריט "עזרה"
            <br>
            <div style="font-size: 12px !important; text-align: right">
ניתן לגשת למאגר השאלות המוכנות דרך התפריט.
              </b>
              </div>
          </a>
        </td>
              </div>
"""

# icons
empty_icon = """<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-slash-circle" viewBox="0 0 16 16">
                    <path d="M8 15A7 7 0 1 1 8 1a7 7 0 0 1 0 14zm0 1A8 8 0 1 0 8 0a8 8 0 0 0 0 16z"/>
                    <path d="M11.354 4.646a.5.5 0 0 0-.708 0l-6 6a.5.5 0 0 0 .708.708l6-6a.5.5 0 0 0 0-.708z"/>
                </svg>
             ריק        
                    <span class="tooltiptext tooltip-top tooltip-right">עדיין אין שאלות המשויכות לחפיסה זו</span>
                """
finished_icon = """        
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor"
                            class="bi bi-check-circle-fill text-success" viewBox="0 0 16 16">
                            <path
                            d="M16 8A8 8 0 1 1 0 8a8 8 0 0 1 16 0zm-3.97-3.03a.75.75 0 0 0-1.08.022L7.477 9.417 5.384 7.323a.75.75 0 0 0-1.06 1.06L6.97 11.03a.75.75 0 0 0 1.079-.02l3.992-4.99a.75.75 0 0 0-.01-1.05z" />
                        </svg>
                        הושלם!
                                <span class="tooltiptext tooltip-top tooltip-right">אין בחפיסה זו שאלות הממתינות לחזרה היום</span>
                        """
filtered_icon = """
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor"
                        class="bi bi-filter-circle-fill  text-primary" viewBox="0 0 16 16">
                        <path
                        d="M8 16A8 8 0 1 0 8 0a8 8 0 0 0 0 16zM3.5 5h9a.5.5 0 0 1 0 1h-9a.5.5 0 0 1 0-1zM5 8.5a.5.5 0 0 1 .5-.5h5a.5.5 0 0 1 0 1h-5a.5.5 0 0 1-.5-.5zm2 3a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 0 1h-1a.5.5 0 0 1-.5-.5z" />
                    </svg>
                    מסונן
                            <span class="tooltiptext tooltip-top tooltip-right">זוהי חפיסה מסוננת</span>

        """
def overdue_icon(num):
    return f"""
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor"
                            class="bi bi-exclamation-circle-fill text-danger" viewBox="0 0 16 16">
                            <path
                            d="M16 8A8 8 0 1 1 0 8a8 8 0 0 1 16 0zM8 4a.905.905 0 0 0-.9.995l.35 3.507a.552.552 0 0 0 1.1 0l.35-3.507A.905.905 0 0 0 8 4zm.002 6a1 1 0 1 0 0 2 1 1 0 0 0 0-2z" />
                        </svg>
                        באיחור
                                <span class="tooltiptext tooltip-top tooltip-right">נותרו עוד {num} שאלות המתוזמנות לימים קודמים שעדיין לא נענו</span>
            """
due_icon = """
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor"
                        class="bi bi-record-circle-fill text-warning" viewBox="0 0 16 16">
                        <path d="M16 8A8 8 0 1 1 0 8a8 8 0 0 1 16 0zm-8 3a3 3 0 1 0 0-6 3 3 0 0 0 0 6z" />
                    </svg>
                    מהיום
                            <span class="tooltiptext tooltip-top tooltip-right">נותרו עוד שאלות המתוזמנות להיום שעדיין לא נענו</span>

                """

# buttons_for_deck
deck_row_buttons ='''  </div>
                </div>
               <div class="col-2" style="padding: 0; text-align: -webkit-center; width: 19%;">
                    <span style="white-space: nowrap;">
                    <span href=# onclick='event.stopPropagation(); return pycmd("Add_deck_Card:{deck_id}")'>
                        <span class="statscursor tooltip_bar">
                            <svg xmlns="http://www.w3.org/2000/svg" enable-background="new 0 0 24 24" height="24px"
                                viewBox="-3 0 24 24" width="24px" fill="var(--bs-body-color)">
                                <rect fill="none" height="24" width="24" />
                                <path
                                    d="M3,10h11v2H3V10z M3,8h11V6H3V8z M3,16h7v-2H3V16z M18.01,12.87l0.71-0.71c0.39-0.39,1.02-0.39,1.41,0l0.71,0.71 c0.39,0.39,0.39,1.02,0,1.41l-0.71,0.71L18.01,12.87z M17.3,13.58l-5.3,5.3V21h2.12l5.3-5.3L17.3,13.58z" />
                            </svg> 
                            <span class="tooltiptext tooltip-bottom">כתוב שאלה</span> </span>
                    </span>
                <span href=# onclick='event.stopPropagation(); return pycmd("browser_deck:{deck_id}")'>
                        <span class="statscursor tooltip_bar">
                            <svg xmlns="http://www.w3.org/2000/svg" width="24px" height="24px" viewBox="-3 0 24 24"
                                fill="var(--bs-body-color)">
                                <path d="M0 0h24v24H0V0z" fill="none" />
                                <path
                                    d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z" />
                            </svg>
                            <span class="tooltiptext tooltip-bottom">דפדף בחפיסה</span> </span>
                    </span>
                    </span>
                    <span style="white-space: nowrap;">
                <span href=# onclick='event.stopPropagation(); return pycmd("add_sub_deck:{deck_id}")'>
                        <span class="statscursor tooltip_bar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20px" height="20px" viewBox="-3 -4 26 26"
                        fill="var(--bs-body-color)">
                        <path d="M0 0h24v24H0V0z" fill="none" />
                        <path
                            d="M3 5H1v16c0 1.1.9 2 2 2h16v-2H3V5zm18-4H7c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V3c0-1.1-.9-2-2-2zm0 16H7V3h14v14z" />
                    </svg>
                            <span class="tooltiptext tooltip-bottom">הוסף תת חפיסה</span> </span>
                    </span>
                <span href=# onclick='event.stopPropagation(); return pycmd("open:{deck_id}")'>
                        <span class="statscursor tooltip_bar">
                            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-play" viewBox="0 0 16 16">
                              <path d="M10.804 8 5 4.633v6.734L10.804 8zm.792-.696a.802.802 0 0 1 0 1.392l-6.363 3.692C4.713 12.69 4 12.345 4 11.692V4.308c0-.653.713-.998 1.233-.696l6.363 3.692z"/>
                            </svg>
                            <span class="tooltiptext tooltip-bottom">התחל מבחן</span> </span>
                    </span>
                    </span>
                    </div>
                '''

# stats_column
stats_conatiner_first_row = """<div class="col-sm-6 col-12 my-4 sticky-top" style="  max-height:600px; top: 77px;">
        <!-- שורה ראשונה -->
        <div
            class="col px-4 pb-3 mb-1  stats_row d-flex flex-column justify-content-between">
            <!-- <span class="display-6 text-start" style="margin-right: auto!important; cursor:pointer">dashboard...</span> -->
            <span class="display-6 ms-0 tooltip_bar" style="cursor:pointer;" onclick='on_day_review(event, this)'> סך הכל כרטיסים לחזרה:{total}
                                    <span class="tooltiptext tooltip-bottom" style="right: 14vw;">לחץ כאן להתחלת מבחן על<br>כל השאלות שממתינות לחזרה.</span>
            </span>
            <span class="display-1 mb-2 ms-0 tooltip_bar" style="cursor:pointer; font-size: 1.5rem;" onclick='pycmd("browser_search: added:1")'> נוספו היום:{added}
                                    <span class="tooltiptext tooltip-bottom tooltip-right">שאלות חדשות<br>שנכתבו או נוספו היום</span>
            </span> 
            <!-- <p>progress...</p> -->
            <div class="progress" style="height: 1.5rem;">
                <div class="progress-bar bg-secondary " style="{studied_rescheduled_p}">
                    <span class="inner inner-right tooltip_bar" onclick='pycmd("revhm_browse:rated:1");'>
                        {studied_rescheduled}
                        <span class="tooltiptext tooltip-bottom">לחץ כאן להצגת<br>כל השאלות שנלמדו היום.</span>
                    </span>
                </div>
                <div class="progress-bar bg-today" style="{due_p}">
                    <span class="inner inner-left tooltip_bar" onclick='pycmd("filtoday")'>
                        {due}
                        <span class="tooltiptext tooltip-bottom">לחץ כאן להתחלת מבחן על<br>כל השאלות שמתוזמנות להיום.</span>
                    </span>
                </div>
                <div class="progress-bar bg-warning overflow-visible" style="{overdue_p}">
                    <span class="inner inner-center tooltip_bar" onclick='pycmd("filoverdue")'>
                        {overdue}
                        <span class="tooltiptext tooltip-bottom">לחץ כאן להתחלת מבחן על<br>כל השאלות שבאיחור.</span>
                    </span>
                </div>
                <div class="progress-bar bg-primary" style="{new_p}">
                    <span class="inner inner-center tooltip_bar"   onclick=pycmd("rev_new");>
                        {new}
                        <span class="tooltiptext tooltip-bottom">לחץ כאן להתחלת מבחן על<br>כל השאלות החדשות.</span>
                    </span>
                </div>
            </div>
            <div>
                <!-- span><span class="rounded-circle dots bg-secondary"></span> בSecondary</span --->
                <span><span class="rounded-circle dots bg-secondary"></span> חזרות שנעשו היום </span>
                <span><span class="rounded-circle dots bg-today"></span>  להיום</span>
                <span><span class="rounded-circle dots bg-warning"></span> באיחור </span>
                <span><span class="rounded-circle dots bg-primary"></span> חדשים </span>
                <!-- span><span class="rounded-circle dots bg-info"></span> וInfo</span>
                <span><span class="rounded-circle dots bg-light"></span> זLight</span>
                <span><span class="rounded-circle dots bg-dark"></span> חDark</span --->
            </div> 
        </div>
        <script>
            function on_day_review(event, button) {{
              if (event.shiftKey) {{
                  pycmd("filall_with_new");
               }} else {{
                pycmd("filall");
               }}
            }}
        </script>"""

stats_conatiner_second_row = """
        <!-- שורה שניה -->
        <div class="col p-1 mb-1  align-hetmap-center stats_row">
            <div class="responsive-heatmap">
                <div id="hmper">
                </div>
                <div id="hm">
                </div>
            </div>
        </div>"""
stats_conatiner_third_row = """
        <!-- שורה שלישית -->
        <div class="col gap-3  stats_row">
            <div class="row flex-nowrap">
            <div class='col'> 
            <span class="display-6">סטטיסטיקה</span>
                <div id="legend"></div>
            </div>
                <!---------------- the pie chart ------------------------------->
                <div class='col plotlygroup' style="padding:2%">
                    <div id="my_dataviz"></div>
                    <div id="tooltip" class="hidden ch-tooltip">
                        <!-- <p><strong>Important Label Heading</strong></p> -->
                        <p><span id="value"></span></p>
                    </div> 
                </div>
                <!---------------- END pie chart ------------------------------->
            </div>
        </div>
    </div>
</div>
"""

stats_js = """
    <script>
    $('div.deck').on('dragstart', e => e.stopPropagation());
function drag_drop () {{
    $("div.deck").draggable({{
        scroll: false,

        // can't use "helper: 'clone'" because of a bug in jQuery 1.5
        helper: function(_event) {{
            return $(this).clone(false);
        }},
        delay: 200,
        opacity: 0.7,
    }});
    $("div.deck").droppable({{
        drop: newhandleDropEvent,
        hoverClass: "drag-hover",
    }});
    $("div.top-level-drag-row").droppable({{
        drop: newhandleDropEvent,
        hoverClass: "drag-hover",
    }});
}}

function newhandleDropEvent(event, ui) {{
    const draggedDeckId = ui.draggable.attr("did");
    const ontoDeckId = $(this).attr("did") || "";    
    pycmd("drag:" + draggedDeckId + "," + ontoDeckId);
}}





    function round_bars() {{
          // Get all progress bar elements within the "progress" container
          var progressBarElements = document.querySelectorAll(".progress");
          // Loop through each progress element
          progressBarElements.forEach((progressElement) => {{
              // Loop through the children of the progress element
              const children = progressElement.querySelectorAll(".progress-bar");
              // Loop through the progress bar elements
              for (var i = 0; i < children.length; i++) {{
                  var progressBar = children[i];

                  // Get the current width of the progress bar element
                  var width = progressBar.style.minWidth;

                  // Check if the width is not "0.0%"
                  if (width !== "0%") {{
                      // Add "border-radius: 10px" to the element's style
                      progressBar.style.borderTopRightRadius = "var(--bs-progress-border-radius)";
                      progressBar.style.borderBottomRightRadius = "var(--bs-progress-border-radius)";
                      break
                  }}
              }}
              for (var i = children.length-1; i >= 0; i--) {{
                  var progressBar = children[i];
                  // Get the current width of the progress bar element
                  var width = progressBar.style.minWidth;

                  // Check if the width is not "0.0%"
                  if (width !== "0%") {{
                      // Add "border-radius: 10px" to the element's style
                      progressBar.style.borderTopLeftRadius = "var(--bs-progress-border-radius)";
                      progressBar.style.borderBottomLeftRadius = "var(--bs-progress-border-radius)";
                      break;
                  }}
              }}
          }});
}}

    let trycount = 0
    drag_drop ();
      function check3DFunction() {{
      try {{
      const element = document.querySelector('#studiedToday');
        if (element) {{
        element.remove();
        }} 
        child = document.querySelector(".rh-container")
        //.classList.add({{HEATMAP_WIDTH}});
        parent = document.querySelector("#hm")
        parent.appendChild(child);

    // set the dimensions and margins of the graph
        var w = 100;
        var h = 100;

    //   var aColor = [
    //       "#2e7d32",
    //       "#85dd95",
    //       "#00838fcc",
    //       "#b02323",
    //       "#ffdc41",
    //       "#808080"
    //   ] 
        var aColor = [
            "rgb(49, 163, 84)",
            "rgb(116, 196, 118)",
            "var(--state-new)",
            "var(--state-learn)",
            "rgb(255, 220, 65)",
            "grey"
        ]
        var dataset = [
            {{ "label": "בוגר", "legend_tooltip": "בוגר: כרטיס שמרווחי התזמון שלו גדולים משלושה שבועות", "value": "{mature}", "percent": "{mature_percent}", "pycmd":'("is:review" -"is:learn") AND "prop:ivl>=21"AND -("is:buried" OR "is:suspended")' }},
            {{ "label": "צעיר", "legend_tooltip": "צעיר: כרטיס שמרווחי החזרות שלו קטנים משלושה שבועות. חשוב במיוחד לחזור על כרטיס כזה בזמנים שנקבעו כדי לא לשכוח", "value": "{young}", "percent": "{young_percent}", "pycmd":'  ("is:review" AND -"is:learn") AND "prop:ivl<21"AND -("is:buried" OR "is:suspended")' }},
            {{ "label": "חדשים", "legend_tooltip": "חדשים: כרטיסים שעדיין לא חזרת עליהם", "value": "{new}", "percent": "{new_percent}", "pycmd": '"is:new"AND -("is:buried" OR "is:suspended")' }},
            {{ "label": "בלימוד", "legend_tooltip": "בלימוד: כרטיסים שנלמדים בפעם השניה או כאלה שלחצת על 'שוב' במבחן", "value": "{learn}", "percent": "{learn_percent}", "pycmd": 'is:learn' }},
            {{ "label": "מושהים", "legend_tooltip": "מושהים: כרטיסים שמושהים באופן ידני עד לביטול ההשהיה", "value": "{suspended}", "percent": "{suspended_percent}", "pycmd": '  "is:suspended"' }},
            {{ "label": "טמונים", "legend_tooltip": "טמונים: כרטיסים שמושהים עד למחר", "value": "{buried}", "percent": "{buried_percent}", "pycmd": '  "is:buried"' }},
        ];
        var outerRadius = w / 2;
        var innerRadius = h / 3.5;
        var arc = d3.svg.arc()
            .innerRadius(innerRadius)
            .outerRadius(outerRadius);

        var pie = d3.layout.pie()
            .value(function (d) {{
                return d.value;
            }});

        var color = d3.scale.category20();

        var svg = d3.select("#my_dataviz")
            .append("svg")
            .attr("width", w)
            .attr("height", h);

        var arcs = svg.selectAll("g.arc")
            .data(pie(dataset))
            .enter()
            .append("g")
            .attr("class", "arc")
            .attr("transform", "translate(" + outerRadius + "," + outerRadius + ")");

        arcs.append("path")
            .attr("fill", function (d, i) {{
                return aColor[i];
            }})
            // .attr("id", function (d, i) {{
            //     return "arc" + i;
            // }})
            .attr("d", arc);

        arcs.append("text")
            .attr("transform", function (d) {{
                return "translate(" + arc.centroid(d) + ")";
            }})
            .attr("text-anchor", "middle")

            // .text(function (d) {{
            //     if (d.value == "0") {{
            //         return ""
            //     }} else {{
            //         return d.value;
            //     }}
            // }})
            ;
            // טולטיפ
        arcs.style("cursor", "pointer")
            .on("mouseover", function (d) {{
                    d3.select("#tooltip")
                        .style("left", d3.event.pageX + "px")
                        .style("top", d3.event.pageY + "px")
                        .style("opacity", 1)
                        .style("display", "block")
                        .select("#value")
                        .html(`${{d.data.label}}:<br>
                        <b>${{d.value}}</b> כרטיסים<br>
                        אחוז מכלל הכרטיסים: <b>${{d.data.percent}}</b>
                        `);
                var selectthegraphs = $('.arc').not(this);
                d3.selectAll(selectthegraphs)
                    .style("opacity", .5);

                d3.select(this).style("stroke", "black");
            }})
            .on("mouseout", function () {{
                // Hide the tooltip
                d3.select("#tooltip")
                    .style("opacity", 0)
                    .style("display", "none");

                var selectthegraphs = $('.arc').not(this);
                d3.selectAll(selectthegraphs)
                    .style("opacity", 1);
                d3.select(this).style("stroke", "none");          
            }})
            .on("click", function (d, i) {{
                pycmd(`revhm_browse:${{d.data.pycmd}}`)
            }});

            // var thing = svg.append("g")
            //   .attr("id", "thing")
            //   .style("fill", "navy")
            //   .attr("class", "label")
            //   .selectAll('text')
            //   .data(dataset)
            //   .enter()
            //   .append("text")
            //   .style("font-size", "6px")
            //   .append("textPath")
            //   .attr("xlink:href", function (d, i) {{ return "#arc" + i; }})
            //   .style("text-anchor", "middle")
            //   .attr("startOffset", "50%")
            //   .text(function (d) {{ return "d.label"; }});

    // הסבר
            var legend = d3.select("#legend").append("svg")
                .attr("class", "legend")
                .attr("width", "200px")
                .attr("height", "80px")

                .selectAll("g")
                .data(dataset)
                .enter().append("g")
                // .attr("transform", function (d, i) {{ return "translate(95," + i * 20 + ")"; }});
                .attr("transform", function position(d,i) {{
                var c = 2;   // number of columns
                var h = 20;  // legend entry height
                var w = 100; // legend entry width (so we can position the next column) 
                var tx = 10; // tx/ty are essentially margin values
                var ty = 10;
                var x = (i % c * w + tx)+70;
                var y = Math.floor(i / c) * h + ty;
                return "translate(" + x + "," + y + ")";
    }});

            legend.append("rect")
                .attr("width", 10)
                .attr("height", 10)
                .style("fill", function (d, i) {{
                    return aColor[i];
                }});

            legend.append("text")
                .attr("x", -24)
                .attr("y", 8)
                .attr("dy", ".35em")
                .text(function (d, i) {{return d["label"]; }})
                .style("cursor", "pointer")
                .style("fill", "var(--bs-body-color)");


            legend.on("click", function (d, i) {{
                   pycmd(`revhm_browse:${{d.pycmd}}`)
                        }})
                    .on("mouseover", function (d) {{
                        d3.select(this).style("text-decoration", "underline");
                        d3.select("#tooltip")
                        .style("left", d3.event.pageX + "px")
                        .style("top", d3.event.pageY + "px")
                        .style("opacity", 1)
                        .style("display", "block")
                        .select("#value")
                        .html(`${{d.legend_tooltip}}
                        `);
                    }}
                )
                .on("mouseout", function (d) {{
                    d3.select(this).style("text-decoration", "none");
                    d3.select("#tooltip")
                    .style("opacity", 0)
                    .style("display", "none");
                }})

        // עיגול פינות לסרגלי התקדמות
round_bars()
   }} catch (error) {{
    // The function '3d' does not exist yet, wait for 1 second and check again
	if (!trycount == 0){{
      console.log(error);
   }}
      trycount +=1;
      if (trycount < 5) {{
        setTimeout(check3DFunction, 100);
      }}
  }}
}}
check3DFunction();
        </script> """
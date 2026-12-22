# lims = []
# if start is not None:
#     lims.append("day >= {}".format(start))
#
# if self._ignore_rescheduled_entries:
#     lims.append("ease != 1")
# # lims.append("type != 0")
#
# lims.append("cid in (select id from cards WHERE queue IN (2,3) ) ")
# deck_limit = self._revlog_limit(current_deck_only)
# if deck_limit:
#     lims.append(deck_limit)
#
# lim = "WHERE " + " AND ".join(lims) if lims else ""


    #
    # def check_calendar(self):
    #
    #     def showText(
    #             txt: str,
    #             parent=None,
    #             type: str = "text",
    #             run: bool = True,
    #             geomKey=None,
    #             minWidth: int = 500,
    #             minHeight: int = 400,
    #             title: str = "Anki",
    #             copyBtn: bool = False,
    #             searchstr="",
    #             searchstr2="",
    #             plain_text_edit: bool = False):
    #
    #         if not parent:
    #             parent = aqt.mw.app.activeWindow() or aqt.mw
    #         diag = QDialog(parent)
    #         diag.setWindowTitle(title)
    #         disable_help_button(diag)
    #         layout = QVBoxLayout(diag)
    #         diag.setLayout(layout)
    #         if plain_text_edit:
    #             # used by the importer
    #             text = QPlainTextEdit()
    #             text.setReadOnly(True)
    #             text.setWordWrapMode(QTextOption.WrapMode.NoWrap)
    #             text.setPlainText(txt)
    #         else:
    #             text = QTextBrowser()
    #             text.setOpenExternalLinks(True)
    #             if type == "text":
    #                 text.setPlainText(txt)
    #             else:
    #                 text.setHtml(txt)
    #         layout.addWidget(text)
    #         box = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
    #         layout.addWidget(box)
    #         if copyBtn:
    #             def onCopy() -> None:
    #                 QApplication.clipboard().setText(text.toPlainText())
    #
    #             btn = QPushButton(tr.qt_misc_copy_to_clipboard())
    #             qconnect(btn.clicked, onCopy)
    #             box.addButton(btn, QDialogButtonBox.ButtonRole.ActionRole)
    #
    #         def inBrowser(find):
    #             browser = aqt.dialogs.open("Browser", aqt.mw)
    #             browser.search_for(f"{find}")
    #             browser.update_history()
    #             # onReject()
    #
    #         def onReject() -> None:
    #             if geomKey:
    #                 saveGeom(diag, geomKey)
    #             QDialog.reject(diag)
    #
    #         qconnect(box.rejected, onReject)
    #
    #         btn = QPushButton("חפש חסרים")
    #         qconnect(btn.clicked, lambda: inBrowser(searchstr))
    #         box.addButton(btn, QDialogButtonBox.ButtonRole.ActionRole)
    #         btn = QPushButton("חפש עודפים")
    #         qconnect(btn.clicked, lambda: inBrowser(searchstr2))
    #         box.addButton(btn, QDialogButtonBox.ButtonRole.ActionRole)
    #
    #         # box.addButton(btn, QDialogButtonBox.ButtonRole.ActionRole)
    #
    #         def onFinish() -> None:
    #             if geomKey:
    #                 saveGeom(diag, geomKey)
    #
    #         qconnect(box.accepted, onFinish)
    #         diag.setMinimumHeight(minHeight)
    #         diag.setMinimumWidth(minWidth)
    #         if geomKey:
    #             restoreGeom(diag, geomKey)
    #         if run:
    #             diag.exec()
    #             return None
    #         else:
    #             return diag, box
    #
    #     ###############################################################
    #     tz = time.timezone / 3600
    #     offset = int((self._offset + tz) * 3600)
    #     # showText(str(offset))
    #     # offset = offset + time.timezone
    #     # showText(str(time.timezone))
    #     if offset > 0:
    #         offset = f" + {offset}"
    #     elif offset == 0:
    #         offset = ""
    #     elif offset < 0:
    #         offset = f" - {offset}"
    #     #############################################################
    #
    #     day_for_check = getText("הכנס תאריך בסדר שנה חודש יום מופרד במקף ככה : 2023-03-25")
    #     if not day_for_check[1]:
    #         return
    #     day_for_check = day_for_check[0]
    #     try:
    #         day_for_check_ts = int(time.mktime((int(day_for_check.split("-")[0]), int(day_for_check.split("-")[1]),
    #                                             int(day_for_check.split("-")[2]), 4, 0, 0, 0, 0, 0)))
    #         # ans = False
    #         ans = True
    #         d1 = datetime.date.today()
    #         d2 = datetime.date(int(day_for_check.split("-")[0]), int(day_for_check.split("-")[1]),
    #                            int(day_for_check.split("-")[2]), )
    #     except Exception as e:
    #         showWarning("יש להכניס את התאריך לפי ההוראות.\nהשגיאה היא: \n" + str(e))
    #         self.check_calendar()
    #         return
    #
    #     # if d1 > d2: ans = True
    #     delta = d1 - d2
    #     delta = delta.days + 1
    #     if ans:
    #         sql_append = f"""
    #     select cid, case when next_ans =  date_log then 1 else 0 end ans
    #     from log WHERE date_log = '{day_for_check}' and ans = 1
    #                 """
    #         # query =f"rid:{day_for_check_ts}000:{day_for_check_ts + 86400}000"
    #         query = f"""
    #         select * from revlog where id > {day_for_check_ts}000 and id < {day_for_check_ts + 86400}000"""
    #         search_res = mw.col.db.all(
    #             f"""select * from revlog where id > {day_for_check_ts}000 and id < {day_for_check_ts + 86400}000""")
    #         search_res = [x[1] for x in search_res]
    #     else:
    #         query = f"is:due -is:suspended -is:buried -rated:{str(delta)}"
    #         sql_append = f"""
    #             select cid
    #             from log WHERE date_log = '{day_for_check}'
    #                             """
    #         search_res = mw.col.find_cards(query)
    #     #############################################################################3
    #
    #     lims = []
    #     if self._ignore_rescheduled_entries:
    #         lims.append("ease != 1")
    #     # lims.append("type != 0")
    #
    #     lims.append("cid in (select id from cards WHERE queue IN (2,3) ) ")
    #
    #     lim = "WHERE " + " AND ".join(lims) if lims else ""
    #
    #     #         cmd = """\
    #     # SELECT CAST(STRFTIME('%s', id / 1000 - {}, 'unixepoch',
    #     #                      'localtime', 'start of day') AS int)
    #     # AS day, COUNT()                              , usn, usn
    #     # FROM revlog {}
    #     # GROUP BY day ORDER BY day""".format(
    #     #             offset, lim
    #     #         )
    #     #         showText(lim, copyBtn=True)
    #
    #     sql = f"""select min(date(substr(id,1,10) ,'unixepoch')) from revlog"""
    #     start = self._db.all(sql)[0][0]
    #
    #     sql = f"""select  date(substr( max(substr(id,1,10) +  (case when ivl < 0 then 0 else ivl * 86400 end)),1,10),'unixepoch') from revlog;"""
    #     end = self._db.all(sql)[0][0]
    #
    #     today = datetime.date.fromtimestamp(self._today)
    #     # showText(str(datetime.date.fromtimestamp(1677024000)))
    #     # showText(str(datetime.date.fromtimestamp(int(end))))
    #     sql = f"""with RECURSIVE
    #    -- יצירת טווח תאריכים רצוי
    #     dates as (select '{start}' as date union select date(date,'+1 day')
    #     from dates where date < '{end}' ),
    #
    #     -- מעשיר את נתוני הלוג
    #     --dates_sch as (select cid, date_sch,next_date_rep from revlog_data
    #     --union select  cid, date(date_sch, '+1 day'), next_date_rep
    #     --from dates_sch where date(date_sch, '+1 day') <= next_date_rep and date(date_sch) <  date(unixepoch() {offset},'unixepoch') ),
    #
    #     -- מחשב תאריכי תזמון
    #     log as (
    #     select cid, date(substr(id,1,10) {offset},'unixepoch') date_log, date(substr(id,1,10) {offset},'unixepoch')  date_ans,
    #     LEAD(date(substr(id,1,10),'unixepoch')) over (PARTITION by cid order by date(substr(id,1,10) {offset},'unixepoch')) next_ans,
    #     date(substr(id,1,10) {offset} + (case when ivl < 0 then 0 else ivl * 86400 end),'unixepoch','-1 day') sch_from,
    #     case when lastivl = -60 then 1 else 0 end new, case when lastivl <> -60 then 1 else 0 end ans, 0 sch
    #     from revlog {lim}
    #
    #     union select cid, date(sch_from, '+1 day') date_log , date_ans,sch_from, next_ans, 0 new, 0 ans, 1 sch
    #     from log
    #     where  date(sch_from, '+1 day') <=  COALESCE(next_ans,CURRENT_DATE)
    #     )
    #
    #                 -- מציג נתוני לוג ביחס לטווח התאריכים
    #         {sql_append}
    # """
    #
    #     showText(sql, copyBtn=True)
    #     # sql +="""
    #     # -- מציג נתוני לוג של מתוזמנים ביחס לטווח התאריכים
    #     # select cid
    #     # from dates_sch WHERE date_sch = '{day_for_check}'
    #     #         """
    #     #
    #     # מציג נתונים של נענו
    #     # sql +="""
    #     # end ans
    #     #
    #     # """
    #
    #     # showText(str(cmd), copyBtn=True)
    #     sqlres = mw.col.db.all(sql)[0]
    #
    #     # showText(str(sqlres), copyBtn=True)
    #     sql_res_list = [x[0] for x in sqlres]
    #
    #     filtered_res = []
    #     filtered_res2 = []
    #     for a in sql_res_list:
    #         if a not in search_res:
    #             filtered_res2.append(a)
    #     for a in search_res:
    #         if a not in sql_res_list:
    #             filtered_res.append(a)
    #     # showText(str(sql_res_list))
    #     showText(
    #         f"""חיפוש:
    # {query}
    # כמות בחיפוש הרגיל: {len(search_res)}
    # כמות בחיפוש לוח שנה: {len(sql_res_list)}
    # כרטיסים חסרים מהלוח שנה: {len(filtered_res)}
    #  {filtered_res}
    # כרטיסים עודפים מהלוח שנה: {len(filtered_res2)}
    # {filtered_res2}
    #
    # שאילתא לחיפוש הכרטיסים החסרים:
    # {str(["cid:" + str(x) + " or" for x in filtered_res])[1:-4].replace(",", "").replace("'", "")}
    # שאילתא לחיפוש הכרטיסים העודפים:
    #  {str(["cid:" + str(x) + " or" for x in filtered_res2])[1:-4].replace(",", "").replace("'", "")}
    #     """, copyBtn=True,
    #         searchstr=f"""{str(["cid:" + str(x) + " or" for x in filtered_res])[1:-4].replace(",", "").replace("'", "")}""",
    #         searchstr2=f"""{str(["cid:" + str(x) + " or" for x in filtered_res2])[1:-4].replace(",", "").replace("'", "")}""")

#
# def ארכיון():
#     #         cmd = """\
#     # SELECT CAST(STRFTIME('%s', id / 1000 - {}, 'unixepoch',
#     #                      'localtime', 'start of day') AS int)
#     # AS day, COUNT()                              , usn, usn
#     # FROM revlog {}
#     # GROUP BY day ORDER BY day""".format(
#     #             offset, lim
#     #         )
#     #         showText(lim, copyBtn=True)
#     # starti = time.process_time()
#     sql = f"""select min(date(substr(id,1,10) {offset},'unixepoch')) from revlog"""
#     start = self._db.all(sql)[0][0]
#
#     sql = f"""select date(substr( max(substr(id,1,10) {offset}+  (case when ivl < 0 then 0 else ivl * 86400 end)),1,10),'unixepoch') from revlog;"""
#     end = self._db.all(sql)[0][0]
#
#     # today = datetime.date.fromtimestamp(self._today)
#     # showText(str(datetime.date.fromtimestamp(1677024000)))
#     # showText(str(datetime.date.fromtimestamp(int(end))))
#     cmd = f"""with RECURSIVE
#
#             -- יצירת טווח תאריכים רצוי
#             dates as (select '{start}' as _revlog_date_ union select date(_revlog_date_,'+1 day')
#             from dates where _revlog_date_ < '{end}' ),
#
#             -- מעשיר את נתוני הלוג
#             dates_sch as (select cid, date_sch,next_date_rep from revlog_data
#             union select  cid, date(date_sch, '+1 day'), next_date_rep
#             from dates_sch where date(date_sch, '+1 day') <= next_date_rep and date(date_sch) <  date(unixepoch() {offset},'unixepoch') ),
#
#             -- מחשב תאריכי תזמון
#             revlog_data as (
#             select cid, case when next_date_rep < date_sch then next_date_rep else date_sch end date_sch,  next_date_rep
#             from
#             (select  cid,
#             date((substr(id ,1,10) {offset}) + (case when ivl < 0 then 0 else ivl * 86400 end),'unixepoch') date_sch,
#             coalesce(LEAD(date(substr(id,1,10) {offset},'unixepoch')) over (PARTITION by cid order by date(id
#              + (case when ivl < 0 then 0 else ivl * 86400 end),'unixepoch')),'2070-01-01') next_date_rep
#             from revlog {lim} order by id)
#             --from revlog order by id)
#             ),
#             cid_rep_date as (
#             select date(substr(id,1,10) {offset},'unixepoch') cid_date , count(distinct cid) cnt_cid from revlog group by date(substr(id,1,10) {offset},'unixepoch')
#             )
#             -- מציג נתוני לוג ביחס לטווח התאריכים
#             select unixepoch(_revlog_date_)  ,
#             (case when _revlog_date_ > date() then - cnt else cnt end)  sch,
#             (case when _revlog_date_ > date() then - cnt else ans end) ans,
#             (case when _revlog_date_ > date() then - cnt else ans * 100.0 / cnt end) p,
#             --unixepoch(_revlog_date_) d
#             coalesce(cnt_cid,0) cnt_cid
#             from dates left join (select date_sch , sum(case when date_sch = next_date_rep then 1 else 0 end) ans,
#             count(*)  cnt
#             --from dates_sch GROUP by date_sch) log on dates._revlog_date_ = log.date_sch
#             from dates_sch GROUP by date_sch) log on dates._revlog_date_ = log.date_sch left join cid_rep_date on dates._revlog_date_ = cid_rep_date.cid_date;
#     """
#
#     cmd = f"""
#
#             with RECURSIVE
#             -- שליפה זמנית: רשימת תאריכים
#             dates as (select '{start}' as _revlog_date_ union select date(_revlog_date_,'+1 day')
#             from dates where _revlog_date_ < '{end}' ),
#
#             -- שליפה זמנית: נתוני לוג
#             log as (
#             select
#             -- מזהה כרטיס
#             cid,
#             -- תאריך לוג
#             date(substr(id,1,10) {offset},'unixepoch') date_log,
#             -- תאריך חזרה
#             date(substr(id,1,10) {offset},'unixepoch')  date_ans,
#             -- מחזיר את הפעם הבאה שהכרטיס הזה נענה
#             LEAD(date(substr(id,1,10),'unixepoch')) over (PARTITION by cid order by date(substr(id,1,10) {offset},'unixepoch')) next_ans,
#             -- לאיזה תאריך זה תוזמן פחות יום
#             date(substr(id,1,10) {offset} + (case when ivl < 0 then 0 else ivl * 86400 end),'unixepoch','-1 day') sch_from,
#             -- האם חדש
#             case when lastivl = -60 then 1 else 0 end new,
#             -- האם חזרה
#             case when lastivl <> -60 then 1 else 0 end ans,
#             -- האם מתוזמן
#             0 sch
#             from revlog {lim}
#
#             -- עבור כל שורה מהשליפה לעיל מוסיף עוד שורת תזמון החל sch_from עד next_ans
#             union
#             select cid,
#             date(sch_from, '+1 day') date_log ,
#             date_ans,
#             sch_from,
#             next_ans,
#             0 new,
#             0 ans,
#             1 sch
#             from log
#             where date(sch_from, '+1 day') <=  COALESCE(next_ans,CURRENT_DATE)
#             ),
#
#             -- שליפה זמנית: כמות כרטיסים ביום
#             cid_rep_date as (
#                     select date(substr(id,1,10)+ 0,'unixepoch') cid_date , count(distinct cid) cnt_cid from revlog group by date(substr(id,1,10)+ 0,'unixepoch')
#             )
#
#             -- עד כאן שלב ההצהרות
#
#             select unixepoch(_revlog_date_),
#             a ans,
#             n new,
#             s sch,
#             (a * 100 / s) p,
#             cnt_cid from
#             dates left join
#             (
#             (select date_log,sum(ans) a, sum(sch) s, sum(new) n from log group by date_log) ans_sch
#             join cid_rep_date on ans_sch.date_log = cid_rep_date.cid_date) log_data
#             on dates._revlog_date_ = log_data.date_log
#
#             """

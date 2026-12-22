from __future__ import annotations

import json
# def hdate(self, tm: float, _old) -> str:
# 	return dates.HebrewDate.today().hebrew_date_string()
# from typing import NewType
from typing import Optional, Sequence

# from .lib.pyluach import dates
# from anki.stats import CardStats
# import anki.stats
# from anki.hooks import wrap
import aqt.reviewer
from anki.cards import CardId
from anki.hooks import wrap
from anki.lang import FormatTimeSpan
from aqt.browser.card_info import CardInfoDialog
from aqt.browser.table import Cell
from aqt.qt import *

from .lib.convertdate import convert_table_to_heb, is_date
from .lib.pyluach.dates import GregorianDate


# print(dates.HebrewDate.today().hebrew_date_string())
# anki.stats.CardStats.date = wrap(anki.stats.CardStats.date, hdate, "around")


def convert_to_heb(a):
    for a in a:
        a = (a.split("-"))
        return GregorianDate(int(a[0]), int(a[1]), int(a[2])).to_heb().hebrew_date_string()


#תאריך עברי במידע כרטיס
# a = """
# """
# CardId = NewType("CardId", int)

# def card_stats1(self, card_id: CardId, include_revlog: bool, _old) -> str:
#         import anki.stats as st
#
#         if include_revlog:
#             revlog_style = "margin-top: 2em;"
#         else:
#             revlog_style = "display: none;"
#
#         style = f"""<style>
# .revlog-learn {{ color: {st.colLearn} }}
# .revlog-review {{ color: {st.colMature} }}
# .revlog-relearn {{ color: {st.colRelearn} }}
# .revlog-ease1 {{ color: {st.colRelearn} }}
# table.review-log {{ {revlog_style} }}
# </style>"""
#
#         return change_dates_to_heb(style + self._backend.card_stats(card_id))
#
#
# # def on_card_info1(self, _old) -> None:
# #         showInfo("134")
# anki.collection.Collection.card_stats = wrap(anki.collection.Collection.card_stats, card_stats1, "around")


#תאריך עברי בטבלה במסך דפדוף


def get_cell(self, index: QModelIndex) -> Cell:
    txt:str =self.get_row(index).cells[index.column()].text
    if txt is not None:
        cell = txt.split("@")
        if is_date(cell[0][:10]):
            date = cell[0][:10]
            cell[0] = f"{convert_table_to_heb(date)} "
            self.get_row(index).cells[index.column()].text = "@".join(cell)
    return self.get_row(index).cells[index.column()]

aqt.browser.table.model.DataModel.get_cell = wrap(aqt.browser.table.model.DataModel.get_cell, get_cell)
    

#תאריך עברי מעל כפתורי התשובה במסך מבחן

from datetime import datetime, timedelta

def _button_Time(self, i: int, v3_labels: Optional[Sequence[str]] = None) -> str:
    if self.mw.col.conf["estTimes"]:
        if v3_labels:
            txt = v3_labels[i - 1]
        else:
            txt = self.mw.col.sched.nextIvlStr(self.card, i, True) or ""
        today = datetime.today()
        delta = timedelta(seconds=self.mw.col.sched.nextIvl(self.card, i))
        d = today + delta
        y = d.strftime('%Y')
        m = d.strftime('%m')
        d = d.strftime('%d')
        # hebday = str(datetime(int(y),int(m),int(d)).weekday()).replace("6","א").replace("0","ב").replace("1","ג").replace("2","ד").replace("3","ה").replace("4","ו").replace("5","ש")
        # showInfo(str(hebday))
        hebdate = GregorianDate(int(y), int(m), int(d)).to_heb().hebrew_date_string()
        # showInfo(str(dstr))
        ivl_secs = self.mw.col.sched.nextIvl(self.card, i)
        a = self.mw.col.format_timespan(ivl_secs, FormatTimeSpan.CONTEXT_FIELD_NUMBER)
        # showInfo(str(a))

        # return f"<span class=nobold>{txt}</span><br><span class=hebdate>{hebday}, {hebdate}</span><br>"
        return f"<span class=nobold>{txt}<br><span class=hebdate>{hebdate}</span></span>"
    else:
        return ""



aqt.reviewer.Reviewer._buttonTime = wrap(aqt.reviewer.Reviewer._buttonTime, _button_Time)

# מידע כרטיס

def update_card(self, card_id: CardId | None, _old) -> None:
    self.web.eval( f"""
          anki.cardInfoPromise.then((c) => c.updateStats({json.dumps(card_id)}));
//"""   + """
    //var cardinfohtml = ""
    //var firsttime = 0
    setTimeout(() =>  {
    //if (firsttime == 0){
    //  cardinfohtml = document.body.innerHTML;
    //  console.log(cardinfohtml)
    //  firsttime = 1;
    //}
    //else{
    //  document.body.innerHTML = cardinfohtml;
    //  anki.cardInfoPromise.then((c) => c.$set({ cardId: card_id_json })); """ + """
    //        console.log(cardinfohtml)
//
    //}
    var _GEMATRIOS = {
      1: 'א',
      2: 'ב',
      3: 'ג',
      4: 'ד',
      5: 'ה',
      6: 'ו',
      7: 'ז',
      8: 'ח',
      9: 'ט',
      10: 'י',
      20: 'כ',
      30: 'ל',
      40: 'מ',
      50: 'נ',
      60: 'ס',
      70: 'ע',
      80: 'פ',
      90: 'צ',
      100: 'ק',
      200: 'ר',
      300: 'ש',
      400: 'ת'
    }

    function Division_without_a_remainder(num, Divide) {
      var c = num - (num % Divide);
      return (c / Divide);
    }

    function _stringify_gematria(letters) {
      // Insert geresh or gershayim symbols into gematria.

      len = letters.length
      if (len > 1) {
        return `${letters.slice(0, -1)}"${letters.slice(-1)}`;
      }
      else if (len == 1) {
        return letters + "'"
        return letters
      }
      else {
        return ""
      }
    }
    function _get_letters(num) {
      //Convert numbers under 1,000 into raw letters.
      var ones = num % 10;
      var tens = num % 100 - ones;
      var hundreds = num % 1000 - tens - ones;
      var four_hundreds = ''
      for (let i = 0; i < Division_without_a_remainder(hundreds, 400); i++) {
        four_hundreds += 'ת'
      }
      var hundreds = hundreds % 400;
      if (ones == 0) { var ones = '' } else { var ones = _GEMATRIOS[ones]; }
      if (tens == 0) { var tens = '' } else { var tens = _GEMATRIOS[tens]; }
      if (hundreds == 0) { var hundreds = '' } else { var hundreds = _GEMATRIOS[hundreds]; }
      letters = four_hundreds + hundreds + tens + ones;
      return letters.replace(/יה/g, 'טו').replace(/יו/g, 'טז')
    }
    function _num_to_str(num, thousands = false) {
      /*Return gematria string for number.

      Parameters
      ----------
        num : int
          The number to get the Hebrew letter representation
      thousands: bool, optional
          True if the hebrew returned should include a letter for the
          thousands place ie. 'ה׳' for five thousand.

        Returns
      -------
        str
          The Hebrew representation of the number. */
      var letters = _stringify_gematria(_get_letters(num));
      if (thousands == true && Division_without_a_remainder(num, 1000) != 0) {
        thousand = _get_letters(Division_without_a_remainder(num, 1000)) + "'";
        var letters = thousand + letters
      }
      return letters

    }
    function Convert_date_to_heb(i) {
      var s = i.split("-")
      var y = parseInt(s[0])
      var m = parseInt(s[1]) - 1
      var d = parseInt(s[2])
      const date = new Date(Date.UTC(y, m, d));
      var num_heb_dete = new Intl.DateTimeFormat('he-u-ca-hebrew', { year: 'numeric', month: 'numeric', day: 'numeric' }).format(new Date(date))
      var n_h_d = num_heb_dete.split(" ")
      n_h_d[0] = _num_to_str(n_h_d[0])
      n_h_d[n_h_d.length - 1] = _num_to_str(n_h_d[n_h_d.length - 1], thousands = false)
      heb_date_str = ""
      n_h_d.forEach(element => {
        heb_date_str += element
        heb_date_str += " "
      });
      return heb_date_str
    }

function convertDatesInHTML(html) {
  const dateRegex = /(\d{4})-(\d{2})-(\d{2})/g;
  const convertedHTML = html.replace(dateRegex, (match, year, month, day) => {
    return Convert_date_to_heb(`${year}-${month}-${day}`);
    });
  //יש בעיה שחלון לא מתרענן במעבר לכרטיס הבא. לכאורה יש בעיה עם האופן שבו זה מיושם על ידי השורה הבא
    document.body.innerHTML = convertedHTML;
    }
        convertDatesInHTML(document.body.innerHTML)
        }
        , 200)"""
    )

aqt.browser.card_info.CardInfoDialog.update_card = wrap(aqt.browser.card_info.CardInfoDialog.update_card, update_card, "around")

# פונקציית JS ישנה להמרת תאריך לועזי לעברי עם בעיות
#
# function converter() {
#
#
#       var anki_card = document.body.innerHTML
#           //console.log(anki_card)
#       var pat = /\d{4}-\d{2}-\d{2}/g
#       var strrep2 = anki_card.match(pat);
#         console.log(typeof(strrep2))
#       // console.log(strrep2)
#       //var times = strrep2.length
#       var heb_elem = Convert_date_to_heb(element);
#         anki_card = anki_card.replace(strrep2, heb_elem);
#       var iter = 0
#       //while (4 > iter) {
#       //  const element = strrep2[iter]
#       //  var heb_elem = Convert_date_to_heb(element);
#       //  anki_card = anki_card.replace(element, heb_elem);
#       //  iter++
#       //};
#
#      document.body.innerHTML = anki_card;
#     }
#
#     // if (firsttime == 1){
#     //  cardinfohtml = document.body.innerHTML;
#     //  }
#        // converter()
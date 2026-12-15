import pathlib
import re
from datetime import datetime
from typing import NamedTuple, Iterable

import win32com.client
from anki.cards import Card
from anki.notes import Note
from anki.utils import ids2str, tmpfile, join_fields
from aqt.utils import showWarning, openLink, showText
import shutil
from .lib.pyluach.dates import GregorianDate
from .printUI import *

config = mw.addonManager.getConfig(__name__)
more_q_in_a_notetypes = ("06 שאלות ותשובות מרובות- לאחר הצגת התשובה מופיעה שאלה נוספת המקושרת לאותה שאלה (כרטיס אחד)",
                         "07 כמו 06 רק שכל שאלה מוצגת גם בתור המשך לשאלות הקודמות וגם בתור כרטיס נפרד (עד 9 כרטיסים)",
                         "07 כמו 06 רק שכל שאלה מוצגת גם בתור המשך לשאלות הקודמות וגם בתור כרטיס נפרד (עד 10 כרטיסים)",
                         "15 - שאלות ותשובות מרובות", "17 - שאלות ותשובות מרובות- כל שלב מוצג גם בתור שאלה נפרדת")

files_to_copy = []
class FileInfo(NamedTuple):
      name: str
      path: str

def files_in_note(note: Note) -> Iterable[FileInfo]:
      """
      Returns FileInfo for every file referenced by the note.
      Skips missing files.
      """
      for file_ref in note.col.media.files_in_str(note.mid, join_fields(note.fields)):
          if os.path.exists(file_path := os.path.join(note.col.media.dir(), file_ref)):
              yield FileInfo(file_ref, file_path)

def copy_media_files(note: Note) -> None:
    for file in files_in_note(note):
        files_to_copy.append(file)



def copy_file(src_path, dest_path):
    try:
        shutil.copy(src_path, dest_path)
        print(f"File copied from {src_path} to {dest_path} successfully.")
    except FileNotFoundError:
        print(f"Error: File not found at {src_path}.")
    except PermissionError:
        print(f"Error: Permission denied. Make sure you have the necessary permissions.")
    except Exception as e:
        print(f"An error occurred: {e}")


from PyQt6.QtCore import QUrl
from PyQt6.QtPrintSupport import QPrintDialog, QPrinter
import os
import html

def create_filtered_deck(_filter_string):
    today_heb = GregorianDate.today().to_heb().hebrew_date_string()
    now = datetime.now().strftime('%H:%M:%S')
    f_deck_name = mw.col.decks.new_filtered("שאלות שהודפסו בתאריך: " + today_heb + " " + now)
    f_deck = mw.col.decks.current()
    f_deck['resched'] = True
    f_deck['delays'] = None
    f_deck['terms'] = [[_filter_string, 10000, 6]]
    mw.col.decks.save(f_deck)
    mw.col.sched.rebuild_filtered_deck(f_deck_name)
    mw.reset()

def create_tmp_file(file_type):
    if file_type != "file":
        return tmpfile(suffix=".html")
    else:
        return


def templates_for_card(card: Card ,cardside):
    template = card.template()
    q, a = None, None
    if cardside == "q":
        return q or template.get("qfmt")
    elif cardside == "a":
        return a or template.get("afmt")


def get_styled_cards(c, show_hint, state):
    c_str = ""
    if state == "q":
        q_str = c.render_output(True, False).question_text
        c_str += mw.prepare_card_text_for_display(q_str)
    elif state == "a":
        a_str = c.render_output(True, False).answer_text.replace(c.render_output(True, False).question_text, "")
        c_str += mw.prepare_card_text_for_display(a_str)
    elif state == "qa":
        qa_str = c.render_output(True, False).answer_text
        c_str += mw.prepare_card_text_for_display(qa_str)
    # הצגת הרמזים והמקורות המוסתרים ומחיקת שם השדה
    if show_hint:
        pattern = re.compile(r'''<a\s+class=hint\s+href="#"\s+onclick="this\.style\.display=\'none\';\s*document\.getElementById\(\'(?:[^\']+|\\')*\'\)\.style\.display=\'block\';\s*return false;">.*?</a>''', re.DOTALL)
        c_str = pattern.sub('', c_str)
        c_str = c_str.replace('class=hint style="display: none"', "")

    if c.note_type()["name"] in more_q_in_a_notetypes:
        elements_to_replace = ['''
<button onclick=showall()>
    הצג הכל
</button>
<button onclick=hideall()>
    הסתר הכל
</button>

''',
'''
<button onclick=showall()>
    הצג הכל
</button>
<button onclick=hideall()>
    הסתר הכל
</button>
</tbody>
''',"hidden>","    hideall()"]

        for num in range(0, 11):
            elements_to_replace.append(f'''<button id="bq{num}" onclick=show("q{num}")>
    הצג את שאלה {num}
</button>''')
            elements_to_replace.append(f'''<<button id="ba{num}" onclick=show("a{num}")>
    הצג את תשובה {num}
</button>''')
            elements_to_replace.append(f'''
<button id="ba{num}" onclick=show("a{num}")>
    הצג את תשובה {num}
</button>''')
        for element in elements_to_replace:
            c_str = c_str.replace(element, "")

    return c_str


def get_fields_txt_for_cards(c, state):
    c_str = ""
    for fld, val in c.note().items():
        c_t = str(templates_for_card(c, state))
        if fld in c_t and val != "":
            if state in ("q", "qa"):
                c_str += "<b>" + str(fld) + "</b>" + ": " + str(val) + "<br>"
            elif state == "a":
                c_str += " " + "<b>" + str(fld) + "</b>" + ": " + str(val)
                if c.note_type()["name"] in more_q_in_a_notetypes:
                    c_str += "<br>"
    return c_str


def for_all_cards(ids, buf, numer, show_hint, add_deck, styled, state):
    num = 0
    for j, cid in enumerate(ids):
        c = mw.col.get_card(cid)
        deck = mw.col.decks.name(c.did)
        num += 1
        if numer and styled:
            buf.write(str(num))
        elif numer:
            buf.write("<br>" + str(num) + ": ")
        else:
            buf.write("<br>")

        if styled and state == "qa":
            c_str = get_styled_cards(c, show_hint, "qa")
        elif styled:
            c_str = get_styled_cards(c, show_hint, state)
        elif not styled and state == "qa":
            c_str = ""
            if c.note_type()["name"] not in more_q_in_a_notetypes:
                c_str += get_fields_txt_for_cards(c, "q")
            c_str += get_fields_txt_for_cards(c, "a")
        else:
            c_str = get_fields_txt_for_cards(c, state)
        # media ref change to local
        c_str = c_str.replace(' src="', f' src="{buf.name.split("/")[-1].replace(".html", "_files")}/')
        if c_str == "":
            buf.write("(ריק)")
        else:
            buf.write(c_str)
        if add_deck:
            buf.write(f"""<br><b>חפיסה:</b>{deck}<br>""")

        # media
        note = c.note()
        if note:
            copy_media_files(note)
        if state in ("a", "qa"):
            if j % 50 == 0:
                mw.progress.update("מדפיס %d כרטיסים." % (j + 1))


def onPrint(self, savepath, did, formating, ptintorfile, sortqbefore, numer, show_hint, add_deck, deckname, order, ascending,filtered_deck):
    ids = []
    for card_id in mw.col.find_cards(did, order=mw.col.get_browser_column(order), reverse=ascending):
        ids.append(card_id)
    if filtered_deck:
        _filter_string = ""
        for cid in ids:
            _filter_string += f"cid:{str(cid)} OR "
        create_filtered_deck(_filter_string[:-4])

    tsavepath = create_tmp_file(ptintorfile) or savepath

    if ptintorfile == "xml":
        formating = False
        sortqbefore = False
        buf = open(savepath, "w", encoding="utf8", newline='\n')
        buf.write(
            '''<ArrayOfשאלה_ותשובה xmlns="http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97" xmlns:i="http://www.w3.org/2001/XMLSchema-instance">\n
''')
    else:
        buf = open(tsavepath, "w", encoding="utf8")
        buf.write(
            "<html><head>" + '<meta charset="utf-8">' + '</head><body dir="rtl">'
            # "<html><head>" + '<meta charset="utf-8">' + mw.baseHTML() + '</head><body dir="rtl">'
        )

        buf.write(
            """<style>
    img { max-width: 100%; }
    .playImage { display: none; }
    </style>"""
        )

    mw.progress.start(immediate=True)
    if formating:
        if sortqbefore:
            for_all_cards(ids, buf, numer, show_hint, add_deck, True, "qa")
        else:
            for_all_cards(ids, buf, numer, show_hint, add_deck, True, "q")
            for_all_cards(ids, buf, numer, show_hint, add_deck, True, "a")
        buf.write("</body></html>")

    elif ptintorfile != "xml":
        if sortqbefore:
            for_all_cards(ids, buf, numer, show_hint, add_deck, False, "qa")
        else:
            for_all_cards(ids, buf, numer, show_hint, add_deck, False, "q")
            for_all_cards(ids, buf, numer, show_hint, add_deck, False, "a")
            buf.write("<br>")
        buf.write("</body></html>")
    else:
    #     print to xml
        num = 0
        for j, cid in enumerate(ids):
            c = mw.col.get_card(cid)
            num += 1
            buf.write('''<שאלה_ותשובה>''')
            buf.write('''<הערות i:nil="true"/>\n''')

            deckname = deckname.replace("::", "/")
            deckname = deckname.replace("<br>", "&#xD;\n")
            deckname = re.sub('<.*?>', '', deckname)
            deckname = re.sub('&(?!quot;|amp;|apos;|gt;|lt;|#xD;)\w+;', '', deckname)
            deckname = re.sub('<.*?>', '', deckname)
            deckname = deckname#\
                # .replace('"',"&quot;")\
                # .replace("'","&apos;")\
                # .replace(">","&gt;")\
                # .replace("<","&lt;")\
                # .replace("&","&amp;")
            buf.write(f'''<נתיב>{"שאלות מאנקי/" + deckname}</נתיב>\n''')

            buf.write('''<רמז i:nil="true"/>\n''')

            qfields = ""
            afields = ""

            for fld, val in c.note().items():

                q = str(templates_for_card(c, "q"))
                a = str(templates_for_card(c, "a"))

                if fld in q:
                    qfields += str(val)
                elif fld in a:
                    afields += str(val)

            if qfields != "":
                buf.write('<שאלה_כמחרוזת>\n')
                if numer:
                    buf.write(str(num) + ": ")
                qfields = qfields.replace("<br>", "&#xD;\n")
                qfields = re.sub('<.*?>', '', qfields)
                qfields = re.sub('&(?!quot;|amp;|apos;|gt;|lt;|#xD;)\w+;', '', qfields)
                buf.write(qfields
                          # .replace('"',"&quot;")
                          # .replace("'","&apos;")
                          # .replace(">","&gt;")
                          # .replace("<","&lt;")
                          # .replace("&","&amp;")
                          )
                # buf.write(html.unescape(qfields).replace('"',"&quot;").replace("&","&amp;").replace("'","&apos;").replace("<br>", "&#xD;\n").replace(">","&gt;").replace("<","&lt;"))
                buf.write('</שאלה_כמחרוזת>\n')
            else:
                buf.write('''\n<שאלה_כמחרוזת i:nil="true"/>''')

            if afields != "":
                buf.write('<תשובה_כמחרוזת>')
                afields = afields.replace("<br>", "&#xD;\n")
                afields = re.sub('<.*?>', '', afields)
                afields = re.sub('&(?!quot;|amp;|apos;|gt;|lt;|#xD;)\w+;', '', afields)
                buf.write(afields
                          # .replace('"',"&quot;")
                          # .replace("'","&apos;")
                          # .replace(">","&gt;")
                          # .replace("<","&lt;")
                          # .replace("&","&amp;")
                          )
                buf.write('</תשובה_כמחרוזת>\n')
            else:
                buf.write('''\n<תשובה_כמחרוזת i:nil="true"/>''')

            buf.write('''</שאלה_ותשובה>\n''')

            if j % 50 == 0:
                mw.progress.update("מדפיס %d כרטיסים." % (j + 1))

        buf.write('''\n</ArrayOfשאלה_ותשובה>''')

    buf.close()
    global files_to_copy
    if len(files_to_copy) > 0:
        if ptintorfile == "doc":
            showInfo("עקב באג בהמרה לוורד התמונות לא משולבות ישירות הקובץ אלא הן הועתקו לתיקייה עם שם זהה ויש להעתיק אותן משם למיקום הרצוי בקובץ.")
        elif ptintorfile == "xml":
            showInfo("הקבצים המצורפים לשאלות שיוצאו הועתקו לתיקייה עם שם זהה לקובץ שנוצר. יש לצרף אותם ידנית בתוכנת קל לזכור.")

        media_path = tsavepath.replace(".html", "") +"_files\\"
        pathlib.Path(media_path[:-1]).mkdir(parents=True, exist_ok=True)
        for file in files_to_copy:
            copy_file(file.path, media_path + file.name)

        if ptintorfile in ("doc", "xml"):
            for file in files_to_copy:
                media_path = tsavepath.replace(".html", "") + "_קבצים\\"
                copy_file(file.path, media_path + file.name)

        files_to_copy = []

    if ptintorfile == "doc":
        try:
            mw.progress.finish()
            # todo: באג בוורד שלא שומר תמונות כחלק מהקובץ
            word = win32com.client.Dispatch('Word.Application')
            doc = word.Documents.Add(tsavepath)
            savepath = savepath.replace(".html", ".docx")
            doc.SaveAs(savepath, FileFormat=16)
            # word.Selection.WholeStory()
            # word.Selection.Copy()
            # doc.Close()
            #
            # # Open new document, paste HTML and save to save images
            # doc = word.Documents.Add()
            # word.Selection.Paste()
            # doc.SaveAs(savepath.replace(".html", ".docx"), FileFormat=16)
            doc.Close()

            # os.remove(tsavepath)
            word.Quit()
            # savepath = savepath.replace(".html", ".docx")
        except:
            mw.progress.finish()
            showWarning("שגיאה בהתחברות לתוכנת וורד.")

    elif ptintorfile == "pdf":
        mw.progress.finish()
        savepath = savepath.replace(".html", ".pdf")
        DlgWebPrinter(mw, tsavepath, savepath, "pdf")

    elif ptintorfile == "printonly":
        mw.progress.finish()
        DlgWebPrinter(mw, tsavepath , savepath, "printonly")

    else:
        mw.progress.finish()
        # slash = '\ '
        # os.startfile(savepath.replace("/", slash[0]), "print")
        # os.startfile(savepath.replace("/", slash[0]))

    if ptintorfile != "printonly":
        # showInfo(savepath)
        openLink(QUrl.fromLocalFile(savepath))


import html
import xml.etree.ElementTree as ET
from aqt import mw
from aqt.utils import tooltip, showInfo, showWarning
from . import impoortdialog
from .xaml_to_html_converter import convert_kalizcor_xaml_to_html

open_impoortdialog = 0
def import_xaml(xml, deck_dest, model, import_style):
    global open_impoortdialog
    import_ = False
    fields = 0
    warning = 0
    if True:
    # try:
        for x in xml:
            tree = ET.parse(str(x))
            root = tree.getroot()
            for child in root:
                if child.find("{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}שאלה_כמחרוזת"):
                    showWarning(f"הקובץ{xml} לא הומר.\nניתן להמיר דרך חלון זה קבצי XML שיוצאו מתוכנת קלזכור בלבד.\nלייבוא טקסט יש להשתמש באפשרות הייבוא הרגילה.")
                else:
                    if import_style and child.find("{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}זאמל_שאלה") is not None:
                        q_iter = "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}זאמל_שאלה"
                        a_iter = "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}זאמל_תשובה"
                        style = True
                    else:
                        q_iter = "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}שאלה_כמחרוזת"
                        a_iter = "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}תשובה_כמחרוזת"
                        style = False
                    for q in child.iter(q_iter):
                        for a in child.iter(a_iter):
                            for s in child.iter(
                                    "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}נתיב"):
                                for h in child.iter(
                                        "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}רמז"):
                                    for n in child.iter(
                                            "{http://schemas.datacontract.org/2004/07/%D7%9C%D7%90_%D7%90%D7%A9%D7%9B%D7%97}הערות"):
                                        #if nothing in field do not import this field
                                        if style:
                                            q = convert_kalizcor_xaml_to_html(q.text) if q.text is not None else ""
                                            a = convert_kalizcor_xaml_to_html(a.text) if a.text is not None else ""
                                        else:
                                            q = q.text or ""
                                            a = a.text or ""
                                            q = html.escape(q, quote=False).strip().replace("\n", "<br>")
                                            a = html.escape(a, quote=False).strip().replace("\n", "<br>")

                                        h = h.text or ""
                                        n = n.text or ""
                                        #import to text, no html.
                                        h = html.escape(h, quote=False).strip().replace("\n", "<br>")
                                        n = html.escape(n, quote=False).strip().replace("\n", "<br>")
                                        # Create new note
                                        duplicated_note = mw.col.new_note(int(model))
                                        # Copy tags and fields (all model fields) from original note
                                        duplicated_note.tags = ""
                                        # Copy tags and fields (all model fields) from original note
                                        new_note_len = len(duplicated_note.fields)
                                        import_ = True
                                        fields = 0
                                        if new_note_len == 2:
                                            duplicated_note.fields = (q, a)
                                            fields = 2
                                        elif new_note_len == 3:
                                            duplicated_note.fields = (q, a, s.text)
                                            fields = 3
                                        elif new_note_len == 4:
                                            duplicated_note.fields = (q, a, s.text, h)
                                        elif new_note_len >= 4:
                                            duplicated_note.fields = (q, a, s.text, h, n)
                                        else:
                                            if warning == 0:
                                                showWarning("יש לבחור סוג כרטיס המכיל חמש שדות או פחות.")
                                            warning = 1
                                            import_ = False
                                            if open_impoortdialog == 0:
                                                open_impoortdialog = 1
                                                impoortdialog.open_window()
                                            else:
                                                open_impoortdialog = 0
                                        mw.col.add_note(note=duplicated_note, deck_id=int(deck_dest))
        # Add note to database
        mw.progress.finish()
        mw.reset()
        if fields == 3:
            showInfo("מכיון שנבחר סוג כרטיס עם שלוש שדות בלבד הושמטו השדות 'רמז', 'הערות'.")
        elif fields == 2:
            showInfo("מכיון שנבחר סוג כרטיס עם שתי שדות בלבד הושמטו השדות 'מקור', 'רמז', 'הערות'.")
        if import_ == True:
            tooltip("ההמרה הושלמה בהצלחה")
    # except:
    #     showWarning("שגיאה: קובץ XML לא תקין.")


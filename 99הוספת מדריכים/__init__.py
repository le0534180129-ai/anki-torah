import webbrowser
from pathlib import Path

from aqt import mw
from aqt.qt import QAction, QIcon
from aqt.utils import qconnect, showText

current_directory = str(Path(__file__).parent.resolve())


def open_file(filename) -> None:
    webbrowser.open_new(f"file://{current_directory}/{filename}")


def add_help_menu(text, icon, func):
    action = QAction(text, mw)
    action.setIcon(QIcon(f"{current_directory}/{icon}"))
    qconnect(action.triggered, func)
    mw.form.menuHelp.addAction(action)


tech_support_html = """
    <center>
        <h2><u>תמיכה טכנית</u></h2>
        <h4>גירסא זו של תוכנת אנקי מופצת על ידי "הפצת אנקי" למען עמלי התורה שליט"א</h4>
        לעזרה, תמיכה טכנית ודיווח על תקלות וכדו' ניתן לשלוח מייל לכתובת: <b><a href="mailto:anki4tora@gmail.com"
                target="popup"
                onclick="window.open('mailto:anki4tora@gmail.com','name','width=600,height=400')">anki4tora@gmail.com</a>
        </b>.<br>
        לקבלת הגירסא העדכנית ביותר המופצת על ידינו ניתן לשלוח מייל לכתובת:<b><a href="mailto:3422973@gmail.com"
                target="popup"
                onclick="window.open('mailto:3422973@gmail.com','name','width=600,height=400')">3422973@gmail.com</a></b><br>
        ניתן להירשם לקבלת עדכונים לכשתצא גירסא חדשה בעז"ה בשליחת המילה "עדכונים" לכתובת: <b><a
                href="mailto:anki4tora@gmail.com?subject=%D7%A2%D7%93%D7%9B%D7%95%D7%A0%D7%99%D7%9D" target="popup"
                onclick="window.open('mailto:anki4tora@gmail.com?subject=%D7%A2%D7%93%D7%9B%D7%95%D7%A0%D7%99%D7%9D','name','width=600,height=400')">anki4tora@gmail.com.</a></b><br>
        <br>
        <b>שים לב! על אף שהשיטה שעליה מבוססת התוכנה הוכיחה את עצמה, </b><br>
        <b>מ"מ התוכנה אינה מחליפה חזרה מתוך הגמ' אלא באה כנדבך נוסף לידיעת התורה.</b>
    </center>
    <p style="text-align:right;"><b>בברכת התורה.</b><br>
        "הפצת אנקי."
        <br>
        גירסת התוכנה: אדר ב פד.
    </p>
    <br>
    <center>
        <h6><u>© כל הזכויות על שדרוגי התוספים ושאר הפיתוחים שהתווספו על ידי "הפצת אנקי" שמורות.</u></h6>
             לפי כללי רישיון AGPL3.
    </center>"""

dict_text = """
    <style>
        .r {
            line-height: 1.6;
            direction: rtl;
            text-align: left;
        }
    </style>
    <center>
        <p style="font-size:20px;">מילון מושגים לתוכנת אנקי</p>
    </center>
    <div class="r">-<b>"מאגר"</b>- כלל נתוני המשתמש של הפרופיל הנוכחי.
        <br><b>-"פרופיל"/"משתמש" </b>– מאפשר להפריד בין משתמשים שונים בתוכנה כך שלכל אחד יהיו העדפות וסוגי כרטיסים, חפיסות
        ושאר נתוני המשתמש בלי קשר לשני.
        <br><b>-"חפיסה"= נושא</b>- כל שאלה צריכה להשתייך לנושא מסוים. למשל, שאלות על מס' ב"ב יהיו בחפיסה "ב"ב".
        <br><b>-תת חפיסה: </b>נושא המשתייך לנושא אחר- לדוגמא: פרק השותפין בב"ב.
        <br><b>-רשומה:</b> תוכן השאלה והתשובה הבסיסי שממנו תיווצר/יווצרו שאלות בפועל. לדוגמא: בשאלה מסוג נושאים יש לכתוב נושא ומקור וכתוצאה מכך יווצרו שתי שאלות- אחת תשאל היכן כתוב הנושא והשניה תשאל מה כתוב במקור פלוני.
        <br><b>-סוג רשומה:</b> סוג הרשומה שעל פיו תוצג השאלה בפועל. לדוגמא: השלם את החסר.
        <br><b>-כרטיס: </b>השאלה המוצגת בפועל שנוצרת כתוצאה מרשומה. יתכנו כמה כרטיסים השייכים לרשומה אחת. למשל בסוג רשומה
        "05 מבחן על נושאים ומקורות" נוצרים שני כרטיסים - אחד ששואל היכן כתוב הנושא, והשני ששואל מה כתוב במקום מסוים. שניהם נוצרים כתוצאה
        מרשומה שכותבים בה את הנושא והמקור.
        <br><b>-"אחים": </b>שני כרטיסים השייכים לאותה רשומה.
        <br><b>-"שדה": </b>חלק מהכרטיס כגון "שאלה", "תשובה", "מקור" וכו'.
        <br><b>-"תזמון":</b> קביעת מרווח הזמן שבין החזרה הנוכחית לחזרה הבאה.
        <br><b>-"שוב": </b>ציון לשאלה האומר בעצם "לא יודע"- במקרה כזה התוכנה מתחילה את מחזור החזרות על השאלה מההתחלה (היום,
        מחר וכן הלאה) בלי קשר למרווח שבין החזרות שהיה לפני כן.
        <br><b>-הטמנה: </b>דחיית השאלה למחר.
        <br><b>-השהייה: </b>הפסקת הצגת השאלה במחזור השאלות עד לביטול ההשהיה בחלון "דפדוף".
        <br><b>-חפיסה "מסוננת": </b>חפיסה שאינה מכילה כרטיסים משל עצמה אלא רק כרטיסים המשויכים לחפיסות אחרות. לאחר חזרה
        עליהם,
        הכרטיסים יחזרו לחפיסה המקורית שבה היו. משמש לחזרה מיוחדת כגון רק שאלות מהיום (ולא שאלות שבאיחור), רק שאלות "בוגרות"
        וכדו'.
        <br><b>-"לימוד מותאם": </b>חזרה שלא לפי סדר החזרות הרגיל. יכול להועיל לחזור על כרטיסים שלא זוכרים מספיק טוב וניתן
        להם
        ציון "שוב" או לחזרה נפרדת לפני מבחן גדול. ניתן להגדיר האם חזרה כזאת תתזמן את הכרטיסים מחדש או שסדר החזרה הרגיל ישמר.
        <br><b>-מצב כרטיס "חדש"</b>- כרטיס שנכתב ועדיין לא נעשתה עליו חזרה
        <br><b>-מצב כרטיס "לימוד"</b>- כרטיס שניתן לו ציון שוב או כרטיס חדש שעבר רק חזרה אחת.
        <br><b>-מצב כרטיס "חזרה"</b>- כרטיס שעבר את שלב ה"לימוד" ונמצא במחזור החזרות הרגיל.
        <br><b>-כרטיס "צעיר"</b>- כרטיס שהמרווח בין התזמונים שלו הוא פחות משלושה שבועות.
        <br><b>-כרטיס "בוגר"</b>- כרטיס שהמרווח בין התזמונים שלו הוא יותר משלושה שבועות.
        <br><b>-כרטיס עלוקה: </b>כרטיס שמספר פעמים הציון שניתן בבחינה עליו היה "שוב". כרטיס כזה דורש לימוד מחדש או עריכה
        נוספת
        מכיון שהמשתמש לא יודע את התשובה עליו פעם אחר פעם וזה אומר שהצורה הנוכחית של הידע או של הכתיבה שלו לא יעילות לחזרה.
        <br><b>-"תגית": </b>שיוך השאלה לנושאים נוספים מעבר לנושא שבו עוסקת החפיסה. למשל "רוב", "חזקה" וכו'. יכול להועיל
        (במידה ונכתב בשאלה) בחיפוש מהיר של שאלות לפי נושאים וכן ביצירת "לימוד מותאם" או "חפיסה מסוננת" לצורך בחינה על נושא
        מסוים.
        <br><b>-"דירוג": </b>החזרה/לימוד האחרון שבו נתת ציון לכרטיס (קל, קשה, שוב וכדו').
        <br><b>-"קלות": </b>הגדרת רמת הקושי של השאלה. ככל שהקלות יותר גבוהה כך המרווח בין חזרה לחזרה אחרת יהיה גדול יותר
        באופן
        יחסי לקלות נמוכה יותר. נקבע לפי כמות הפעמים שנבחר ציון "קל,"טוב", קשה".
    </div>
"""

phone_info_html ="""
    <div style="text-align: center;"><span style="text-decoration: underline; font-size: 18pt;"><strong>המערכת הטלפונית</strong></span></div>
    <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;"><br />לתועלת הרבים הוקם קו טלפון המאפשר חזרות על פי העקרונות של תוכנת אנקי באמצעות הקלטת שאלות ותשובות ומבלי להזדקק למחשב. בנוסף, המערכת הטלפונית מתעדכנת מדי יום בשאלות על הדף היומי.</span></div>
    <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif;"><span style="font-size: 12pt;">בסייעתא דשמיא כבר מאות בני תורה זוכים לחזור על לימודם ולשנן בכל רגע פנוי- גם "ובלכתך בדרך" עד שבסייעתא דשמיא נעשים דברי התורה אצלם כמונחים בקופסא.</span><br /><br /></span></div>
    <div style="text-align: center;"><span style="font-family: arial, helvetica, sans-serif;"><strong> <span style="font-size: 18pt;"> מספר הטלפון של המערכת: 0799-400-404 </span></strong></span></div>
    <div style="text-align: center;"><span style="font-family: arial, helvetica, sans-serif;"><strong><span style="font-size: 14pt;"> מספר בארה"ב: 151-832-99-603</span></strong></span></div>
    <div style="text-align: center;"><span style="font-family: arial, helvetica, sans-serif;"><strong><span style="font-size: 14pt;"> מספר באנגליה: 443-306-130-318<br /></span></strong></span></div>
    <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 10pt;">לקבלת מידע נוסף שלחו מייל לכתובת<a href="mailto:ankikol2@gmail.com"> ankikol2@gmail.com</a> וציינו בנושא "מידע".</span></div>
    <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 10pt;">הערה: קיים מספר לשיחות חינם המיועד לבעלי כמות דקות שיחה מוגבלת או בחורי ישיבה.</span></div>
"""

donate_info_html ="""
    <div style="text-align: center;"><span style="text-decoration: underline; font-size: 18pt;"><strong>תרום לפרסום התוכנה</strong></span></div>
        <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;"><br />היות וישנם רבים שיכולים לקבל תועלת בזכירת הלימוד מהתוכנה והמערכת הטלפונית ברצוננו להוסיף ולפרסמם.</span></div>
        <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;"><br />ניתן לתרום למימון פרסומות דרך אתר נדרים פלוס בכתובת:</span></div>
        <br />
    <div style="text-align: center;"><span style="font-family: arial, helvetica, sans-serif;"><strong> <span style="font-size: 15pt;"><a href="https://nedar.im/lGvN"> https://nedar.im/lGvN</a></span></strong></span></div>
        <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;"><br />או בעמדות נדרים בבתי כנסת בחיפוש "אנקי" ובתוצאות לבחור ב"ישיב"ז זכרון יוסף" ושם בתרומה לפרסום.</span></div>
        <br />
        <br />
        <div style="text-align: justify;"><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;">כמו כן ניתן לתרום דרך מערכת אנקי קול בטלפון:</span><strong> <span style="font-size: 18pt;">0799-400-404 </span></strong></span><span style="font-family: arial, helvetica, sans-serif; font-size: 12pt; text-align: justify;">שלוחה 6.</span></div>
        <br />
    <div style="text-align: center;"><span style="font-size: 12pt;">תזכו למצוות.</span></div>

"""


def technical_support() -> None:
    showText(tech_support_html, type="html", title="תמיכה טכנית")

def dictionary() -> None:
    showText(dict_text, type="html", title="מילון מושגים לתוכנת אנקי")

def phone_info() -> None:
    showText(phone_info_html, type="html", title="מידע על המערכת הטלפונית")

def donate_info() -> None:
    showText(donate_info_html, type="html", title="תרום לפרסום התוכנה")


mw.form.menuHelp.removeAction(mw.form.actionDocumentation)
mw.form.menuHelp.removeAction(mw.form.actionAbout)
mw.form.menuHelp.removeAction(mw.form.actionDonate)
add_help_menu(
    "הסבר כללי על שיטת החזרות של תוכנת אנקי",
    "info.png",
    lambda: open_file("explanation.pdf"),
)
add_help_menu(
    "מדריך מקוצר למשתמש - כתיבת שאלות",
    "tutor.ico",
    lambda: open_file("tutor1write.pdf"),
)

add_help_menu("מדריך למשתמש", "tutor2.ico", lambda: open_file("tutor3long.pdf"))
add_help_menu("טיפים חשובים", "tipim.ico", lambda: open_file("tipim.pdf"))
add_help_menu("מילון מושגים", "dictionary.png", dictionary)
add_help_menu("תמיכה טכנית", "ts.ico", technical_support)
add_help_menu("מידע על המערכת הטלפונית", "phone.ico", phone_info)
mw.form.menuHelp.addSeparator()
add_help_menu(
    "זכה את הרבים- לחץ כאן להדפסת מודעת פרסום לתוכנה",
    "ad.png",
    lambda: open_file("advert.pdf"),
)
add_help_menu("תרום לפרסום התוכנה", "handshake.png", donate_info)
mw.form.menuHelp.addAction(mw.form.actionAbout)


def ad_on_first_run():
    config = mw.addonManager.getConfig(__name__)
    try:
        firstrun = config["firstrun"]
    except (KeyError, TypeError):
        firstrun = True
    if firstrun:
        showText(donate_info_html + """<br><br><div style="text-align: center;"><span style="font-size: 12pt;">ניתן לגשת להודעה זו בכל עת דרך תפריט "עזרה"</span></div>""",
        type="html",
        minHeight=470,
        title="תרום לפרסום התוכנה"
            )
        mw.addonManager.writeConfig(__name__, {"firstrun":False})

ad_on_first_run()

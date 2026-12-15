_GEMATRIOS = {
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


def _stringify_gematria(letters):
    """Insert geresh or gershayim symbols into gematria."""
    length = len(letters)
    if length > 1:
        return '{}״{}'.format(letters[:-1], letters[-1])
    if length == 1:
        return '{}׳'.format(letters)
    return ''


def _get_letters(num):
    """Convert numbers under 1,000 into raw letters."""
    ones = num % 10
    tens = num % 100 - ones
    hundreds = num % 1000 - tens - ones
    four_hundreds = ''.join(['ת' for i in range(hundreds // 400)])
    ones = _GEMATRIOS.get(ones, '')
    tens = _GEMATRIOS.get(tens, '')
    hundreds = _GEMATRIOS.get(hundreds % 400, '')
    letters = '{}{}{}{}'.format(four_hundreds, hundreds, tens, ones)
    return letters.replace('יה', 'טו').replace('יו', 'טז')


def _num_to_str(num, thousands=False):
    """Return gematria string for number.

    Parameters
    ----------
    num : int
        The number to get the Hebrew letter representation
    thousands : bool, optional
        True if the hebrew returned should include a letter for the
        thousands place ie. 'ה׳' for five thousand.

    Returns
    -------
    str
        The Hebrew representation of the number.
    """
    letters = _stringify_gematria(_get_letters(num))
    if thousands:
        thousand = _get_letters(num // 1000) + '׳'
        letters = thousand + letters
    return letters



import os
import re

dir_path = os.path.dirname(os.path.realpath(__file__))
path = dir_path + "\\מאגר השאלות"
# we shall store all the file names in this list
filelist = []

for root, dirs, files in os.walk(path):
    # print(dirs)
    # print(files)
    for file in files:
        filelist.append(os.path.join(root, file))
        file_path = os.path.join(path, file)
        new_name = os.path.join(path, file.lower().replace("  ", " "))
        os.rename(file_path, new_name)
        # if file[-5:] == ".apkg":
        #     print (file[-5:])

# print all the file names
# for name in filelist:
#     qq = name.replace("Brachos", "ברכות")
#     os.rename(name, q)

import os
def replace(folder_path, old, new):
    # p = re.compile(r'(\d{2})')
    # num = 0
    print(new)
    for path, subdirs, files in os.walk(folder_path):
        # print(num)
        # num+=1
        for name in subdirs:
            pass
            # search = p.search(name)
            # if search:
            #     dir_int = int(search.groups()[0])
            #     old = str(dir_int)
            # #     if dir_int > 14:
            # #         dir_int+=1
            #     new = str("")
            #     old = str(search.groups()[0])+"-"
            #     print(old)
            # print(new)
            # new = _num_to_str(int(old))
            # else:
            #     old = "234567890"
            # if name[:] == " .apkg":
            #     old = name
            #     new = name[:-6]+ ".apkg"
            # else: return
            if old.lower() in name.lower():
                file_path = os.path.join(path,name)
                new_name = os.path.join(path,name.lower().replace(old,new))
                os.rename(file_path, new_name)
#
# replace(path, '', '')

num = 0
a ={"ברכות": "brachos",
"שבת": "shabbos",
"עירובין": "eruvin",
"פסחים": "pesachim",
"שקלים": "shekalim",
"ראש השנה": "rosh_hashana",
"יומא": "yoma",
"סוכה": "sukka",
"ביצה": "beitza",
"תענית": "taanis",
"מגילה": "megilla",
"מועד קטן": "moed_katan",
"חגיגה": "chagiga",
"יבמות": "yevamos",
"כתובות": "",
"נדרים": "nedarim",
"נזיר": "nazir",
"סוטה": "sotah",
"גיטין": "gitten",
"קידושין": "kidushin",
"בבא קמא": "bavakama",
"בבא מציעא": "bavametzia",
"בבא בתרא": "bava_basra",
"סנהדרין": "",
"מכות": "makkos",
"שבועות": "shavuos",
"עבודה זרה": "avodazara",
"הוריות": "horios",
"זבחים": "zevachim",
"מנחות": "menachos",
"חולין": "chulin",
"בכורות": "bechoros",
"ערכין": "arachin",
"תמורה": "temura",
"כריתות": "krisus",
"מעילה": "meila",
"תמיד": "tamid",
"קינים": "kinnim",
"מדות": "middos",
"נדה": "nidda"
}

for key in a:
    # val = a[key]
    num += 1
# replace("C:\\Users\\OOO\\Desktop\\הרב הורביץ\\מטופל", ")" , "")
    strnum = str(num)
    # if len(strnum) == 1:
    #     strnum = "0"+strnum
    # print(f"{str(num)}{key}")
    # replace(dir_path+ "\\שאלות מאתר מחודדים בפיך", key, f"{str(num)}{key}")
# print(path)


"""שיטה ישנה לטעינת קבצים ישירות מהדיסק"""
# current_menu = mw.form.menuCol


# def extract_num(s, ret=0):
#     p = re.compile(r'(\d+)')
#     search = p.search(s)
#     if search:
#         return int(search.groups()[0])
#     else:
#         return ret
#
#
# def add_actions(menu, key, fpath):
#     action = QAction(key, mw)
#     action.triggered.connect(lambda: open_file(fpath))
#     menu.addAction(action)
#
# menus = {}
#
# def create_menu():
#     main = True
#     for root, dirs, files in os.walk(path):
#         if root in menus.keys():
#             root_menu = menus[root]
#         else:
#             root_menu = QMenu(root.split("\\")[-1], mw)
#             current_menu.addMenu(root_menu)
#             if main:
#                 root_menu.setIcon(QIcon(os.path.join(os.path.dirname(__file__), "inventory_2.png")))
#                 main = False
#             menus[root] = root_menu
#
#         dirs = sorted(dirs, key=lambda s: extract_num(s))
#         for folder in dirs:
#             dir_menu = QMenu(folder, mw)
#             menus[f"{root}\\{folder}"] = dir_menu
#             root_menu.addMenu(dir_menu)
#             if menu_scrollable:
#                 dir_menu.setStyleSheet("QMenu { menu-scrollable: 1 !important;}")
#
#         files2 = []
#         for file in files:
#             file = file \
#                 .replace("_טו", "_יה") \
#                 .replace("_טז", "_יו") \
#                 .replace("_קטו", "_קיה") \
#                 .replace("_קטז", "_קיו") \
#                 .replace("כל המסכת", "אאכל המסכת") \
#                 .replace("פרק", "אאפרק")
#             files2.append(file)
#         files2 = sorted(files2)
#         for file in files2:
#             if file[-5:] == ".apkg":
#                 file = file \
#                     .replace("_יה", "_טו") \
#                     .replace("_יו", "_טז") \
#                     .replace("_קיה", "_קטו") \
#                     .replace("_קיו", "_קטז") \
#                     .replace("אאכל המסכת", "כל המסכת") \
#                     .replace("אאפרק", "פרק")
#                 name = os.path.join(root, file)
#                 add_actions(root_menu, file[:-5], name)
#                 if gc("daf_on") and last_day_imported != str(date.today()):
#                     for rab in rab_name:
#                         if rab in name and mesekhta in name and "_" + page in name:
#                             today_pages.append(name)


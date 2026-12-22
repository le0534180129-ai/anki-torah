import datetime
import re
from typing import Optional, Sequence, List, Union, cast
from datetime import datetime, timedelta

import aqt
from anki.hooks import wrap

from .pyluach.dates import GregorianDate

# def is_date(s, ret=0):
#     print(s)
#     p = re.compile(r'/(\d{4})-(\d{2})-(\d{2})/g')
#     search = p.search(s)
#     if search:
#         return True
#     else:
#         return False

def is_date(date_text: str):
        try:
            # datetime.datetime.strptime(date_text, '%Y-%m-%d')
            datetime.strptime(date_text, '%Y-%m-%d')
            return True
        except ValueError:
            return False

def change_dates_to_heb(str) -> str:
    new_str = ''
    temp_str = ''
    i = 0
    while i < len(str) - 10:
        if is_date(str[i:i + 10]):
            new_str += temp_str + GregorianDate(int(str[i:i + 4]), int(str[i + 5:i + 7]),
                                                int(str[i + 8:i + 10])).to_heb().hebrew_date_string()
            temp_str = ''
            i += 10
        else:
            temp_str += str[i]
            i += 1
    # showInfo(new_str + temp_str + str[-10:])
    return new_str + temp_str + str[-10:]

def convert_table_to_heb(a):
        if a is None:
            return
        elif is_date(a):
            b = a.split("-")
            return GregorianDate(int(b[0]), int(b[1]), int(b[2])).to_heb().hebrew_date_string()
        elif is_date(a[1:-1]):
            b = a[1:-1].split("-")
            return "(" + GregorianDate(int(b[0]), int(b[1]), int(b[2])).to_heb().hebrew_date_string() + ")"
        else:
            return a


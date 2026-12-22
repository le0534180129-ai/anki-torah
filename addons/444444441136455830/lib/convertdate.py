from .pyluach.dates import GregorianDate
import datetime


def is_date(date_text):
    try:
        datetime.datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def change_dates_to_heb(str):
    new_str = ''
    temp_str = ''
    i = 0
    while i < len(str) - 10:
        if is_date(str[i:i + 10]):
            # print(str[i:i + 10])
            new_str += temp_str + GregorianDate(int(str[i:i + 4]), int(str[i + 5:i + 7]),
                                                int(str[i + 8:i + 10])).to_heb().hebrew_date_string()
            temp_str = ''
            # print(new_str)
            i += 10
        else:
            temp_str += str[i]
            i += 1
    return new_str + temp_str + str[-10:]
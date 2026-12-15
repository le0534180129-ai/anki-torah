from datetime import date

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

mesekhtot = {
    "ברכות": 63,
    "שבת": 156,
    "עירובין": 104,
    "פסחים": 120,
    "שקלים": 21,
    "יומא": 87,
    "סוכה": 55,
    "ביצה": 39,
    "ראש השנה": 34,
    "תענית": 30,
    "מגילה": 31,
    "מועד קטן": 28,
    "חגיגה": 26,
    "יבמות": 121,
    "כתובות": 111,
    "נדרים": 90,
    "נזיר": 65,
    "סוטה": 48,
    "גיטין": 89,
    "קידושין": 81,
    "בבא בבא": 118,
    "בבא מציעא": 118,
    "בבא בתרא": 175,
    "סנהדרין": 112,
    "מכות": 23,
    "שבועות": 48,
    "עבודה זרה": 75,
    "הוריות": 13,
    "זבחים": 119,
    "מנחות": 109,
    "חולין": 141,
    "בכורות": 60,
    "ערכין": 33,
    "תמורה": 33,
    "כריתות": 27,
    "מעילה": 21,
    "מדות": 3,
    "קינים": 4,
    "תמיד": 8,
    "נדה": 71
}

def _stringify_gematria(letters):
    """Insert geresh or gershayim symbols into gematria."""
    length = len(letters)
    if length > 1:
        # return '{}״{}'.format(letters[:-1], letters[-1])
        return '{}{}'.format(letters[:-1], letters[-1])
    if length == 1:
        # return '{}׳'.format(letters)
        return '{}'.format(letters)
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


def today_daf():
    first_cycle, cur = date(1923, 9, 23), date.today()
    days_since = cur - first_cycle
    days_since = days_since.days
    total_dapim = sum(mesekhtot.values())
    dapim_in_current_cycle = days_since % total_dapim + 63
    # print(dapim_in_current_cycle)
    for mesekhta, pages in mesekhtot.items():
        if dapim_in_current_cycle < pages:
            return (mesekhta, _num_to_str(dapim_in_current_cycle + 1, False))
            # break
        dapim_in_current_cycle = dapim_in_current_cycle - pages

        #dapim_in_current_cycle = dapim_in_current_cycle - pages

# today_daf()

#print(sum(mesekhtot.values()))
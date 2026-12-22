from aqt.utils import *

import datetime
from enum import Enum
from typing import (
    TYPE_CHECKING,
    Dict,
    List,
    Literal,
    NamedTuple,
    Optional,
    Sequence,
    Tuple, Union,
)

from anki.utils import ids2str
from anki.errors import NotFoundError
from aqt import mw
from aqt.utils import showText, askUser, getText

if TYPE_CHECKING:
    from anki.collection import Collection
    from anki.dbproxy import DBProxy

from .errors import CollectionError
from .libaddon.anki.configmanager import ConfigManager
from .libaddon.debug import isDebuggingOn, logger
from .times import daystart_epoch
from .types import DeckId

# limit max forecast to 200 years to protect against invalid due dates
MAX_FORECAST_DAYS = 73000

class ActivityType(Enum):
    reviews = 0


class StatsType(Enum):
    streak = 0
    percentage = 1
    cards = 2


class StatsEntry(NamedTuple):
    value: int
    type: StatsType = StatsType.streak


class StatsEntryStreak(StatsEntry):
    value: int
    type: StatsType = StatsType.streak


class StatsEntryPercentage(StatsEntry):
    value: int
    type: StatsType = StatsType.percentage


class StatsEntryCards(StatsEntry):
    value: int
    type: StatsType = StatsType.cards


class StatsReport(NamedTuple):
    streak_max: StatsEntryStreak
    streak_cur: StatsEntryStreak
    pct_days_active: StatsEntryPercentage
    activity_daily_avg: StatsEntryCards


class ActivityReport(NamedTuple):
    activity: Dict[int, list[Union[int, float]]]
    start: Optional[int]
    stop: Optional[int]
    today: int
    offset: int
    stats: StatsReport


class ActivityReporter:
    def __init__(self, col: "Collection", config: ConfigManager):
        self._col: "Collection"
        self._db: "DBProxy"

        self._config: ConfigManager = config
        self.set_collection(col)
        self._today = daystart_epoch(self._db, "now", is_timestamp=False, offset=self._offset)
    # Public API
    #########################################################################

    def get_report(
            self,
            limhist: Optional[int] = None,
            limfcst: Optional[int] = None,
            activity_type: ActivityType = ActivityType.reviews,
            current_deck_only: bool = False,
    ) -> Optional[ActivityReport]:
        self._today = daystart_epoch(self._db, "now", is_timestamp=False, offset=self._offset)

        history_start, forecast_stop = self._get_time_limits(limhist, limfcst)

        if activity_type == ActivityType.reviews:
            activity_report = self._cards_done(
                start=history_start,
                current_deck_only=current_deck_only,
            )
        else:
            raise NotImplementedError(
                "activity type {} not implemented".format(activity_type)
            )

        return activity_report

    def set_collection(self, col: "Collection"):
        # NOTE: Binding the collection is dangerous if we ever persist ActivityReporter
        # across profile reloads, so allow outside callers to update the collection
        # if necessary

        if not col or not col.db:
            raise CollectionError("Anki collection and/or database is not ready")

        self._col = col
        self._db = col.db

    # Activity calculations
    #########################################################################

    # Collection properties
    #########################################################################

    @property
    def _sched_ver(self) -> Literal[1, 2, 3]:
        try:
            if self._col.v3_scheduler():
                return 3
        except AttributeError:
            pass
        try:
            return self._col.sched_ver()
        except AttributeError:
            return self._col.schedVer()

    @property
    def _offset(self) -> int:
        """
        Return daily scheduling cutoff time in hours
        """
        if self._sched_ver >= 2:
            rollover = self._col.conf.get("rollover", 4)
            return rollover

        start_date = datetime.datetime.fromtimestamp(self._col.crt)
        return start_date.hour

    # @property
    # def _t_oday(self) -> int:
    #     """
    #     Return unix epoch timestamp in seconds for today (00:00 UTC)
    #     """
    #     # return daystart_epoch(self._db, "now", is_timestamp=False, offset=self._offset)
    #     return 0

    # Time limits
    #########################################################################

    def _get_time_limits(
            self, limhist: Optional[int] = None, limfcst: Optional[int] = None
    ) -> Tuple[Optional[int], Optional[int]]:

        conf = self._config["synced"]

        history_start: Optional[int]
        forecast_stop: Optional[int]

        if limhist is not None:
            history_start = self._days_from_today(-limhist)
        else:
            history_start = self._get_conf_history_limit(
                conf["limhist"], conf["limdate"]
            )

        if limfcst is not None:
            forecast_stop = self._days_from_today(limfcst)
        else:
            forecast_stop = self._get_conf_forecast_limit(conf["limfcst"])

        return (history_start, forecast_stop)

    def _get_conf_history_limit(
            self, limit_days: Optional[int], limit_date: Optional[int]
    ) -> Optional[int]:

        if limit_days is None and limit_date is None:
            return None

        if limit_days:
            limit_days_date = self._days_from_today(-limit_days)
        else:
            limit_days_date = 0

        limit_date = daystart_epoch(self._db, str(limit_date)) if limit_date else None

        # be defensive as col.crt can transiently be None (e.g. when importing colpkgs)
        creation_time = getattr(self._col, "crt", None)

        if (
                not limit_date
                or not creation_time
                or limit_date == daystart_epoch(self._db, creation_time)
        ):
            # ignore zero value or default value
            limit_date = 0
        else:
            limit_date = limit_date

        # choose most restricting limit
        return max(limit_days_date, limit_date) or None

    def _get_conf_forecast_limit(self, limit_days: int) -> int:
        limit_days = limit_days or MAX_FORECAST_DAYS
        return self._days_from_today(limit_days)

    def _days_from_today(self, days: int) -> int:
        return self._today + 86400 * days

    # Deck limits
    #########################################################################

    def _valid_decks(self, excluded: List[DeckId]) -> List[DeckId]:
        deck_manager = self._col.decks
        all_excluded = []

        for did in excluded:
            try:
                children = [d[1] for d in deck_manager.children(did)]
            except NotFoundError:  # 2.1.28+
                continue
            all_excluded.extend(children)

        all_excluded.extend(excluded)

        return [d["id"] for d in self._col.decks.all() if d["id"] not in all_excluded]

    # def _did_limit(self, current_deck_only: bool) -> str:
    #     excluded_dids: List[DeckId] = self._config["synced"]["limdecks"]
    #     if not current_deck_only:
    #         if excluded_dids:
    #             dids = self._valid_decks(excluded_dids)
    #         else:
    #             dids = [d["id"] for d in self._col.decks.all()]
    #     else:
    #         dids = self.__get_active_deck_ids()
    #     return ids2str(dids)

    def _revlog_limit(self, current_deck_only: bool) -> str:
        if not current_deck_only:
                return ""
        dids = self.__get_active_deck_ids()
        return "where cid IN (SELECT id FROM cards WHERE did IN %s)" % ids2str(dids)

    def __get_active_deck_ids(self) -> List["DeckId"]:
        deck_manager = self._col.decks
        try:
            selected_deck = deck_manager.get_current_id()
        except AttributeError:
            selected_deck = deck_manager.selected()
        active_deck_ids = deck_manager.deck_and_child_ids(selected_deck)
        return active_deck_ids

    # Other settings affecting included revlog entries
    #########################################################################

    @property
    def _ignore_rescheduled_entries(self) -> bool:
        return self._config["synced"]["limresched"]

    # Database queries for user activity
    #########################################################################

    def _cards_done(
            self,
            start: Optional[int] = None,
            current_deck_only: bool = False,
            # ) -> List[Sequence[int]]:
    ) -> ActivityReport or None:

        last_cid: int = 0  # הכרטיס הקודם שנבדק בלולאה
        last_rid: int = 0  # תאריך החזרה הקודמת בלולאה
        last_next_sch: int = 0  # תאריך היעד שנקבע ע"י החזרה הקודמת בלולאה

        streak_max: int = 0  # רצף מקסימלי
        current: int = 0  # רצף נוכחי
        total_days: int = 0
        days_before_today: int = -1  # -1 כדי לחסוך בדיקה נפרדת האם הכרטיס רק קטן מהיום
        days_learned: int = 0
        total_learned_cards: int = 0
        # idx: int = 0
        # next_timestamp: Optional[int]
        today = self._today

        #חישוב פערי זמן בין dst שלפיו מחושבים הזמנים +פער שעון מקומי + פער של הזמן שבו התאריך בתוכנה מתחלף
        import datetime
        import time

        startI = time.process_time()
        current_time = datetime.datetime.now()
        gmt_time = datetime.datetime.utcnow()
        time_difference = current_time - gmt_time
        hours_difference = time_difference.seconds // 3600
        tz = hours_difference
        offset = (self._offset - tz) * 3600

        # todo:
        #  ליצור משתנה שמעודכן בהפעלת התוכנה ושממנו ואילך נשאבים כל הנתונים במקום כל פעם של שינוי מסך לטעון הכל מהdb צריך לשים לב לדאוג גם לתרחיש של חפיסה בודדת במשתנה הזה
        #  לטפל במקרה של כרטיס שתוזמן פעמיים לאותו יום
        #  בשעון קיץ גם ימי החורף מוצגים לפי שעון קיץ ולהיפך
        #  בחלק ה - האם יותר חסכוני ליצור משתנה לכל ערך במילון בזמן הלולאה פעולת עליו או שכל פעם מחדש יגש למילון?



        #  חלק א - חישוב תחילת וסוף התאריכים הרלוונטיים לחזרה
        sql = f"""select min(substr(id,1,10)) from revlog {self._revlog_limit(current_deck_only)}"""
        start = self._db.first(sql)[0]

        sql = f"""select substr(max(id + (case when ivl < 0 then 0 else ivl * 86400000 end)),1,10) from revlog {self._revlog_limit(current_deck_only)};"""
        end = self._db.first(sql)[0]

        # משתמש חדש
        if start is None:
            return

        start = int(start)
        # המקסימום- כדי לפתור מקרה שבו התאריך המאוחר ביותר המיועד לחזרה נמוך יותר מהיום
        end = max(int(end), today)
        # חישוב תחילת היום בזמן אפוק
        start_day_epoch = start - start % 86400
        end_day_epoch = end - end % 86400
        #print(f"start_day_epoch {start_day_epoch}")
        #print(f"end_day_epoch {end_day_epoch}")

        # חישוב חזרות FSRS או תזמון ידני מסיבי לניטרול החישוב שלהם כחזרות
        fsrs_cmd = f"select * from revlog {self._revlog_limit(current_deck_only)} order by id"
        fsrs_res = self._db.all(fsrs_cmd)

        fsrs_scheds:set = set()
        last_fsrs_rid = 0
        for fsrs_sch in fsrs_res:
            _rid: int = fsrs_sch[0]  # זמן אפוק של החזרה
            _cid: int = fsrs_sch[1]  # מספר כרטיס
            # _usn: int = fsrs_sch[2]#update sequence number: for finding diffs when syncing.
            _ease: int = fsrs_sch[3]#-- which button you pushed to score your recall.     1(wrong), 2(hard), 3(ok), 4(easy)    -- learn/relearn:   1(wrong), 2(ok), 3(easy)
            _ivl: int = fsrs_sch[4]  # מרווח עד לתזמון הבא. מספר חיובי ימים. שלילי שניות.
            _lastivl: int = fsrs_sch[5]  # מרווח מתוכנן מהפעם הקודמת יתכן שיהיה שונה מהבפועל עקב איחור במענה
            _factor: int = fsrs_sch[6]# אחוז קלות
            _time: int = fsrs_sch[7]  # משך מענה על השאלה
            _type: int = fsrs_sch[8]  # 0=learn, 1=review, 2=relearn, 3=cram, 4=תזמון ידני סוג חזרה

            if _type==4:#
                # print("_rid",_rid)
                if _rid - last_fsrs_rid < 20:
                    fsrs_scheds.add(_rid)
                    fsrs_scheds.add(last_fsrs_rid)
                last_fsrs_rid =_rid
                # print("_time",_time) בתזמון ידני תמיד הוא אפס
                # print("_ease", _ease) בתזמון ידני תמיד הוא אפס
            # משנה את התאריכים כך שיתאימו לפער של התוכנה + אזור הזמן ומקצץ את המספר רק לעשר ספרות שמספיק כדי לחשב יום



        #  חלק ב - שליפות מהdb
        #  כל נתוני החזרות
        cmd = f"select * from revlog {self._revlog_limit(current_deck_only)} order by cid, id"
        res = self._db.all(cmd)

        #  כל הכרטיסים הפעילים

        active_cards = {x[0] for x in self._db.all("select id from cards where queue != -1")}


        # לדיבאג
        days_log = {}
        mw.days_log = days_log
        cids___ = []
        mw.cids___ = lambda: print(len(cids___))
        # עד כאן לדיבאג

        # חלק ג - יצירת לוח שנה
        review_dates_log = {}
        for dayepoch in range(start_day_epoch, end_day_epoch + 86400 + 86400, 86400):
            review_dates_log[dayepoch] = {"sch": 0, "new": 0, "ans": 0, "precent": 0, "cards": 0}

            # דיבאג
            # days_log[datetime.date.fromtimestamp(dayepoch + offset)] = [dayepoch, dayepoch + 86400]
            days_log[(dayepoch)] = [dayepoch, dayepoch + 86400]
        # showText(str(review_dates_log))

        # חלק ד- שקלול כל חזרה בפני עצמה והשמתה בתאריכים
        for review in res:
            _rid: int = review[0]  # זמן אפוק של החזרה
            _cid: int = review[1]  # מספר כרטיס
            # _usn: int = review[2]#update sequence number: for finding diffs when syncing.
            # _ease: int = review[3]#-- which button you pushed to score your recall.    -- review:  1(wrong), 2(hard), 3(ok), 4(easy)    -- learn/relearn:   1(wrong), 2(ok), 3(easy)
            _ivl: int = review[4] # מרווח עד לתזמון הבא. מספר חיובי ימים. שלילי שניות.
            _lastivl: int = review[5]  # מרווח מתוכנן מהפעם הקודמת יתכן שיהיה שונה מהבפועל עקב איחור במענה
            # _factor: int = review[6]# אחוז קלות
            _time: int = review[7]# משך מענה על השאלה
            _type: int = review[8]  # 0=learn, 1=review, 2=relearn, 3=cram, 4=תזמון ידני סוג חזרה
            # משנה את התאריכים כך שיתאימו לפער של התוכנה + אזור הזמן ומקצץ את המספר רק לעשר ספרות שמספיק כדי לחשב יום
            cutted_rid = int(str(_rid)[:10]) - offset
            day = cutted_rid - cutted_rid % 86400

            # טיפול בשכחת כרטיס שנרשמת בdb גם כן בתור חזרה.
            if _type == 4 and _ivl == 0:
                # לולאה להוסיף את הימים שבין תאריך היעד האחרון של הכרטיס הזה עד לתאריך שבו הוא סומן כנשכח
                if last_next_sch > 0:
                    if last_cid == _cid:
                        # התנאי הבא לפתור מצב שכרטיס נענה בחפיסה מסוננת לפני תאריך היעד הבא שלו
                        # יכול לשמש גם כדי לגלות הבדל בין מסונן סתם למסונן שתאריך היעד שלו הגיע ולפי"ז לעדכן את ans
                        # if last_next_sch < day:
                            for dayepoch in range(last_next_sch, day + 86400, 86400):
                                review_dates_log[dayepoch]["sch"] += 1
                        # else:
                        #     review_dates_log[day]["ans"] = 1

                    else:
                        for dayepoch in range(last_next_sch, today + 86400, 86400):
                            review_dates_log[dayepoch]["sch"] += 1

                    last_rid = 0
                    last_cid = _cid
                    last_next_sch = 0
                    #todo:  להוסיף בכל מקום של הוספתת תזמון תנאי ללא הוספת מאופסים כמו בשורה הבאה
                    #             if last_cid != _cid or (last_rid != day and last_rid != 0):
                    continue

            # בדיקה האם זאת חזרה ראשונית או חזרה רגילה והוספה לתאריך כשאלה שנענתה
            if last_cid != _cid:  # _lastivl == -60:  #
                try:
                    if _rid not in fsrs_scheds:  # דילוג על תזמון ידני מסיבי או תזמון של FSRS
                        review_dates_log[day]["new"] += 1
                        # הוספה לכמות הכרטיסים הכוללת שנענתה
                        review_dates_log[day]["cards"] += 1
                except:...

                # החזרה הקודמת בלולאה:
                # מסמן כל יום מאז תאריך היעד של החזרה הקודמת עד להיום כימים שבהם תוזמן כרטיס אם תאריך היעד שלו כבר הגיע לפני היום.
                # במידה וכבר עברנו לכרטיס אחר והכרטיס הנוכחי עדיין פעיל יש לרשום
                # את כל הימים מתאריך התזמון שלו עד היום שבהם בעצם הוא לא נענה ככרטיס מתוזמן
                # זה מסתמך על כך שהsql מסודר לפי כרטיסים ואח"כ לפי תאריכי החזרות
                if last_next_sch > 0 and last_cid in active_cards:
                    for dayepoch in range(last_next_sch, today + 86400, 86400):
                        review_dates_log[dayepoch]["sch"] += 1

            else: #המשך סדר החזרות של אותו הכרטיס
                try:
                    if _rid not in fsrs_scheds: # דילוג על תזמון ידני מסיבי או תזמון של FSRS
                        # continue
                        review_dates_log[day]["ans"] += 1
                except:...
                # אם זאת לא חזרה ראשונה הכרטיס מתוזמן להיום בכל מקרה חוץ ממקרה של חפיסה מסוננת שלא טופל עדיין
                # review_dates_log[day]["sch"] += 1
                # מוסיף לכמות הכרטיסים לכל יום ומתחשב במקרה שכרטיס נענה פעמיים באותו יום
                if last_rid != day:
                    try:
                        if _rid not in fsrs_scheds:  # דילוג על תזמון ידני מסיבי או תזמון של FSRS
                            review_dates_log[day]["cards"] += 1
                    except Exception as e:
                                print(f"heatmap_error_471")
                                print(e)
                                # החזרה הקודמת בלולאה:
                # מסמן כל יום מאז תאריך היעד של החזרה הקודמת עד ליום המענה בפועל כימים שבהם תוזמן כרטיס.
                if last_next_sch > 0:
                    # fixme: רישום של עוד כרטיס מתוזמן לכל אחד מהימים שבין תאריך היעד לתאריך שבו נענה יתכן מצב שכרטיס
                    #  יתוזמן פעמיים לאותו יום צריך לחשוב מה לעשות עם זה
                    # בדיקה לכרטיס מחוק שבגללה יחושב כמתוזמן רק עד לתאריך החזרה האחרון שלו
                    if _cid in active_cards:
                        for dayepoch in range(last_next_sch, day + 86400, 86400):
                            try:
                                review_dates_log[dayepoch]["sch"] += 1
                            except Exception as e:
                                print(f"heatmap_error_482")
                                print(e)

            # חישוב לתחזית העתידית לאחר היום הנוכחי
            # אם מתוזמן עוד פעם לאותו יום שזה אומר מספר
            # עם מינוס שאז מתוזמן לשניות קדימה נחשב לאפס
            next_sch = day + _ivl * 86400 if _ivl > 0 else day

            # יש החרגה לכרטיס חדש בסוגריים נשמר למקרה שנרצה להתייחס לאיפוס כרטיס. כרגע לא בשימוש
            # next_sch = day + _ivl * 86400 if not (_type == 0 and _lastivl == -60) else day

            #  התחזית שלאחר היום  הנוכחי (לא יום החזרה) מסומנת במינוס כדי לאפשר לקוד הjs להבדיל בין עבר לעתיד
            if next_sch > today:
                review_dates_log[next_sch]["sch"] -= 1

            last_rid = day
            last_cid = _cid
            last_next_sch = next_sch

        # : חישוב בין התאריכים של החזרה האחרונה במילון עד להיום מכיון שאין אחריה עוד חזרה כדי לחשב אותה בלולאה
        if last_next_sch < today and last_rid > 0 and _cid in active_cards and not (_type == 4 and _ivl == 0):
            for dayepoch in range(last_next_sch, today + 86400, 86400):
                try:
                    review_dates_log[dayepoch]["sch"] += 1
                except:...


        # חלק ה- שקלול התאריכים
        # כולל גם שקלול ממוצע של כל יום וכן ממוצע של כל הימים עבור הסרגל שמתחת ללוח שנה

        # שומר את התחשיב של היום לאחרי הלולאה כיון שיש הבדל אם כבר נענו היום או שעוד לא.
        try:
            todays_revlog = review_dates_log[self._today]
        except:
            todays_revlog = {}

        for key, val in review_dates_log.items():
            def safe_division(n, d):
                """חלוקה בטוחה באפס"""
                return n / d if d else 0
            # current_day = review_dates_log[key]
            total_days += 1


            # חישוב סטטיסטיקות לסרגל שמתחת ללוח שנה וחישוב האחוזי מענה לכל יום
            if key <= self._today:  # תאריכים שעברו או היום
                # התנאי הבא נועד לפתור באג שלפעמים התוכנה מתזמנת כרטיסים להופיע לפני התאריך שאליו הם תוזמנו בפועל כך שנוצר מצב של יותר מ100% מענה
                if (precent := round(safe_division(100 * review_dates_log[key]["ans"], review_dates_log[key]["sch"]), 1)) <= 100:
                    review_dates_log[key]["precent"] = precent
                else:
                    review_dates_log[key]["precent"] = 100
                if (review_dates_log[key]["ans"] > 0 or review_dates_log[key]["new"] > 0):
                    current += 1
                    days_before_today += 1  # לא מפריע שגם שוה להיום נספר מכיון שמתחיל ב-1
                    days_learned += 1
                    total_learned_cards += review_dates_log[key]["ans"]
                    total_learned_cards += review_dates_log[key]["new"]
                    # מעדכן את הרצף המקסימלי
                    if current > streak_max:
                        streak_max = current
                else:  # יום שלא היתה בו חזרה מתאפס הרצף הנוכחי
                    current = 0
                # ממיר את הערכים של היום הספציפי ממילון לרשימה
                review_dates_log[key] = tuple(review_dates_log[key].values())
            else:  # תאריכים עתידיים
                log_sch_val = review_dates_log[key]["sch"]
                log_sch_val = log_sch_val if log_sch_val < 0 else None
                review_dates_log[key] = (log_sch_val,
                                                 None,
                                                 None,
                                                 log_sch_val,
                                                 None)

        if todays_revlog.get("ans") == 0:
            log_sch_val = -todays_revlog["sch"]
            _val = log_sch_val if log_sch_val < 0 else None
            review_dates_log[self._today] = (_val,
                                             None,
                                             None,
                                             _val,
                                             None)

                # Stats: average count on days with activity
        avg_cur = int(round(max(total_learned_cards, 0) / max(days_learned, 1)))

        # Stats: percentage of days with activity
        #
        # NOTE: days_total is based on first recorded revlog entry, i.e. it is
        # not the grand total of days since collection creation date / whatever
        # history limits the user might have set. This value seems more
        # desirable and motivating than the raw percentage of days learned
        # in the date inclusion period.

        days_total = (today - start_day_epoch) / 86400 + 1

        if days_total == 1:
            pdays = 100  # review history only extends to yesterday
        else:
            pdays = int(round(max(days_learned, 1) / max(days_total, 1) * 100))

        endI = time.process_time()
        delta = endI - startI
        #print(str(delta))
        return ActivityReport(
            activity=review_dates_log,
            start=start_day_epoch * 1000 if start_day_epoch else None,
            stop=end_day_epoch * 1000 if end_day_epoch else None,
            today=(today * 1000),
            offset=self._offset,
            stats=StatsReport(
                streak_max=StatsEntryStreak(value=streak_max),
                streak_cur=StatsEntryStreak(value=current),
                pct_days_active=StatsEntryPercentage(value=pdays),
                activity_daily_avg=StatsEntryCards(value=avg_cur),
            ),
        )

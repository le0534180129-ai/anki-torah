import os.path
from typing import NamedTuple, Iterable

from anki.collection import Collection, ImportCsvRequest, CsvMetadata
from anki.import_export_pb2 import ImportResponse
from anki.notes import Note
from anki.utils import join_fields
from anki.utils import tmpdir
from aqt import mw
from aqt.progress import ProgressManager
from aqt.qt import *
from aqt.utils import showText
from .prakim_and_simanim import get_perek_or_siman, SUBJECT_TYPES
from .errlog import log_error

def _py7zr():
    """Import py7zr (and its heavy dependencies) only when the archive is actually used,
    instead of on every Anki startup."""
    vendor = os.path.join(os.path.dirname(__file__), "vendor")
    if vendor not in sys.path:
        sys.path.append(vendor)
    import py7zr
    return py7zr


addon_path = os.path.dirname(os.path.realpath(__file__))
path = addon_path + "\\מאגר השאלות"


def _report_progress(label: str, value: int = 0, max_value: int = 0) -> None:
    """Safe to call from the background thread."""
    mw.taskman.run_on_main(lambda: mw.progress.update(label=label, value=value, max=max_value))


def importFromFolder(files: list,
                     _col: Collection = None,
                     col_path: str = "",
                     daf: bool = False,
                     allow_dupes: int = 2,
                     matchscope: int = 0,
                     progress: ProgressManager = None,
                     separte_by_prakim: bool = False
                     ):
    """Import repo files in a background thread (the UI no longer freezes), with a progress
    bar, and refresh the main window once at the end instead of after every file."""
    from aqt.operations import QueryOp

    def op(_unused_col):
        return _import_work(files, _col, daf, allow_dupes, matchscope, separte_by_prakim)

    def on_success(result):
        log, found_notes = result
        _show_result(_col, col_path, allow_dupes, log, found_notes)

    QueryOp(parent=mw, op=op, success=on_success).with_progress("מחלץ קבצים ממאגר השאלות...").run_in_background()


def _import_work(files, _col, daf, allow_dupes, matchscope, separte_by_prakim):
    path_to_extract = tmpdir() + "\\" + f"temp_extracted_files"
    repo_media_dit_path = tmpdir() + "\\temp_extracted_repo_media_files"
    with _py7zr().SevenZipFile(f"{addon_path}\\מאגר השאלות.7z", 'r') as archive:
        selective_files = [f.replace("\\", "/") for f in files]
        archive.extract(path=path_to_extract, targets=selective_files)
    log = ""
    # new = 0
    # updated = 0
    # duplicate = 0
    # conflicting = 0
    # first_field_match = 0
    # missing_notetype = 0
    # empty_first_field = 0
    found_notes = 0
    ids_log = []
    for file_num, file_path in enumerate(files):
        _report_progress(f"מייבא קובץ {file_num + 1} מתוך {len(files)}", file_num, len(files))
        if file_path.lower().endswith(".txt"):
            file_name = file_path.split("\\")[-1]
            sub_deck_name: str = file_path.split("\\")[-3]
            deckName: str = file_path
            if sub_deck_name.endswith("$"):
                deckName = deckName.replace(sub_deck_name, sub_deck_name[:-1])
            deckName = deckName.replace(f"{path}\\", "").replace(file_name, "").replace("\\", "::")[0:-2]
            if daf:
                deckName = deckName.replace("שס::", "הדף היומי::")
            if "הדף היומי::" in deckName:  # תוספת החפיסת "מאגר שאלות חוץ מחפיסת הדף היומי
                deckName = deckName.replace("מאגר השאלות::", "", 1)
            without_prakim = deckName.split("::")
            perek, subject_type = get_perek_or_siman(without_prakim, file_path)
            if separte_by_prakim:
                if perek != "":
                    without_prakim.append(f"{perek}")
            if subject_type in (SUBJECT_TYPES.SHUA, SUBJECT_TYPES.MISHNAB):
                siman_deck = file_name.replace('_',' ').replace('סימן ','').replace('.txt','').split(" ")[0]
                without_prakim.append(f"{siman_deck}")
            deckName = "::".join(without_prakim)
            # showText(deckName)
            did = _col.decks.id(deckName.replace("%", " "))
            _col.decks.save(_col.decks.get(did))

            file_log: ImportResponse = import_csv_to_col(path_to_extract + "\\" + file_path, _col, did, allow_dupes,
                                                         matchscope)
            try:
                # global dupe_resolution
                file_log.ClearField("changes")

                ids_containers = [file_log.log.new,
                                  file_log.log.updated,
                                  file_log.log.duplicate,
                                  file_log.log.conflicting,
                                  file_log.log.first_field_match,
                                  file_log.log.empty_first_field]
                # dupe_resolution = file_log.log.dupe_resolution
                # found_notes +=len(file_log.log.new)
                # updated +=len(file_log.log.updated)
                # duplicate +=len(file_log.log.duplicate)
                # conflicting +=len(file_log.log.conflicting)
                # first_field_match +=len(file_log.log.first_field_match)
                # empty_first_field +=len(file_log.log.empty_first_field)
                # missing_notetype +=len(file_log.log.missing_notetype)
                found_notes +=file_log.log.found_notes
                file_log.log.ClearField("dupe_resolution")
                file_log.log.ClearField("found_notes")

                for container in ids_containers:
                    for _id in container:
                        ids_log.append(_id.id.nid)
            except Exception:
                log_error(f"reading import log of {file_path}")
            if _col == mw.col:
                # str_log =str(file_log.log.missing_notetype)
                # log += str(str_log)#[:str_log.find("dupe_resolution")]
                log += str(file_log)#[:str_log.find("dupe_resolution")]

    # החלפת שדה התשובה והתגים בסוג כרטיס ankidaf
    #  טקסט משובש אם מייבאים משדה התגיות ועושים join מובא בשורה הבאה וזה של מסכת שבת
    # and be been Bnei Bnot by children. Family generously great grow has in increase marry May merit Meseches of Shabbos sponsored the their they to Torah Torah, world. Yale מאגר
    # for note_id in ids_log:
    #     if note_id == 0:
    #         continue
    #     _note = _col.get_note(note_id)
    # if _note.note_type()["name"] == "AnkiDaf":
    #     tags_field = _note.tags
    #     fields = _note.fields
    #     Sponsorship_field_index =_note._field_index("Sponsorship")
    #     sponsor_field = _note.fields[Sponsorship_field_index]
    #     spnsr_txt = "Meseches Shabbos has been generously sponsored by the Yale Family in the merit of their children. May they grow to be great in Torah, marry Bnei and Bnot Torah, and increase Torah in the world."
    #     fields[Sponsorship_field_index] = spnsr_txt if len(tags_field) > 0 else ""
    #     _note.fields = fields
    #     _note.tags = sponsor_field.split(" ")
    #     _col.update_note(_note)

    # הוספת מדיה חסרה
    missing_files = []
    for note_id in ids_log:
        if note_id == 0:
            continue
        missing_files.extend(files_in_note(_col.get_note(note_id)))
    files_path_in_zip = []
    for f in missing_files:
        f_path = "מאגר השאלות/media/" + f.name
        if f_path not in files_path_in_zip:
            files_path_in_zip.append(f_path)
    if files_path_in_zip:  # opening the solid archive again is slow; skip it when no media is missing
        _report_progress("מחלץ קבצי מדיה...")
        with _py7zr().SevenZipFile(f"{addon_path}\\מאגר השאלות.7z", 'r') as archive:
            archive.extract(path=repo_media_dit_path, targets=files_path_in_zip)
    for mis_f in missing_files:
        try:
            _col.media.add_file(repo_media_dit_path + "\\מאגר השאלות\\media\\" + mis_f.name)
        except Exception:
            log_error(f"media file {mis_f.name} not found in the repo archive")
    return log, found_notes


def _show_result(_col, col_path, allow_dupes, log, found_notes):
    """Runs on the main thread after the background import finished."""
    if _col == mw.col:
        mw.reset()  # once, instead of after every imported file
        dupe_resolution = f"במקרה של כרטיס קיים: {'שכפל' if allow_dupes == 2 else 'אל תייבא'}\n"
        # new = f"נוספו :{new}\n" if new != 0 else ""
        # updated = f"התעדכנו :{updated}\n" if updated != 0 else ""
        # duplicate = f"שוכפלו :{duplicate}\n" if duplicate != 0 else ""
        # conflicting = f"רשומות מתנגשות :{conflicting}\n" if conflicting != 0 else ""
        # first_field_match = f"רשומות שכבר קיימות :{first_field_match}\n" if first_field_match != 0 else ""
        # missing_notetype = f"סוג רשומה חסר :{missing_notetype}\n" if missing_notetype != 0 else ""
        # empty_first_field = f"שדה ראשון ריק :{empty_first_field}\n" if empty_first_field != 0 else ""
        found_notes = f'סה"כ רשומות נמצאו:{found_notes}\n' if found_notes != 0 else ""
        # showText(f"""הושלם בהצלחה!
# {new}{updated}{duplicate}{conflicting}{first_field_match}{missing_notetype}{empty_first_field}{dupe_resolution}{found_notes}
        showText(f"""הושלם בהצלחה!
{dupe_resolution}{found_notes}
{log}""".replace("first_field_match {", "כפול - קיים כבר במאגר :")
                 .replace("  }\n", "")
                 .replace("\n    fields:", ",")
                 .replace("      fields:", "שדות:")
                 .replace("log {", "פירוט:")
                 .replace("nid:", "מזהה רשומה:")
                 .replace("found_notes:", "רשומות שנמצאו:")
                 .replace("found_notes:", "רשומות שנמצאו:")
                 .replace("\n    id {", "")
                 .replace("new {", "כרטיס חדש:")
                 .replace("dupe_resolution", "כרטיס קיים")
                 .replace("DUPLICATE", "שכפל")
                 .replace("PRESERVE", "דלג")
                 )
    else:
        # if col_path != "":  # לבחירת שאלות ספציפית
        # showText(str(_col.find_notes("")))
        # _col.close()
        d = mw._cropro_main_dialog(parent=mw, temp_col=_col, temp_col_path=col_path)
        d.show()


def import_csv_to_col(path, _col, did, allow_dupes, matchscope):
    metadata: CsvMetadata = _col.get_csv_metadata(path, None)
    # metadata.guid_column = 0
    metadata.deck_id = did
    metadata.dupe_resolution = allow_dupes
    metadata.match_scope = matchscope
    metadata.tags_column = metadata.tags_column + 1
    metadata.global_tags.append("מאגר")
    request = ImportCsvRequest(path=path, metadata=metadata)
    # Bug fix: the log used to be returned only for the main collection, so with the
    # temporary collection ("choose which questions") the media of the notes was never added.
    # mw.reset() moved to _show_result: it ran after every file and must not run off the main thread.
    return _col.import_csv(request)


class NameId(NamedTuple):
    name: str
    id: int

    @classmethod
    def none_type(cls) -> 'NameId':
        return cls('None (create new if needed)', -1)


def sorted_decks_and_ids(col: Collection) -> list[NameId]:
    return sorted(NameId(deck.name, deck.id) for deck in col.decks.all_names_and_ids())


class FileInfo(NamedTuple):
    name: str
    path: str


def files_in_note(note: Note) -> Iterable[FileInfo]:
    for file_ref in note.col.media.files_in_str(note.mid, join_fields(note.fields)):
        if not os.path.exists(file_path := os.path.join(note.col.media.dir(), file_ref)):
            yield FileInfo(file_ref, file_path)

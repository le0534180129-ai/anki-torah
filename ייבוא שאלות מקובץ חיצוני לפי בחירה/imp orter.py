import os.path
import zipfile

from aqt import mw, gui_hooks
from aqt.utils import showInfo, disable_help_button, restoreGeom, saveGeom, showText, getFile
import os
from typing import Optional, NamedTuple

from anki.collection import Collection
from anki.notes import NoteId

from copy import deepcopy
from enum import Enum, auto
from typing import NamedTuple, Iterable

from anki.models import NoteType
from anki.notes import Note
from anki.utils import join_fields, tmpfile
from aqt.qt import *


class NameId(NamedTuple):
    name: str
    id: int

    @classmethod
    def none_type(cls) -> 'NameId':
        return cls('רשומה נוכחית של שאלה (ייבא גם סוג רשומה אם אינו קיים)', -1)


def sorted_decks_and_ids(col: Collection) -> list[NameId]:
    return sorted(NameId(deck.name, deck.id) for deck in col.decks.all_names_and_ids())


class ImportResult(Enum):
    success = auto()
    dupe = auto()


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


def copy_media_files(new_note: Note, other_note: Note) -> None:
    # check if there are any media files referenced by the note
    for file in files_in_note(other_note):
        new_filename = new_note.col.media.addFile(file.path)
        # NOTE: this_col_filename may differ from original filename (name conflict, different contents),
        # in which case we need to update the note.
        if new_filename != file.name:
            new_note.fields = [field.replace(file.name, new_filename) for field in new_note.fields]


def get_matching_model(model_id: int, reference_model: NoteType) -> NoteType:
    if model_id != -1:
        # use existing note type (even if its name or fields are different)
        return mw.col.models.get(model_id)
    else:
        # find a model in current profile that matches the name of model from other profile
        # create a new note type (clone) if needed.
        matching_model = mw.col.models.by_name(reference_model.get('name'))

        if not matching_model or matching_model.keys() != reference_model.keys():
            matching_model = deepcopy(reference_model)
            matching_model['id'] = 0
            mw.col.models.add(matching_model)
        return matching_model


def import_note(other_note: Note, model_id: int, deck_id: int) -> ImportResult:
    matching_model = get_matching_model(model_id, other_note.note_type())
    new_note = Note(mw.col, matching_model)
    new_note.note_type()['did'] = deck_id

    for key in new_note.keys():
        if key in other_note:
            new_note[key] = str(other_note[key])

    # copy field tags into new note object
    new_note.tags = [tag for tag in other_note.tags if tag != 'leech']

    other_note.add_tag("דף היומי")
    other_note.flush()

    # check if note is dupe of existing one

    copy_media_files(new_note, other_note)
    mw.col.addNote(new_note)
    return ImportResult.success


class MainDialog():
    def __init__(self,path, did):
        self.other_col = Collection(path)
        self.note_list = []
        note_ids = self.other_col.find_notes("")
        for no in note_ids:
            a = self.other_col.get_note(no)
            self.note_list.append(a)

        # get selected notes
        results = []
        for note in self.note_list:
            results.append(import_note(
                other_note=note,
                model_id=-1,
                deck_id=did,
            ))
        # self.status_bar.set_status(results.count(ImportResult.success), results.count(ImportResult.dupe))
        mw.reset()

def doOpen(file):
    zip = z = zipfile.ZipFile(file)
    # v2 scheduler?
    try:
        z.getinfo("collection.anki21")
        suffix = ".anki21"
    except KeyError:
        suffix = ".anki2"

    col = z.read(f"collection{suffix}")
    colpath = tmpfile(suffix=".anki2")
    with open(colpath, "wb") as f:
        f.write(col)
    a = colpath

    filename = file.split("/")[-1]
    deckName = file.replace("C:/Users/OOO/AppData/Roaming/Anki2/addons21/99900מאגרשאלות/מאגר השאלות/", "")
    deckName = deckName.replace(filename, "")
    deckName = deckName.replace("/", "::")
    deckName = deckName[0:-2]
    if daf := True:
        deckName = deckName.replace("שס::", "הדף היומי::")
    did = mw.col.decks.id(deckName)
    mw.col.decks.save(mw.col.decks.get(did))

    MainDialog(a, did)

def gettt():
    getFile(parent=mw, title="1234", cb=doOpen)

gui_hooks.profile_did_open.append(gettt)
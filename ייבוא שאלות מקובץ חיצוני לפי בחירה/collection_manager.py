# Copyright: Ren Tatsumoto <tatsu at autistici.org>
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html
import json
import os
import tempfile
import zipfile
from typing import Optional, NamedTuple

import aqt
import unicodedata
from anki._backend import RustBackend
from anki.collection import Collection, ImportLogWithChanges, ImportAnkiPackageRequest
from anki.importing.anki2 import MediaMapInvalid, Anki2Importer
from anki.notes import NoteId
from anki.utils import tmpfile, tmpdir
from aqt import mw
from aqt.import_export.importing import ApkgImporter, import_progress_update#, show_import_log, stringify_log
from aqt.operations import CollectionOp
from aqt.utils import showInfo, getFile, showText


class ApkgImporter_(ApkgImporter):
    def __init__(self, col_name, temp_col):
        super().__init__()
        self.col_name =col_name
        self.temp_col : Collection = temp_col
    # def show_import_log(self, log_with_changes: ImportLogWithChanges) -> None:
    #     # showText(stringify_log(log_with_changes.log), plain_text_edit=True)
    #     # del self.rb
    #     # del self.temp_col
    #     # del self
    #     ...

    def do_import_(self) -> None:
        if isinstance(self.col_name, str):
            self.current_col = self.col_name.replace("/", "\\")
            # CollectionOp(
            #     parent=mw,
            #     op=lambda col: self.temp_col.import_anki_package(self.current_col),
            # ).with_backend_progress(import_progress_update)\
            #     .success(
            #     self.show_import_log
            # ).run_in_background()

            request = ImportAnkiPackageRequest(package_path = self.current_col)
            self.temp_col.import_anki_package(request)
            self.temp_col.db.modified_in_python = True
            # self.temp_col.save()
            self.temp_col.close( downgrade=False)
            # print(self.temp_col.import_anki_package(self.current_col))



class NameId(NamedTuple):
    name: str
    id: int

    @classmethod
    def none_type(cls) -> 'NameId':
        # !
        # return cls('None (create new if needed)', -1)
        return cls('ללא שינוי', -1)


def sorted_decks_and_ids(col: Collection) -> list[NameId]:
    return sorted(NameId(deck.name, deck.id) for deck in col.decks.all_names_and_ids())


def get_other_profile_names() -> list[str]:
    profiles = mw.pm.profiles()
    profiles.remove(mw.pm.name)
    return profiles


class CollectionManager:
    """This class keeps other collections (profiles) open and can switch between them."""

    def __init__(self):
        self._opened_cols: dict[str, Collection] = {}
        self._current_name: Optional[str] = None

    @property
    def name(self) -> Optional[str]:
        if not self.is_opened:
            raise RuntimeError("Collection vanished or was never opened.")
        return self._current_name

    @property
    def col(self):
        return self._opened_cols[self.name]

    @property
    def media_dir(self):
        return self.col.media.dir()

    @staticmethod
    def col_name_and_id() -> NameId:
        return NameId("כל המאגר", -1)

    @property
    def is_opened(self) -> bool:
        # return (self._current_name is not None) and (self._current_name in self._opened_cols)
        return True

    def close(self):
        if self.is_opened:
            self._current_name = None

    def close_all(self):
        for col in self._opened_cols.values():
            col.close()
        self._current_name = None
        self._opened_cols.clear()

    def open(self, col_name: str, temp_col = None) -> None:
        if not col_name.endswith("collection.anki2"):
            short_col_name = col_name.split('\\')[-4] +col_name.split('\\')[-3] + col_name.split('\\')[-2] + col_name.split('\\')[-1]
            name = tmpdir() + "\\" + f"{short_col_name}"
            colpath = name + "\collection.anki2"
            if col_name not in self._opened_cols:
                # name = tempfile.mkdtemp(dir=tempfile.gettempdir())
                try:
                    os.mkdir(name)
                except Exception as e:
                    print(f"""error : {e}""")
            ApkgImporter_(col_name, Collection(colpath)).do_import_()
            self._opened_cols[col_name] = Collection(colpath)
        else:  #מהמאגר שאלות
            colpath = col_name
            self._opened_cols[col_name] = temp_col
        self.file = colpath
        self._current_name = col_name

    # def open(self, col_name: str) -> None:
    #     short_col_name = col_name.split('\\')[-4] + col_name.split('\\')[-3] + col_name.split('\\')[-2] + \
    #                      col_name.split('\\')[-1]
    #     name = tmpdir() + "\\" + f"{short_col_name}"
    #     colpath = name + "\collection.anki2"
    #     if col_name not in self._opened_cols:
    #         # name = tempfile.mkdtemp(dir=tempfile.gettempdir())
    #         try:
    #             os.mkdir(name)
    #         except FileExistsError:
    #             pass
    #         rb = RustBackend()
    #         temp_col = Collection(colpath, backend=rb)
    #         ApkgImporter_(col_name, temp_col).do_import_()
    #         self._opened_cols[col_name] = Collection(colpath)
    #     self._current_name = col_name

    def deck_names_and_ids(self) -> list[NameId]:
        return sorted_decks_and_ids(self.col)

    def find_notes(self, deck: NameId, filter_text: str):
        if deck == self.col_name_and_id():
            return self.col.find_notes(query=filter_text)
        else:
            return self.col.find_notes(query=f'"deck:{deck.name}" {filter_text}')

    def get_note(self, note_id: NoteId):
        return self.col.get_note(note_id)

# Copyright: Ren Tatsumoto <tatsu at autistici.org>
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html
import anki
from anki.collection import ImportLogWithChanges
from anki.hooks import wrap
from anki.import_export_pb2 import ImportAnkiPackageRequest
from aqt.utils import showText

from . import cropro  # , settings_dialog

cropro.init()
# settings_dialog.init()


# from.importer import *


# def load_col():
#     col_ = Collection(get_file_path(mw))
#
#
# #
# root_menu = mw.form.menuCol.addAction("w34ert")
# # create a new menu item
# qconnect(root_menu.triggered, lambda :load_col())
#
#
#
# root_menu = mw.form.menuCol.addAction("col")
# # create a new menu item
# qconnect(root_menu.triggered, lambda :showText(str(legacy_file_endings(mw.col))))

#
# def import_anki_package(self, *, col_path: str, backup_path: str, media_folder: str, media_db: str) -> anki.import_export_pb2.ImportResponse:
#     col_path =r"C:\new\collection.anki2"
#     media_folder =r"C:\new\collection.media"
#     media_db =r"C:\new\collection.media.db2"
#     message = anki.import_export_pb2.ImportCollectionPackageRequest(col_path=col_path, backup_path=backup_path,
#                                                                     media_folder=media_folder, media_db=media_db)
#     print("========================")
#     # print(col_path)
#     # print(backup_path)
#     # print(media_folder)
#     # print(media_db)
#     print(message)
#     raw_bytes = self._run_command(16, 0, message.SerializeToString())
#     output = anki.generic_pb2.Empty()
#     output.ParseFromString(raw_bytes)
#     return output
#
#
# RustBackendGenerated.import_collection_package = wrap(RustBackendGenerated.import_collection_package, import_anki_package)

# import zstandard
#
# with open("myfile", "rb") as f:
#     while (byte := f.read(1)):
#         file = zstandard.decompress(byte)
#         file= file.decode()
#         buf = open("savepath.sql", "w", encoding="utf8")
#         buf.write(file)
#         buf.close()
#
# class tempcol(Collection):
#     def __init__(self, path: str):
#         super().__init__(path)
#
# class ApkgImporter_(ApkgImporter):
#     def __init__(self):
#         super().__init__(tempcol)
#
#         col_name = QFileDialog.getExistingDirectory()
#         if isinstance(col_name, str):
#             self.temp_col_path = col_name.replace("/", "\\")
#
#         self.temp_col = tempcol(self.temp_col_path)
#
#     def do_import(self, mw: aqt.main.AnkiQt) -> None:
#         col_name = getFile(parent=mw,
#                            title="ייבוא חפיסות חלקי",
#                            cb=None,
#                            filter="*.apkg *.colpkg"
#                            )
#         if isinstance(col_name, str):
#             self.current_col = col_name.replace("/", "\\")
#             self.temp_col.import_anki_package(self.current_col )
#
# def temp_importer():
#     importer = ApkgImporter_()
#     importer.do_import(mw)
#
#
# root_menu = mw.form.menuCol.addAction("temp_importer")
# # create a new menu item
# qconnect(root_menu.triggered, lambda :temp_importer())
#
#
# def onAddProfile(self=mw, name ="$$rr") -> None:
#     name = tempfile.mkdtemp()
#     Collection(name + "\collection.anki2", backend=RustBackend())
#     # if name:
#     #     if name in mw.pm.profiles():
#     #         onAddProfile(self, name + "$")
#     #         return
#     #     if not self.profileNameOk(name):
#     #         return
#     #     mw.pm.create(name)
#     #     mw.pm.name = name
#
#         # mw.pm.remove(mw.pm.name)
#         # mw.refreshProfilesList()
#
#
# root_menu = mw.form.menuCol.addAction("onAddProfile")
# # create a new menu item
# qconnect(root_menu.triggered, lambda :onAddProfile())
def import_anki_package(
        self, request: ImportAnkiPackageRequest
) -> ImportLogWithChanges:
    showText(str(request)+"132")
    log = self._backend.import_anki_package_raw(request.SerializeToString())
    return ImportLogWithChanges.FromString(log)

# showText(str("request"))

#anki.collection.Collection.import_anki_package = wrap(anki.collection.Collection.import_anki_package, import_anki_package, "around")
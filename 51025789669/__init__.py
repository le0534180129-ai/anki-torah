import pathlib

from aqt import mw
from aqt.qt import *

from .printDialog import open_window, open_window_from_menu

q = QAction(mw)
q.setText("הדפסה וייצוא לוורד")
q.setShortcut(QKeySequence("Ctrl+E"))
mw.form.menuCol.addSeparator()
filename = str(pathlib.Path(__file__).parent.resolve())
icon = QIcon(filename + "/print.png")
q.setIcon(icon)
mw.form.menuCol.addAction(q)
q.triggered.connect(open_window)
q.triggered.connect(open_window_from_menu)


mw.addonManager.setConfigAction(__name__, open_window)



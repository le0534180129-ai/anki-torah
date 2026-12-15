#השמאלי-סתם האמצעי- השם של הכפתור. הימני- הקישור לכפתור בתוכנה היותר ימני השם במטא והכי ימני הקיצור ברירת מחדל



shorts ={
"11fdj1jbvdsk": ["deck_rename","שנה שם", "deck_rename", "deck_rename", "ctrl+alt+f1"],
"11fdjjbvdsk": ["deck_options","אפשרויות", "deck_options", "deck_options", "ctrl+alt+f2"],
"1f12djjbvdsk": ["deck_export","ייצוא", "deck_export", "deck_export", "ctrl+alt+f3"],
"1f1d2jjbvdsk": ["deck_delete","מחק", "deck_delete", "deck_delete", "ctrl+alt+f4"],
"1f1dj2jbvdsk": ["deck_create_sub_deck","צור תת חפיסה", "deck_create_sub_deck", "deck_create_sub_deck", "ctrl+alt+f5"],
"1f1djj2bvdsk": ["deck_move","העבר לחפיסה...", "deck_move", "deck_move", "ctrl+alt+f6"],
"1f1djjb2vdsk": ["deck_overview","סיכום", "deck_overview", "deck_overview", "ctrl+alt+f7"],
"1f1djjbv2dsk": ["deck_unbury","הוצא מהטמנה", "deck_unbury", "deck_unbury", "ctrl+alt+f8"],
"1f1djjbvd2sk": ["deck_filter","סנן שאלות", "deck_filter", "deck_filter", "ctrl+alt+f9"],
"1f1djjbvds2k": ["deck_custom","לימוד מותאם", "deck_custom", "deck_custom", "ctrl+alt+f10"],
"1fdj31jbvdsk": ["deck_rebuild_f_deck","בנה מחדש", "deck_rebuild_f_deck", "deck_rebuild_f_deck", "ctrl+alt+f11"],
"1f1dj3jbvdsk": ["deck_empty","רוקן", "deck_empty", "deck_empty", "ctrl+alt+f12"],
}

# shorts =   conf5 = {
# 	  "keys":         {
#       "goto_next_deck":"down",
#       "goto_next_deck_same_lvl":"PgDown",
#       "goto_previous_deck":"up",
#       "goto_previous_deck_same_lvl":"PgUp",
#       "goto_parent_deck":"h",
#       "goto_first_deck":"Home",
#       "goto_last_deck":"End",
#       "open_overview":"o",
#       "study":"Enter",
#       "open_collapse":"+",
#       "close_collapse":"+",
#     }
# }


for s in shorts:
	print(shorts[s][0] + 'Shortcut_label = QLabel("' + shorts[s][1] + '")')
	print(shorts[s][0] + 'Shortcut_label.setFixedWidth(125)')
	print('self.' + shorts[s][0] + 'Shortcut_button = QPushButton(self)')
	print('self.' + shorts[s][0] + 'Shortcut_button.setFixedWidth(300)')
	print('self.' + shorts[s][0] + 'Shortcut_button.clicked.connect(lambda: self.showGetShortcut("' + shorts[s][2] +  '"))')
	print(shorts[s][0] + 'Shortcut_holder = QHBoxLayout()')
	print(shorts[s][0] + 'Shortcut_holder.addWidget(' + shorts[s][0] + 'Shortcut_label)')
	print(shorts[s][0] + 'Shortcut_holder.addStretch()')
	print(shorts[s][0] + 'Shortcut_holder.addWidget(self.' + shorts[s][0] + 'Shortcut_button)')

print("")
print("################################")
print("סוף הפונקציה של הטאב")
print("################################")
print("")

for s in shorts:
	print('buttonShortcutsPart2.addLayout(' + shorts[s][0] + 'Shortcut_holder)')

print("")
print("################################")
print("loadCurrent")
print("################################")
print("")

for s in shorts:
	print('self.' + shorts[s][0] + 'Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_' + shorts[s][2] + '_shortcut))')

print("")
print("################################")
print("updateShortcut1")
print("################################")
print("")
for s in shorts:
	print('elif button_variable == "' + shorts[s][2] + '":')
	print('    shortcut = combination or self.' + shorts[s][2])
	print('    self.' + shorts[s][0] + 'Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))')


print("")
print("################################")
print("updateShortcut2")
print("################################")
print("")
for s in shorts:
	print('elif button_variable == "' + shorts[s][2] + '":')
	print('    self.' + shorts[s][2] + ' = combination')
print("")
print("################################")
print("בשורה הראשונהrefreshConfig")
print("################################")
print("")
for s in shorts:
	print(', C_' + shorts[s][2]  + "_shortcut" ,end= '')
print("")
print("################################")
print("refreshConfigברשימה שאחרי")
print("################################")
print("")
for s in shorts:
	print("C_" + shorts[s][2] + "_shortcut = config['" + shorts[s][3] + "']")
print("")
print("################################")
print("SettingsMenu")
print("################################")
print("")
for s in shorts:

	print(shorts[s][2] + " = C_" + shorts[s][2] + "_shortcut")
print("")
print("################################")
print("onapply")
print("################################")
print("")
for s in shorts:
		print('"' + shorts[s][3] + '": self.' + shorts[s][2] + ",")
print("")
print("################################")
print("onRestoreDefaults")
print("################################")
print("")
for s in shorts:
	print('"' + shorts[s][3] + '": "' + shorts[s][4] + '",')
print("")
print("################################")
print("לקובץ config")
print("################################")
print("")
for s in shorts:
	print('"' + shorts[s][3] + '": "' + shorts[s][4] + '",')

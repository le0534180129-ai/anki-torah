# // by m.s. some parts of this file from another addon by auth_ Mohamad Janati
import json
import os
import pathlib
from datetime import datetime
from os.path import join, dirname

from aqt import mw
from aqt.qt import *
from aqt.utils import tooltip, showInfo, askUser, getSaveFile

from .lib.pyluach.dates import GregorianDate

tempsettings = 0
tempconf1 = {}
tempconf2 = {}
tempconf3 = {}
tempconf4 = {}
tempconf5 = {}
tempconf6 = {}
tempconf7 = {}
tempconf8 = {}
tempconf9 = {}
tempconf10 = {}
current = []

DEFER_ADDON_FOLDER = "149564514"

def refreshConfig():
    # // Makes the information that it gets fron "config" global so I can use them for loading the current settings in "loadCurrent(self)" function
    global current, tempsettings, tempconf1, tempconf2, tempconf3, tempconf4, tempconf5, tempconf6, tempconf7,\
        tempconf8, tempconf9, tempconf10, C_style_mainScreenButtons, C_keys, C_skip_shortcut, C_info_shortcut,\
        C_undo_shortcut, C_button_colors, C_editor_add_card_close_window_shortcut, C_editor_add_media_shortcut,\
        C_editor_bold_shortcut, C_editor_card_layout_shortcut, C_editor_change_col_shortcut, C_editor_change_deck_shortcut,\
        C_editor_change_note_type_shortcut, C_editor_cloze_shortcut, C_clozer_shortcut, C_clozus_shortcut,\
        C_clozenoincrement_shortcut, C_editor_confirm_add_card_shortcut, C_editor_focus_tags_shortcut, C_editor_foreground_shortcut,\
        C_editor_italic_shortcut, C_editor_record_sound_shortcut, C_editor_remove_format_shortcut, C_editor_subscript_shortcut,\
        C_editor_superscript_shortcut, C_editor_toggle_sticky_all_shortcut, C_editor_toggle_sticky_current_shortcut,\
        C_editor_underline_shortcut, C__add_shortcut, C__browse_shortcut, C__deckbrowser_shortcut, C__stats_shortcut,\
        C__study_shortcut, C__sync_shortcut, C_toolbox__duplicates_shortcut, C_toolbox_addons_shortcut, C_toolbox_create_filtered_deck_shortcut,\
        C_toolbox_export_shortcut, C_toolbox_import_shortcut, C_toolbox_preferences_shortcut, C_toolbox_quit_shortcut, C_toolbox_study_shortcut,\
        C_toolbox_switch_profile_shortcut, C_toolbox_undo_shortcut, C_reviewer_bury_card_shortcut, C_reviewer_bury_note_shortcut,\
        C_reviewer_card_info_shortcut, C_reviewer_choice_1_shortcut, C_reviewer_choice_2_shortcut, C_reviewer_choice_3_shortcut,\
        C_reviewer_choice_4_shortcut, C_reviewer_delete_note_shortcut, C_reviewer_edit_current_shortcut, C_reviewer_flip_card_1_shortcut,\
        C_reviewer_flip_card_2_shortcut, C_reviewer_flip_card_3_shortcut, C_reviewer_mark_card_shortcut, C_reviewer_more_options_shortcut,\
        C_reviewer_options_menu_shortcut, C_reviewer_pause_audio_shortcut, C_reviewer_play_recorded_voice_shortcut,\
        C_reviewer_previous_card_info_shortcut, C_reviewer_record_voice_shortcut, C_reviewer_replay_audio_1_shortcut,\
        C_reviewer_replay_audio_2_shortcut, C_reviewer_seek_backward_shortcut, C_reviewer_seek_forward_shortcut, C_reviewer_set_due_date_shortcut,\
        C_reviewer_set_flag_0_shortcut, C_reviewer_set_flag_2_shortcut, C_reviewer_set_flag_1_shortcut, C_reviewer_set_flag_4_shortcut,\
        C_reviewer_set_flag_3_shortcut, C_reviewer_suspend_card_shortcut, C_reviewer_suspend_note_shortcut, C_window_browser_add_note_shortcut,\
        C_window_browser_add_tag_shortcut, C_window_browser_change_deck_shortcut, C_window_browser_change_note_type_shortcut,\
        C_window_browser_clear_unused_tags_shortcut, C_window_browser_close_shortcut, C_window_browser_delete_shortcut, \
        C_window_browser_filter_shortcut, C_window_browser_find_shortcut, C_window_browser_find_and_replace_shortcut,\
        C_window_browser_find_duplicates_shortcut, C_window_browser_first_card_shortcut, C_window_browser_flag_blue_shortcut,\
        C_window_browser_flag_green_shortcut, C_window_browser_flag_orange_shortcut, C_window_browser_flag_red_shortcut,\
        C_window_browser_goto_card_list_shortcut, C_window_browser_goto_next_note_shortcut, C_window_browser_goto_note_shortcut,\
        C_window_browser_goto_previous_note_shortcut, C_window_browser_goto_sidebar_shortcut, C_window_browser_info_shortcut,\
        C_window_browser_invert_selection_shortcut, C_window_browser_last_card_shortcut, C_window_browser_manage_note_types_shortcut,\
        C_window_browser_preview_shortcut, C_window_browser_remove_current_filter_shortcut, C_window_browser_remove_tag_shortcut,\
        C_window_browser_reposition_shortcut, C_window_browser_reschedule_shortcut, C_window_browser_save_current_filter_shortcut,\
        C_window_browser_select_all_shortcut, C_window_browser_select_notes_shortcut, C_window_browser_sidebar_search_shortcut,\
        C_window_browser_sidebar_select_shortcut, C_window_browser_suspend_shortcut, C_window_browser_toggle_mark_shortcut,\
        C_window_browser_undo_shortcut, C_color1_shortcut_shortcut, C_color2_shortcut_shortcut, C_color3_shortcut_shortcut, C_color4_shortcut_shortcut,\
        C_color5_shortcut_shortcut, C_color6_shortcut_shortcut, C_color1_color_shortcut, C_color2_color_shortcut, C_color3_color_shortcut,\
        C_color4_color_shortcut, C_color5_color_shortcut, C_color6_color_shortcut, C_Button_Skip_Button_shortcut, C_Button_Info_Button_shortcut,\
        C_Button_Undo_Button_shortcut, C_Button_Defer_Button_shortcut, C_qforec1_shortcut, C_qforec2_shortcut, C_qforec3_shortcut, C_qforec4_shortcut,\
        C_qforec5_shortcut, C_qforec6_shortcut, C_Qccolor1_shortcut, C_Qccolor2_shortcut, C_Qccolor3_shortcut, C_Qccolor4_shortcut, C_Qccolor5_shortcut,\
        C_Qccolor6_shortcut, C_Qbold_shortcut, C_Qindent_shortcut, C_QjustifyCenter_shortcut, C_QjustifyFull_shortcut, C_QjustifyLeft_shortcut,\
        C_QjustifyRight_shortcut, C_QinsertOrderedList_shortcut, C_Qoutdent_shortcut, C_QremoveFormat_shortcut, C_QstrikeThrough_shortcut,\
        C_Qsubscript_shortcut, C_Qsuperscript_shortcut, C_QinsertUnorderedList_shortcut, C_create_deck_shortcut, C_hide_ans_shortcut, C_resched_addon_shortcut,\
        C_show_skipped_shortcut, C_deck_rename_shortcut, C_deck_options_shortcut, C_deck_export_shortcut, C_deck_delete_shortcut,\
        C_deck_create_sub_deck_shortcut, C_deck_move_shortcut, C_deck_overview_shortcut, C_deck_unbury_shortcut, C_deck_filter_shortcut,\
        C_deck_custom_shortcut, C_deck_rebuild_f_deck_shortcut, C_deck_empty_shortcut, C_remove_cloze, C_browser_refresh_shortcut,\
        C_review_fontsize_shortcut, C_review_fontfamily_shortcut, C_editor_fontsize_shortcut, C_editor_fontfamily_shortcut


    if tempsettings == 1:
        config = tempconf1

        # // Gets the information from the config and assigns them to the "C_" variables so I can make them global | "C_" is added to the name of the parts of the settings variables to avoid confusion :D
        # // Just delete the "C_" from the name to find related parts of the settings (C_style_mainScreenButtons -> style_mainScreenButtons)
        C_style_mainScreenButtons = config['^  Style Main Screen Buttons']

        C_keys = config['keys']

        # C_skip_shortcut = config ['Button_ Shortcut_ Skip Button']
        # C_info_shortcut = config['Button_ Shortcut_ Info Button']
        # C_undo_shortcut = config['Button_ Shortcut_ Undo Button']
        C_editor_add_card_close_window_shortcut = config['editor add card close window']
        C_editor_add_media_shortcut = config['editor add media']
        C_editor_bold_shortcut = config['editor bold']
        C_editor_card_layout_shortcut = config['editor card layout']
        C_editor_change_col_shortcut = config['editor change col']
        C_editor_change_deck_shortcut = config['editor change deck']
        C_editor_change_note_type_shortcut = config['editor change note type']
        C_editor_cloze_shortcut = config['editor cloze']
        C_clozer_shortcut = config['editor cloze alt']
        C_clozus_shortcut = config['editor cloze forced increment']
        C_clozenoincrement_shortcut = config['editor cloze no increment']
        C_editor_confirm_add_card_shortcut = config['editor confirm add card']
        C_editor_focus_tags_shortcut = config['editor focus tags']
        C_editor_foreground_shortcut = config['editor foreground']
        C_editor_italic_shortcut = config['editor italic']
        C_editor_record_sound_shortcut = config['editor record sound']
        C_editor_remove_format_shortcut = config['editor remove format']
        C_editor_subscript_shortcut = config['editor subscript']
        C_editor_superscript_shortcut = config['editor superscript']
        C_editor_toggle_sticky_all_shortcut = config['editor toggle sticky all']
        C_editor_toggle_sticky_current_shortcut = config['editor toggle sticky current']
        C_editor_underline_shortcut = config['editor underline']
        C_create_deck_shortcut = config['create_deck']
        C__add_shortcut = config['main add']
        C__browse_shortcut = config['main browse']
        C__deckbrowser_shortcut = config['main deckbrowser']
        C__stats_shortcut = config['main stats']
        C__study_shortcut = config['main study']
        C__sync_shortcut = config['main sync']
        C_toolbox__duplicates_shortcut = config['m_toolbox _duplicates']
        C_toolbox_addons_shortcut = config['m_toolbox addons']
        C_toolbox_create_filtered_deck_shortcut = config['m_toolbox create filtered deck']
        C_toolbox_export_shortcut = config['m_toolbox export']
        C_toolbox_import_shortcut = config['m_toolbox import']
        C_toolbox_preferences_shortcut = config['m_toolbox preferences']
        C_toolbox_quit_shortcut = config['m_toolbox quit']
        C_toolbox_study_shortcut = config['m_toolbox study']
        C_toolbox_switch_profile_shortcut = config['m_toolbox switch profile']
        C_toolbox_undo_shortcut = config['m_toolbox undo']
        C_reviewer_bury_card_shortcut = config['reviewer bury card']
        C_reviewer_bury_note_shortcut = config['reviewer bury note']
        C_reviewer_card_info_shortcut = config['reviewer card info']
        C_reviewer_choice_1_shortcut = config['reviewer choice 1']
        C_reviewer_choice_2_shortcut = config['reviewer choice 2']
        C_reviewer_choice_3_shortcut = config['reviewer choice 3']
        C_reviewer_choice_4_shortcut = config['reviewer choice 4']
        C_reviewer_delete_note_shortcut = config['reviewer delete note']
        C_reviewer_edit_current_shortcut = config['reviewer edit current']
        C_reviewer_flip_card_1_shortcut = config['reviewer flip card 1']
        C_reviewer_flip_card_2_shortcut = config['reviewer flip card 2']
        C_reviewer_flip_card_3_shortcut = config['reviewer flip card 3']
        C_reviewer_mark_card_shortcut = config['reviewer mark card']
        C_reviewer_more_options_shortcut = config['reviewer more options']
        C_reviewer_options_menu_shortcut = config['reviewer options menu']
        C_reviewer_pause_audio_shortcut = config['reviewer pause audio']
        C_reviewer_play_recorded_voice_shortcut = config['reviewer play recorded voice']
        C_reviewer_previous_card_info_shortcut = config['reviewer previous card info']
        C_reviewer_record_voice_shortcut = config['reviewer record voice']
        C_reviewer_replay_audio_1_shortcut = config['reviewer replay audio 1']
        C_reviewer_replay_audio_2_shortcut = config['reviewer replay audio 2']
        C_reviewer_seek_backward_shortcut = config['reviewer seek backward']
        C_reviewer_seek_forward_shortcut = config['reviewer seek forward']
        C_reviewer_set_due_date_shortcut = config['reviewer set due date']
        C_reviewer_set_flag_0_shortcut = config['reviewer set flag 0']
        C_reviewer_set_flag_1_shortcut = config['reviewer set flag 1']
        C_reviewer_set_flag_2_shortcut = config['reviewer set flag 2']
        C_reviewer_set_flag_3_shortcut = config['reviewer set flag 3']
        C_reviewer_set_flag_4_shortcut = config['reviewer set flag 4']
        C_button_colors = config[' ^Button Colors']
        C_reviewer_suspend_card_shortcut = config['reviewer suspend card']
        C_reviewer_suspend_note_shortcut = config['reviewer suspend note']
        C_window_browser_add_note_shortcut = config['window_browser add note']
        C_window_browser_add_tag_shortcut = config['window_browser add tag']
        C_window_browser_change_deck_shortcut = config['window_browser change deck']
        C_window_browser_change_note_type_shortcut = config['window_browser change note type']
        C_window_browser_clear_unused_tags_shortcut = config['window_browser clear unused tags']
        C_window_browser_close_shortcut = config['window_browser close']
        C_window_browser_delete_shortcut = config['window_browser delete']
        C_window_browser_filter_shortcut = config['window_browser filter']
        C_window_browser_find_shortcut = config['window_browser find']
        C_window_browser_find_and_replace_shortcut = config['window_browser find and replace']
        C_window_browser_find_duplicates_shortcut = config['window_browser find duplicates']
        C_window_browser_first_card_shortcut = config['window_browser first card']
        C_window_browser_flag_blue_shortcut = config['window_browser flag_blue']
        C_window_browser_flag_green_shortcut = config['window_browser flag_green']
        C_window_browser_flag_orange_shortcut = config['window_browser flag_orange']
        C_window_browser_flag_red_shortcut = config['window_browser flag_red']
        C_window_browser_goto_card_list_shortcut = config['window_browser goto card list']
        C_window_browser_goto_next_note_shortcut = config['window_browser goto next note']
        C_window_browser_goto_note_shortcut = config['window_browser goto note']
        C_window_browser_goto_previous_note_shortcut = config['window_browser goto previous note']
        C_window_browser_goto_sidebar_shortcut = config['window_browser goto sidebar']
        C_window_browser_info_shortcut = config['window_browser info']
        C_window_browser_invert_selection_shortcut = config['window_browser invert selection']
        C_window_browser_last_card_shortcut = config['window_browser last card']
        C_window_browser_manage_note_types_shortcut = config['window_browser manage note types']
        C_window_browser_preview_shortcut = config['window_browser preview']
        C_window_browser_remove_current_filter_shortcut = config['window_browser _remove current filter']
        C_window_browser_remove_tag_shortcut = config['window_browser remove tag']
        C_window_browser_reposition_shortcut = config['window_browser reposition']
        C_window_browser_reschedule_shortcut = config['window_browser reschedule']
        C_window_browser_save_current_filter_shortcut = config['window_browser save current filter']
        C_window_browser_select_all_shortcut = config['window_browser select all']
        C_window_browser_select_notes_shortcut = config['window_browser select notes']
        C_window_browser_sidebar_search_shortcut = config['window_browser sidebar search']
        C_window_browser_sidebar_select_shortcut = config['window_browser sidebar select']
        C_window_browser_suspend_shortcut = config['window_browser suspend']
        C_window_browser_toggle_mark_shortcut = config['window_browser toggle mark']
        C_window_browser_undo_shortcut = config['window_browser undo']
        C_Ω_enable_conflict_warning_shortcut = config['Ω enable conflict warning']
        C_Ω_enable_editor_shortcut = config['Ω enable editor']
        C_Ω_enable_m_toolbox_shortcut = config['Ω enable m_toolbox']
        C_Ω_enable_main_shortcut = config['Ω enable main']
        C_Ω_enable_reviewer_shortcut = config['Ω enable reviewer']
        C_Ω_enable_window_browser_shortcut = config['Ω enable window_browser']
        C_color1_shortcut_shortcut = config['keys'][0][1]
        C_color2_shortcut_shortcut = config['keys'][1][1]
        C_color3_shortcut_shortcut = config['keys'][2][1]
        C_color4_shortcut_shortcut = config['keys'][3][1]
        C_color5_shortcut_shortcut = config['keys'][4][1]
        C_color6_shortcut_shortcut = config['keys'][5][1]
        C_color1_color_shortcut = config['keys'][0][0]
        C_color2_color_shortcut = config['keys'][1][0]
        C_color3_color_shortcut = config['keys'][2][0]
        C_color4_color_shortcut = config['keys'][3][0]
        C_color5_color_shortcut = config['keys'][4][0]
        C_color6_color_shortcut = config['keys'][5][0]
        C_deck_rename_shortcut = config['deck_rename']
        C_deck_options_shortcut = config['deck_options']
        C_deck_export_shortcut = config['deck_export']
        C_deck_delete_shortcut = config['deck_delete']
        C_deck_create_sub_deck_shortcut = config['deck_create_sub_deck']
        C_deck_move_shortcut = config['deck_move']
        C_deck_overview_shortcut = config['deck_overview']
        C_deck_unbury_shortcut = config['deck_unbury']
        C_deck_filter_shortcut = config['deck_filter']
        C_deck_custom_shortcut = config['deck_custom']
        C_deck_rebuild_f_deck_shortcut = config['deck_rebuild_f_deck']
        C_deck_empty_shortcut = config['deck_empty']

        try:
            config = tempconf2
            C_Button_Skip_Button_shortcut = config['Button_ Shortcut_ Skip Button']
            C_Button_Info_Button_shortcut = config['Button_ Shortcut_ Info Button']
            C_Button_Undo_Button_shortcut = config['Button_ Shortcut_ Undo Button']
            C_show_skipped_shortcut = config['Button_ Shortcut_ Show Skipped Button']

        except:
            C_Button_Skip_Button_shortcut = "שגיאה"
            C_Button_Info_Button_shortcut = "שגיאה"
            C_Button_Undo_Button_shortcut = "שגיאה"
            C_show_skipped_shortcut = "שגיאה"

        try:
            config = tempconf3
            C_Button_Defer_Button_shortcut = config['hotkey']
        except:
            C_Button_Defer_Button_shortcut = "שגיאה"

        try:
            config = tempconf4
            C_qforec1_shortcut = config["special_formatting"]['צבע טקסט 1']['shortcut']
            C_qforec2_shortcut = config["special_formatting"]['צבע טקסט 2']['shortcut']
            C_qforec3_shortcut = config["special_formatting"]['צבע טקסט 3']['shortcut']
            C_qforec4_shortcut = config["special_formatting"]['צבע טקסט 4']['shortcut']
            C_qforec5_shortcut = config["special_formatting"]['צבע טקסט 5']['shortcut']
            C_qforec6_shortcut = config["special_formatting"]['צבע טקסט 6']['shortcut']
            C_Qccolor1_shortcut = config["special_formatting"]['צבע טקסט 1']['arg']['value']
            C_Qccolor2_shortcut = config["special_formatting"]['צבע טקסט 2']['arg']['value']
            C_Qccolor3_shortcut = config["special_formatting"]['צבע טקסט 3']['arg']['value']
            C_Qccolor4_shortcut = config["special_formatting"]['צבע טקסט 4']['arg']['value']
            C_Qccolor5_shortcut = config["special_formatting"]['צבע טקסט 5']['arg']['value']
            C_Qccolor6_shortcut = config["special_formatting"]['צבע טקסט 6']['arg']['value']
            C_Qbold_shortcut = config["special_formatting"]['הדגש טקסט']['shortcut']
            C_Qindent_shortcut = config["special_formatting"]['הגדל הזחה']['shortcut']
            C_Qoutdent_shortcut = config["special_formatting"]['הקטן הזחה']['shortcut']
            C_QjustifyCenter_shortcut = config["special_formatting"]['יישור למרכז']['shortcut']
            C_QjustifyFull_shortcut = config["special_formatting"]['יישור לשני הצדדים']['shortcut']
            C_QjustifyLeft_shortcut = config["special_formatting"]['יישור לשמאל']['shortcut']
            C_QjustifyRight_shortcut = config["special_formatting"]['יישור לימין']['shortcut']
            C_QinsertOrderedList_shortcut = config["special_formatting"]['הפוך לרשימה']['shortcut']
            C_QinsertUnorderedList_shortcut = config["special_formatting"]['בטל רשימה']['shortcut']
            C_QremoveFormat_shortcut = config["special_formatting"]['הסר עיצוב']['shortcut']
            C_QstrikeThrough_shortcut = config["special_formatting"]['קו באמצע אות']['shortcut']
            C_Qsubscript_shortcut = config["special_formatting"]['טקסט תחתון']['shortcut']
            C_Qsuperscript_shortcut = config["special_formatting"]['טקסט עליון']['shortcut']
        except:
            C_qforec1_shortcut = "שגיאה"
            C_qforec2_shortcut = "שגיאה"
            C_qforec3_shortcut = "שגיאה"
            C_qforec4_shortcut = "שגיאה"
            C_qforec5_shortcut = "שגיאה"
            C_qforec6_shortcut = "שגיאה"
            C_Qccolor1_shortcut = "שגיאה"
            C_Qccolor2_shortcut = "שגיאה"
            C_Qccolor3_shortcut = "שגיאה"
            C_Qccolor4_shortcut = "שגיאה"
            C_Qccolor5_shortcut = "שגיאה"
            C_Qccolor6_shortcut = "שגיאה"
            C_Qbold_shortcut = "שגיאה"
            C_Qindent_shortcut = "שגיאה"
            C_Qoutdent_shortcut = "שגיאה"
            C_QjustifyCenter_shortcut = "שגיאה"
            C_QjustifyFull_shortcut = "שגיאה"
            C_QjustifyLeft_shortcut = "שגיאה"
            C_QjustifyRight_shortcut = "שגיאה"
            C_QinsertOrderedList_shortcut = "שגיאה"
            C_QinsertUnorderedList_shortcut = "שגיאה"
            C_QremoveFormat_shortcut = "שגיאה"
            C_QstrikeThrough_shortcut = "שגיאה"
            C_Qsubscript_shortcut = "שגיאה"
            C_Qsuperscript_shortcut = "שגיאה"
        try:
            config = tempconf5
            C_hide_ans_shortcut = config['hide_ans']
        except:
            C_hide_ans_shortcut = "שגיאה"
        try:
            config = tempconf6
            C_resched_addon_shortcut = config['resched_addon']
        except:
            C_resched_addon_shortcut = "שגיאה"
        try:
            config = tempconf7
            C_remove_cloze = config['hotkey']
        except:
            C_remove_cloze = "שגיאה"
        try:
            config = tempconf8
            C_browser_refresh_shortcut = config['browser_refresh']
        except:
            C_browser_refresh_shortcut = "שגיאה"
        try:
            config = tempconf9
            C_resched_addon_shortcut = config['resched_addon']
        except:
            C_resched_addon_shortcut = "שגיאה"
        try:
            config = tempconf10
            C_resched_addon_shortcut = config['resched_addon']
        except:
            C_resched_addon_shortcut = "שגיאה"




    else:
        config = mw.addonManager.getConfig(__name__)

        # // Gets the information from the config and assigns them to the "C_" variables so I can make them global | "C_" is added to the name of the parts of the settings variables to avoid confusion :D
        # // Just delete the "C_" from the name to find related parts of the settings (C_style_mainScreenButtons -> style_mainScreenButtons)
        C_style_mainScreenButtons = config['^  Style Main Screen Buttons']

        C_keys = config['keys']

        # C_skip_shortcut = config ['Button_ Shortcut_ Skip Button']
        # C_info_shortcut = config['Button_ Shortcut_ Info Button']
        # C_undo_shortcut = config['Button_ Shortcut_ Undo Button']
        C_editor_add_card_close_window_shortcut = config['editor add card close window']
        C_editor_add_media_shortcut = config['editor add media']
        C_editor_bold_shortcut = config['editor bold']
        C_editor_card_layout_shortcut = config['editor card layout']
        C_editor_change_col_shortcut = config['editor change col']
        C_editor_change_deck_shortcut = config['editor change deck']
        C_editor_change_note_type_shortcut = config['editor change note type']
        C_editor_cloze_shortcut = config['editor cloze']
        C_clozer_shortcut = config['editor cloze alt']
        C_clozus_shortcut = config['editor cloze forced increment']
        C_clozenoincrement_shortcut = config['editor cloze no increment']
        C_editor_confirm_add_card_shortcut = config['editor confirm add card']
        C_editor_focus_tags_shortcut = config['editor focus tags']
        C_editor_foreground_shortcut = config['editor foreground']
        C_editor_italic_shortcut = config['editor italic']
        C_editor_record_sound_shortcut = config['editor record sound']
        C_editor_remove_format_shortcut = config['editor remove format']
        C_editor_subscript_shortcut = config['editor subscript']
        C_editor_superscript_shortcut = config['editor superscript']
        C_editor_toggle_sticky_all_shortcut = config['editor toggle sticky all']
        C_editor_toggle_sticky_current_shortcut = config['editor toggle sticky current']
        C_editor_underline_shortcut = config['editor underline']
        C_create_deck_shortcut = config['create_deck']
        C__add_shortcut = config['main add']
        C__browse_shortcut = config['main browse']
        C__deckbrowser_shortcut = config['main deckbrowser']
        C__stats_shortcut = config['main stats']
        C__study_shortcut = config['main study']
        C__sync_shortcut = config['main sync']
        C_toolbox__duplicates_shortcut = config['m_toolbox _duplicates']
        C_toolbox_addons_shortcut = config['m_toolbox addons']
        C_toolbox_create_filtered_deck_shortcut = config['m_toolbox create filtered deck']
        C_toolbox_export_shortcut = config['m_toolbox export']
        C_toolbox_import_shortcut = config['m_toolbox import']
        C_toolbox_preferences_shortcut = config['m_toolbox preferences']
        C_toolbox_quit_shortcut = config['m_toolbox quit']
        C_toolbox_study_shortcut = config['m_toolbox study']
        C_toolbox_switch_profile_shortcut = config['m_toolbox switch profile']
        C_toolbox_undo_shortcut = config['m_toolbox undo']
        C_reviewer_bury_card_shortcut = config['reviewer bury card']
        C_reviewer_bury_note_shortcut = config['reviewer bury note']
        C_reviewer_card_info_shortcut = config['reviewer card info']
        C_reviewer_choice_1_shortcut = config['reviewer choice 1']
        C_reviewer_choice_2_shortcut = config['reviewer choice 2']
        C_reviewer_choice_3_shortcut = config['reviewer choice 3']
        C_reviewer_choice_4_shortcut = config['reviewer choice 4']
        C_reviewer_delete_note_shortcut = config['reviewer delete note']
        C_reviewer_edit_current_shortcut = config['reviewer edit current']
        C_reviewer_flip_card_1_shortcut = config['reviewer flip card 1']
        C_reviewer_flip_card_2_shortcut = config['reviewer flip card 2']
        C_reviewer_flip_card_3_shortcut = config['reviewer flip card 3']
        C_reviewer_mark_card_shortcut = config['reviewer mark card']
        C_reviewer_more_options_shortcut = config['reviewer more options']
        C_reviewer_options_menu_shortcut = config['reviewer options menu']
        C_reviewer_pause_audio_shortcut = config['reviewer pause audio']
        C_reviewer_play_recorded_voice_shortcut = config['reviewer play recorded voice']
        C_reviewer_previous_card_info_shortcut = config['reviewer previous card info']
        C_reviewer_record_voice_shortcut = config['reviewer record voice']
        C_reviewer_replay_audio_1_shortcut = config['reviewer replay audio 1']
        C_reviewer_replay_audio_2_shortcut = config['reviewer replay audio 2']
        C_reviewer_seek_backward_shortcut = config['reviewer seek backward']
        C_reviewer_seek_forward_shortcut = config['reviewer seek forward']
        C_reviewer_set_due_date_shortcut = config['reviewer set due date']
        C_reviewer_set_flag_0_shortcut = config['reviewer set flag 0']
        C_reviewer_set_flag_1_shortcut = config['reviewer set flag 1']
        C_reviewer_set_flag_2_shortcut = config['reviewer set flag 2']
        C_reviewer_set_flag_3_shortcut = config['reviewer set flag 3']
        C_reviewer_set_flag_4_shortcut = config['reviewer set flag 4']
        C_button_colors = config[' ^Button Colors']
        C_reviewer_suspend_card_shortcut = config['reviewer suspend card']
        C_reviewer_suspend_note_shortcut = config['reviewer suspend note']
        C_window_browser_add_note_shortcut = config['window_browser add note']
        C_window_browser_add_tag_shortcut = config['window_browser add tag']
        C_window_browser_change_deck_shortcut = config['window_browser change deck']
        C_window_browser_change_note_type_shortcut = config['window_browser change note type']
        C_window_browser_clear_unused_tags_shortcut = config['window_browser clear unused tags']
        C_window_browser_close_shortcut = config['window_browser close']
        C_window_browser_delete_shortcut = config['window_browser delete']
        C_window_browser_filter_shortcut = config['window_browser filter']
        C_window_browser_find_shortcut = config['window_browser find']
        C_window_browser_find_and_replace_shortcut = config['window_browser find and replace']
        C_window_browser_find_duplicates_shortcut = config['window_browser find duplicates']
        C_window_browser_first_card_shortcut = config['window_browser first card']
        C_window_browser_flag_blue_shortcut = config['window_browser flag_blue']
        C_window_browser_flag_green_shortcut = config['window_browser flag_green']
        C_window_browser_flag_orange_shortcut = config['window_browser flag_orange']
        C_window_browser_flag_red_shortcut = config['window_browser flag_red']
        C_window_browser_goto_card_list_shortcut = config['window_browser goto card list']
        C_window_browser_goto_next_note_shortcut = config['window_browser goto next note']
        C_window_browser_goto_note_shortcut = config['window_browser goto note']
        C_window_browser_goto_previous_note_shortcut = config['window_browser goto previous note']
        C_window_browser_goto_sidebar_shortcut = config['window_browser goto sidebar']
        C_window_browser_info_shortcut = config['window_browser info']
        C_window_browser_invert_selection_shortcut = config['window_browser invert selection']
        C_window_browser_last_card_shortcut = config['window_browser last card']
        C_window_browser_manage_note_types_shortcut = config['window_browser manage note types']
        C_window_browser_preview_shortcut = config['window_browser preview']
        C_window_browser_remove_current_filter_shortcut = config['window_browser _remove current filter']
        C_window_browser_remove_tag_shortcut = config['window_browser remove tag']
        C_window_browser_reposition_shortcut = config['window_browser reposition']
        C_window_browser_reschedule_shortcut = config['window_browser reschedule']
        C_window_browser_save_current_filter_shortcut = config['window_browser save current filter']
        C_window_browser_select_all_shortcut = config['window_browser select all']
        C_window_browser_select_notes_shortcut = config['window_browser select notes']
        C_window_browser_sidebar_search_shortcut = config['window_browser sidebar search']
        C_window_browser_sidebar_select_shortcut = config['window_browser sidebar select']
        C_window_browser_suspend_shortcut = config['window_browser suspend']
        C_window_browser_toggle_mark_shortcut = config['window_browser toggle mark']
        C_window_browser_undo_shortcut = config['window_browser undo']
        C_Ω_enable_conflict_warning_shortcut = config['Ω enable conflict warning']
        C_Ω_enable_editor_shortcut = config['Ω enable editor']
        C_Ω_enable_m_toolbox_shortcut = config['Ω enable m_toolbox']
        C_Ω_enable_main_shortcut = config['Ω enable main']
        C_Ω_enable_reviewer_shortcut = config['Ω enable reviewer']
        C_Ω_enable_window_browser_shortcut = config['Ω enable window_browser']
        C_color1_shortcut_shortcut = config['keys'][0][1]
        C_color2_shortcut_shortcut = config['keys'][1][1]
        C_color3_shortcut_shortcut = config['keys'][2][1]
        C_color4_shortcut_shortcut = config['keys'][3][1]
        C_color5_shortcut_shortcut = config['keys'][4][1]
        C_color6_shortcut_shortcut = config['keys'][5][1]
        C_color1_color_shortcut = config['keys'][0][0]
        C_color2_color_shortcut = config['keys'][1][0]
        C_color3_color_shortcut = config['keys'][2][0]
        C_color4_color_shortcut = config['keys'][3][0]
        C_color5_color_shortcut = config['keys'][4][0]
        C_color6_color_shortcut = config['keys'][5][0]
        C_deck_rename_shortcut = config['deck_rename']
        C_deck_options_shortcut = config['deck_options']
        C_deck_export_shortcut = config['deck_export']
        C_deck_delete_shortcut = config['deck_delete']
        C_deck_create_sub_deck_shortcut = config['deck_create_sub_deck']
        C_deck_move_shortcut = config['deck_move']
        C_deck_overview_shortcut = config['deck_overview']
        C_deck_unbury_shortcut = config['deck_unbury']
        C_deck_filter_shortcut = config['deck_filter']
        C_deck_custom_shortcut = config['deck_custom']
        C_deck_rebuild_f_deck_shortcut = config['deck_rebuild_f_deck']
        C_deck_empty_shortcut = config['deck_empty']

        try:
            config = mw.addonManager.getConfig("444444441136455830")
            C_Button_Skip_Button_shortcut = config['Button_ Shortcut_ Skip Button']
            C_Button_Info_Button_shortcut = config['Button_ Shortcut_ Info Button']
            C_Button_Undo_Button_shortcut = config['Button_ Shortcut_ Undo Button']
            C_show_skipped_shortcut = config['Button_ Shortcut_ Show Skipped Button']
        except:
            C_Button_Skip_Button_shortcut = "שגיאה"
            C_Button_Info_Button_shortcut = "שגיאה"
            C_Button_Undo_Button_shortcut = "שגיאה"
            C_show_skipped_shortcut = "שגיאה"

        try:
            config = mw.addonManager.getConfig(DEFER_ADDON_FOLDER)
            C_Button_Defer_Button_shortcut = config['hotkey']
        except:
            C_Button_Defer_Button_shortcut = "שגיאה"

        # try:
        try:
            config = mw.addonManager.getConfig("88ערוך שדה במהלך סקירה")
            C_qforec1_shortcut = config["special_formatting"]['צבע טקסט 1']['shortcut']
            C_qforec2_shortcut = config["special_formatting"]['צבע טקסט 2']['shortcut']
            C_qforec3_shortcut = config["special_formatting"]['צבע טקסט 3']['shortcut']
            C_qforec4_shortcut = config["special_formatting"]['צבע טקסט 4']['shortcut']
            C_qforec5_shortcut = config["special_formatting"]['צבע טקסט 5']['shortcut']
            C_qforec6_shortcut = config["special_formatting"]['צבע טקסט 6']['shortcut']
            C_Qccolor1_shortcut = config["special_formatting"]['צבע טקסט 1']['arg']['value']
            C_Qccolor2_shortcut = config["special_formatting"]['צבע טקסט 2']['arg']['value']
            C_Qccolor3_shortcut = config["special_formatting"]['צבע טקסט 3']['arg']['value']
            C_Qccolor4_shortcut = config["special_formatting"]['צבע טקסט 4']['arg']['value']
            C_Qccolor5_shortcut = config["special_formatting"]['צבע טקסט 5']['arg']['value']
            C_Qccolor6_shortcut = config["special_formatting"]['צבע טקסט 6']['arg']['value']
            C_Qbold_shortcut = config["special_formatting"]['הדגש טקסט']['shortcut']
            C_Qindent_shortcut = config["special_formatting"]['הגדל הזחה']['shortcut']
            C_Qoutdent_shortcut = config["special_formatting"]['הקטן הזחה']['shortcut']
            C_QjustifyCenter_shortcut = config["special_formatting"]['יישור למרכז']['shortcut']
            C_QjustifyFull_shortcut = config["special_formatting"]['יישור לשני הצדדים']['shortcut']
            C_QjustifyLeft_shortcut = config["special_formatting"]['יישור לשמאל']['shortcut']
            C_QjustifyRight_shortcut = config["special_formatting"]['יישור לימין']['shortcut']
            C_QinsertOrderedList_shortcut = config["special_formatting"]['הפוך לרשימה']['shortcut']
            C_QinsertUnorderedList_shortcut = config["special_formatting"]['בטל רשימה']['shortcut']
            C_QremoveFormat_shortcut = config["special_formatting"]['הסר עיצוב']['shortcut']
            C_QstrikeThrough_shortcut = config["special_formatting"]['קו באמצע אות']['shortcut']
            C_Qsubscript_shortcut = config["special_formatting"]['טקסט תחתון']['shortcut']
            C_Qsuperscript_shortcut = config["special_formatting"]['טקסט עליון']['shortcut']
            C_review_fontsize_shortcut = config['reviewer_size_shortcut']
            C_review_fontfamily_shortcut = config['reviewer_font_shortcut']

        except Exception as e:
            C_qforec1_shortcut = "שגיאה"
            C_qforec2_shortcut = "שגיאה"
            C_qforec3_shortcut = "שגיאה"
            C_qforec4_shortcut = "שגיאה"
            C_qforec5_shortcut = "שגיאה"
            C_qforec6_shortcut = "שגיאה"
            C_Qccolor1_shortcut = "שגיאה"
            C_Qccolor2_shortcut = "שגיאה"
            C_Qccolor3_shortcut = "שגיאה"
            C_Qccolor4_shortcut = "שגיאה"
            C_Qccolor5_shortcut = "שגיאה"
            C_Qccolor6_shortcut = "שגיאה"
            C_Qbold_shortcut = "שגיאה"
            C_Qindent_shortcut = "שגיאה"
            C_Qoutdent_shortcut = "שגיאה"
            C_QjustifyCenter_shortcut = "שגיאה"
            C_QjustifyFull_shortcut = "שגיאה"
            C_QjustifyLeft_shortcut = "שגיאה"
            C_QjustifyRight_shortcut = "שגיאה"
            C_QinsertOrderedList_shortcut = "שגיאה"
            C_QinsertUnorderedList_shortcut = "שגיאה"
            C_QremoveFormat_shortcut = "שגיאה"
            C_QstrikeThrough_shortcut = "שגיאה"
            C_Qsubscript_shortcut = "שגיאה"
            C_Qsuperscript_shortcut = "שגיאה"
            C_review_fontsize_shortcut = "שגיאה"
            C_review_fontfamily_shortcut = "שגיאה"

        try:
            config = mw.addonManager.getConfig("99תזמון_מחדש")
            C_resched_addon_shortcut = config["access_dialog_from_reviewer"]
        except:
            C_resched_addon_shortcut = "שגיאה"

        try:
            config = mw.addonManager.getConfig("1566569834")
            C_hide_ans_shortcut = config["shortcut"]
        except:
            C_hide_ans_shortcut = "שגיאה"

        try:
            config = mw.addonManager.getConfig("1966460736")
            C_remove_cloze = config["hotkey"]
        except:
            C_remove_cloze = "שגיאה"

        try:
            config = mw.addonManager.getConfig("CTRLF5_to_Refresh_the_Browser")
            C_browser_refresh_shortcut = config["ShortCut"]
        except:
            C_browser_refresh_shortcut = "שגיאה"

        try:
            config = mw.addonManager.getConfig("00000000הגדלת_גופן")
            C_editor_fontfamily_shortcut = config['font_Shortcut']
            C_editor_fontsize_shortcut = config['size_Shortcut']
        except:
            C_editor_fontsize_shortcut = "שגיאה"
            C_editor_fontfamily_shortcut = "שגיאה"



    all_sc = [C_style_mainScreenButtons, C_keys,
              # C_skip_shortcut, C_info_shortcut, C_undo_shortcut,
              C_button_colors,
              C_editor_add_card_close_window_shortcut, C_editor_add_media_shortcut, C_editor_bold_shortcut,
              C_editor_card_layout_shortcut, C_editor_change_col_shortcut, C_editor_change_deck_shortcut,
              C_editor_change_note_type_shortcut, C_editor_cloze_shortcut, C_clozer_shortcut, C_clozus_shortcut,
              C_clozenoincrement_shortcut, C_editor_confirm_add_card_shortcut, C_editor_focus_tags_shortcut,
              C_editor_foreground_shortcut, C_editor_italic_shortcut, C_editor_record_sound_shortcut,
              C_editor_remove_format_shortcut, C_editor_subscript_shortcut, C_editor_superscript_shortcut,
              C_editor_toggle_sticky_all_shortcut, C_editor_toggle_sticky_current_shortcut,
              C_editor_underline_shortcut, C__add_shortcut, C__browse_shortcut, C__deckbrowser_shortcut,
              C__stats_shortcut, C__study_shortcut, C__sync_shortcut, C_toolbox__duplicates_shortcut,
              C_toolbox_addons_shortcut, C_toolbox_create_filtered_deck_shortcut, C_toolbox_export_shortcut,
              C_toolbox_import_shortcut, C_toolbox_preferences_shortcut, C_toolbox_quit_shortcut,
              C_toolbox_study_shortcut, C_toolbox_switch_profile_shortcut, C_toolbox_undo_shortcut,
              C_reviewer_bury_card_shortcut, C_reviewer_bury_note_shortcut, C_reviewer_card_info_shortcut,
              C_reviewer_choice_1_shortcut, C_reviewer_choice_2_shortcut, C_reviewer_choice_3_shortcut,
              C_reviewer_choice_4_shortcut, C_reviewer_delete_note_shortcut, C_reviewer_edit_current_shortcut,
              C_reviewer_flip_card_1_shortcut, C_reviewer_flip_card_2_shortcut, C_reviewer_flip_card_3_shortcut,
              C_reviewer_mark_card_shortcut, C_reviewer_more_options_shortcut, C_reviewer_options_menu_shortcut,
              C_reviewer_pause_audio_shortcut, C_reviewer_play_recorded_voice_shortcut,
              C_reviewer_previous_card_info_shortcut, C_reviewer_record_voice_shortcut,
              C_reviewer_replay_audio_1_shortcut, C_reviewer_replay_audio_2_shortcut,
              C_reviewer_seek_backward_shortcut, C_reviewer_seek_forward_shortcut,
              C_reviewer_set_due_date_shortcut, C_reviewer_set_flag_0_shortcut, C_reviewer_set_flag_2_shortcut,
              C_reviewer_set_flag_1_shortcut, C_reviewer_set_flag_4_shortcut, C_reviewer_set_flag_3_shortcut,
              C_reviewer_suspend_card_shortcut, C_reviewer_suspend_note_shortcut,
              C_window_browser_add_note_shortcut, C_window_browser_add_tag_shortcut,
              C_window_browser_change_deck_shortcut, C_window_browser_change_note_type_shortcut,
              C_window_browser_clear_unused_tags_shortcut, C_window_browser_close_shortcut,
              C_window_browser_delete_shortcut, C_window_browser_filter_shortcut, C_window_browser_find_shortcut,
              C_window_browser_find_and_replace_shortcut, C_window_browser_find_duplicates_shortcut,
              C_window_browser_first_card_shortcut, C_window_browser_flag_blue_shortcut,
              C_window_browser_flag_green_shortcut, C_window_browser_flag_orange_shortcut,
              C_window_browser_flag_red_shortcut, C_window_browser_goto_card_list_shortcut,
              C_window_browser_goto_next_note_shortcut, C_window_browser_goto_note_shortcut,
              C_window_browser_goto_previous_note_shortcut, C_window_browser_goto_sidebar_shortcut,
              C_window_browser_info_shortcut, C_window_browser_invert_selection_shortcut,
              C_window_browser_last_card_shortcut, C_window_browser_manage_note_types_shortcut,
              C_window_browser_preview_shortcut, C_window_browser_remove_current_filter_shortcut,
              C_window_browser_remove_tag_shortcut, C_window_browser_reposition_shortcut,
              C_window_browser_reschedule_shortcut, C_window_browser_save_current_filter_shortcut,
              C_window_browser_select_all_shortcut, C_window_browser_select_notes_shortcut,
              C_window_browser_sidebar_search_shortcut, C_window_browser_sidebar_select_shortcut,
              C_window_browser_suspend_shortcut, C_window_browser_toggle_mark_shortcut,
              C_window_browser_undo_shortcut, C_Ω_enable_conflict_warning_shortcut, C_Ω_enable_editor_shortcut,
              C_Ω_enable_m_toolbox_shortcut, C_Ω_enable_main_shortcut, C_Ω_enable_reviewer_shortcut,
              C_Ω_enable_window_browser_shortcut, C_color1_shortcut_shortcut, C_color2_shortcut_shortcut,
              C_color3_shortcut_shortcut, C_color4_shortcut_shortcut, C_color5_shortcut_shortcut,
              C_color6_shortcut_shortcut, C_color1_color_shortcut, C_color2_color_shortcut,
              C_color3_color_shortcut, C_color4_color_shortcut, C_color5_color_shortcut, C_color6_color_shortcut,
              C_Button_Skip_Button_shortcut, C_Button_Info_Button_shortcut, C_Button_Undo_Button_shortcut,
              C_Button_Defer_Button_shortcut, C_qforec1_shortcut, C_qforec2_shortcut, C_qforec3_shortcut,
              C_qforec4_shortcut, C_qforec5_shortcut, C_qforec6_shortcut, C_Qccolor1_shortcut, C_Qccolor2_shortcut,
              C_Qccolor3_shortcut, C_Qccolor4_shortcut, C_Qccolor5_shortcut, C_Qccolor6_shortcut, C_Qbold_shortcut,
              C_Qindent_shortcut, C_QjustifyCenter_shortcut, C_QjustifyFull_shortcut, C_QjustifyLeft_shortcut,
              C_QjustifyRight_shortcut, C_QinsertOrderedList_shortcut, C_Qoutdent_shortcut,
              C_QremoveFormat_shortcut, C_QstrikeThrough_shortcut, C_Qsubscript_shortcut, C_Qsuperscript_shortcut,
              C_QinsertUnorderedList_shortcut, C_create_deck_shortcut, C_hide_ans_shortcut,
              C_resched_addon_shortcut, C_show_skipped_shortcut, C_deck_rename_shortcut, C_deck_options_shortcut,
              C_deck_export_shortcut, C_deck_delete_shortcut, C_deck_create_sub_deck_shortcut,
              C_deck_move_shortcut, C_deck_overview_shortcut, C_deck_unbury_shortcut, C_deck_filter_shortcut,
              C_deck_custom_shortcut, C_deck_rebuild_f_deck_shortcut, C_deck_empty_shortcut, C_remove_cloze]
    for sc in all_sc:
        current.append(str(sc).upper())


class GetShortcut(QDialog):
    def __init__(self, parent, button_variable):
        QDialog.__init__(self, parent=parent)
        self.parent = parent
        self.button_variable = button_variable
        # // when recording a shortcut, there is 0 active (pushed) key at first | by pressing each key, this increases by +1
        self.active = 0
        # // and the state of all the accepted keys on the keyboard is "False" | by pressing each key, the state for that button changes to "True"
        self.ctrl = False
        self.alt = False
        self.shift = False
        self.f1 = False
        self.f2 = False
        self.f3 = False
        self.f4 = False
        self.f5 = False
        self.f3 = False
        self.f6 = False
        self.f7 = False
        self.f8 = False
        self.f9 = False
        self.f10 = False
        self.f11 = False
        self.f12 = False
        self.extra = None
        self.getShortcutWindow()

    def getShortcutWindow(self):

        # showInfo(str(current))
        # // Sets up the screen that asks you to press the shortcut you want to assign
        text = QLabel('<div style="font-size: 15px">לחץ על צירוף המקשים הרצוי...</div>')
        mainLayout = QVBoxLayout()
        mainLayout.addWidget(text)
        self.setLayout(mainLayout)
        self.setWindowTitle('קליטת מקשי קיצור')

    def keyPressEvent(self, evt):
        # // increases the active keys count upon pressing each key
        self.active += 1
        # // limits the allowed keys to keyboard keys
        if evt.key() > 30 and evt.key() < 127:
            self.extra = chr(evt.key())
        # // stores the pressed key in a variable so we could later add it in a list and use it as a key combination
        elif evt.key() == Qt.Key.Key_Control:
            self.ctrl = True
        elif evt.key() == Qt.Key.Key_Alt:
            self.alt = True
        elif evt.key() == Qt.Key.Key_Shift:
            self.shift = True
        elif evt.key() == Qt.Key.Key_F1:
            self.f1 = True
        elif evt.key() == Qt.Key.Key_F2:
            self.f2 = True
        elif evt.key() == Qt.Key.Key_F3:
            self.f3 = True
        elif evt.key() == Qt.Key.Key_F4:
            self.f4 = True
        elif evt.key() == Qt.Key.Key_F5:
            self.f5 = True
        elif evt.key() == Qt.Key.Key_F6:
            self.f6 = True
        elif evt.key() == Qt.Key.Key_F7:
            self.f7 = True
        elif evt.key() == Qt.Key.Key_F8:
            self.f8 = True
        elif evt.key() == Qt.Key.Key_F9:
            self.f9 = True
        elif evt.key() == Qt.Key.Key_F10:
            self.f10 = True
        elif evt.key() == Qt.Key.Key_F11:
            self.f11 = True
        elif evt.key() == Qt.Key.Key_F12:
            self.f12 = True
        else:
            if evt.key() != Qt.Key.Key_Escape and \
                    evt.key() != Qt.Key.Key_Tab and \
                    evt.key() != Qt.Key.Key_Backspace and \
                    evt.key() != Qt.Key.Key_Enter and \
                    evt.key() != Qt.Key.Key_Return and \
                    evt.key() != Qt.Key.Key_Insert and \
                    evt.key() != Qt.Key.Key_Delete and \
                    evt.key() != Qt.Key.Key_Pause and \
                    evt.key() != Qt.Key.Key_Home and \
                    evt.key() != Qt.Key.Key_Left and \
                    evt.key() != Qt.Key.Key_Up and \
                    evt.key() != Qt.Key.Key_Right and \
                    evt.key() != Qt.Key.Key_Down and \
                    evt.key() != Qt.Key.Key_PageUp and \
                    evt.key() != Qt.Key.Key_PageDown and \
                    evt.key() != Qt.Key.Key_CapsLock and \
                    evt.key() != Qt.Key.Key_NumLock:
                self.extra = chr(evt.key())

    def keyReleaseEvent(self, evt):
        # // reduces the number of held keys upon releasing each key
        self.active -= 1
        if not (
                self.f1 or self.f2 or self.f3 or self.f4 or self.f5 or self.f6 or self.f7 or self.f8 or self.f9 or self.f10 or self.f11 or self.f12):
            if not self.extra:
                showInfo("מקש זה אינו יכול לשמש כמקש קיצור. נסה אפשרות אחרת.", title="מקש קיצור")
                self.alt = False
                self.shift = False
                self.ctrl = False
                self.extra = None
                self.active = 0
                evt = False
                combination = []
                return

        # // the (empty) list for storing keys and then turning them into a shortcut
        combination = []
        if self.ctrl:
            combination.append("Ctrl")
        if self.shift:
            combination.append("Shift")
        if self.alt:
            combination.append("Alt")
        if self.f1:
            combination.append("F1")
        if self.f2:
            combination.append("F2")
        if self.f3:
            combination.append("F3")
        if self.f4:
            combination.append("F4")
        if self.f5:
            combination.append("F5")
        if self.f6:
            combination.append("F6")
        if self.f7:
            combination.append("F7")
        if self.f8:
            combination.append("F8")
        if self.f9:
            combination.append("F9")
        if self.f10:
            combination.append("F10")
        if self.f11:
            combination.append("F11")
        if self.f12:
            combination.append("F12")
        if self.extra:
            combination.append(self.extra)
        combination = "+".join(combination)
        # // preventing users from assigning a defauls Anki shortcut to something else | to avoid conflicts and stuff :|
        # if combination in ["E", " ", "F5", "Ctrl+1", "Ctrl+2", "Ctrl+3", "Ctrl+4", "Shift+*", "=", "-", "Shift+!", "Shift+@", "Ctrl+Delete", "V", "Shift+V", "O", "1", "2", "3", "4", "5", "6", "7", "T", "Y", "A", "S", "D", "F", "B", "/", "F1", "Ctrl+Q", "Ctrl+E", "Ctrl+P", "Ctrl+Shift+I", "Ctrl+Shift+P", "Ctrl+Shift+A", "Ctrl+Shift+:", "Ctrl+Shif+N", "Ctrl+Z"]:
        if str(combination).upper() in current:
            #        if combination == "E":
            #            showInfo("\"E\" is default Anki shortcut for \"Edit Current Card\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == " ":
            #            showInfo("\"Space Bar\" is default Anki shortcut for \"Show Answer\" or \"Default Review Button\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "F5":
            #            showInfo("\"F5\" is default Anki shortcut for \"Replay Audio\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+1":
            #            showInfo("\"Ctrl+1\" is default Anki shortcut for \"Set Red Flag\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+2":
            #            showInfo("\"Ctrl+2\" is default Anki shortcut for \"Set Orange Flag\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+3":
            #            showInfo("\"Ctrl+3\" is default Anki shortcut for \"Set Green Flag\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+4":
            #            showInfo("\"Ctrl+4\" is default Anki shortcut for \"Set Blue Flag\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Shift+*":
            #            showInfo("\"*\" is default Anki shortcut for \"Mark Current Card\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "=":
            #            showInfo("\"=\" is default Anki shortcut for \"Bury Note\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "-":
            #            showInfo("\"-\" is default Anki shortcut for \"Bury Current Card\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Shift+!":
            #            showInfo("\"!\" is default Anki shortcut for \"Suspend Note\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Shift+@":
            #            showInfo("\"@\" is default Anki shortcut for \"Suspend Current Card\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Delete":
            #            showInfo("\"Ctrl+Delete\" is default Anki shortcut for \"Delete Note\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "V":
            #            showInfo("\"V\" is default Anki shortcut for \"Replay Audio\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Shift+V":
            #            showInfo("\"Shift+V\" is default Anki shortcut for \"Record Voice\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "O":
            #            showInfo("\"O\" is default Anki shortcut for \"Options\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "1":
            #            showInfo("\"1\" is default Anki shortcut for \"Answer with ease 1 (Again)\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "2":
            #            showInfo("\"2\" is default Anki shortcut for \"Answer with ease 2 (usually Hard)\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "3":
            #            showInfo("\"3\" is default Anki shortcut for \"Answer with ease 3 (usually Good)\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "4":
            #            showInfo("\"4\" is default Anki shortcut for \"Answer with ease 4 (Easy)\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "5":
            #            showInfo("\"5\" is default Anki shortcut for \"Puase Audio\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "6":
            #            showInfo("\"6\" is default Anki shortcut for \"Seek Backward\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "7":
            #            showInfo("\"7\" is default Anki shortcut for \"Seek Forward\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "T":
            #            showInfo("\"T\" is default Anki shortcut for \"Stats\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Y":
            #            showInfo("\"Y\" is default Anki shortcut for \"Sync\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "A":
            #            showInfo("\"A\" is default Anki shortcut for \"Add Cards\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "S":
            #            showInfo("\"S\" is default Anki shortcut for \"Toggle Study Current Deck\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "D":
            #            showInfo("\"D\" is default Anki shortcut for \"Decks View\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "F":
            #            showInfo("\"F\" is default Anki shortcut for \"Create Filtered Deck\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "B":
            #            showInfo("\"B\" is default Anki shortcut for \"Browse\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "/":
            #            showInfo("\"/\" is default Anki shortcut for \"Study Deck\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "F1":
            #            showInfo("\"F1\" is default Anki shortcut for \"Open Guide (Anki Manual)\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Q":
            #            showInfo("\"Ctrl+Q\" is default Anki shortcut for \"Exit\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+E":
            #            showInfo("\"Ctrl+E\" is default Anki shortcut for \"Export\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+P":
            #            showInfo("\"Ctrl+P\" is default Anki shortcut for \"Preferences\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+I":
            #            showInfo("\"Ctrl+Shift+I\" is default Anki shortcut for \"Import\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+P":
            #            showInfo("\"Ctrl+Shift+P\" is default Anki shortcut for \"Swith Profile\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+A":
            #            showInfo("\"Ctrl+Shift+A\" is default Anki shortcut for \"Add-ons\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+:":
            #            showInfo("\"Ctrl+Shift+:\" is default Anki shortcut for \"Debug Console\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+N":
            #            showInfo("\"Ctrl+Shift+N\" is default Anki shortcut for \"Manage Note Types\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "Ctrl+Shift+Z":
            #            showInfo("\"Ctrl+Shift+Z\" is default Anki shortcut for \"Undo\" You can't use this shortcut.", type="warning", title="מקש קיצור")
            #        if combination == "help":
            #            showInfo("What do you need help for?")
            showInfo(
                "שים לב! מקש זה משמש כמקש קיצור עבור הגדרה אחרת באנקי ויתכן ויגרום לשיבוש.<br> במידה והקיצור לא יעבוד נסה קיצור אחר או שנה את ההגדרה הסותרת.")
        #        self.ctrl = False
        #        self.alt = False
        #        self.shift = False
        #        self.extra = None
        #        self.f1 = False
        #        self.f5 = False
        #        self.active = 0
        #        combination = []
        #        return
        self.parent.updateShortcut(self.button_variable, combination)
        self.close()


class SettingsMenu(QDialog):
    refreshConfig()
    addon_path = dirname(__file__)
    images = join(addon_path, 'images')
    begin = "<div style='font-size: 14px'>"
    end = "</div>"
    # info_shortcut = C_info_shortcut
    # skip_shortcut = C_skip_shortcut
    # undo_shortcut = C_undo_shortcut
    editor_add_card_close_window = C_editor_add_card_close_window_shortcut
    editor_add_media = C_editor_add_media_shortcut
    editor_bold = C_editor_bold_shortcut
    editor_card_layout = C_editor_card_layout_shortcut
    editor_change_col = C_editor_change_col_shortcut
    editor_change_deck = C_editor_change_deck_shortcut
    editor_change_note_type = C_editor_change_note_type_shortcut
    editor_cloze = C_editor_cloze_shortcut
    clozer = C_clozer_shortcut
    clozus = C_clozus_shortcut
    clozenoincrement = C_clozenoincrement_shortcut
    editor_confirm_add_card = C_editor_confirm_add_card_shortcut
    editor_focus_tags = C_editor_focus_tags_shortcut
    editor_foreground = C_editor_foreground_shortcut
    editor_italic = C_editor_italic_shortcut
    editor_record_sound = C_editor_record_sound_shortcut
    editor_remove_format = C_editor_remove_format_shortcut
    editor_subscript = C_editor_subscript_shortcut
    editor_superscript = C_editor_superscript_shortcut
    editor_toggle_sticky_all = C_editor_toggle_sticky_all_shortcut
    editor_toggle_sticky_current = C_editor_toggle_sticky_current_shortcut
    editor_underline = C_editor_underline_shortcut
    _add = C__add_shortcut
    _browse = C__browse_shortcut
    _deckbrowser = C__deckbrowser_shortcut
    _stats = C__stats_shortcut
    _study = C__study_shortcut
    _sync = C__sync_shortcut
    toolbox__duplicates = C_toolbox__duplicates_shortcut
    toolbox_addons = C_toolbox_addons_shortcut
    toolbox_create_filtered_deck = C_toolbox_create_filtered_deck_shortcut
    toolbox_export = C_toolbox_export_shortcut
    toolbox_import = C_toolbox_import_shortcut
    toolbox_preferences = C_toolbox_preferences_shortcut
    toolbox_quit = C_toolbox_quit_shortcut
    #   toolbox_see_documentation = C_toolbox_see_documentation_shortcut
    toolbox_study = C_toolbox_study_shortcut
    toolbox_switch_profile = C_toolbox_switch_profile_shortcut
    toolbox_undo = C_toolbox_undo_shortcut
    reviewer_bury_card = C_reviewer_bury_card_shortcut
    reviewer_bury_note = C_reviewer_bury_note_shortcut
    reviewer_card_info = C_reviewer_card_info_shortcut
    reviewer_choice_1 = C_reviewer_choice_1_shortcut
    reviewer_choice_2 = C_reviewer_choice_2_shortcut
    reviewer_choice_3 = C_reviewer_choice_3_shortcut
    reviewer_choice_4 = C_reviewer_choice_4_shortcut
    reviewer_delete_note = C_reviewer_delete_note_shortcut
    reviewer_edit_current = C_reviewer_edit_current_shortcut
    reviewer_flip_card_1 = C_reviewer_flip_card_1_shortcut
    reviewer_flip_card_2 = C_reviewer_flip_card_2_shortcut
    reviewer_flip_card_3 = C_reviewer_flip_card_3_shortcut
    reviewer_mark_card = C_reviewer_mark_card_shortcut
    reviewer_more_options = C_reviewer_more_options_shortcut
    reviewer_options_menu = C_reviewer_options_menu_shortcut
    reviewer_pause_audio = C_reviewer_pause_audio_shortcut
    reviewer_play_recorded_voice = C_reviewer_play_recorded_voice_shortcut
    reviewer_previous_card_info = C_reviewer_previous_card_info_shortcut
    reviewer_record_voice = C_reviewer_record_voice_shortcut
    reviewer_replay_audio_1 = C_reviewer_replay_audio_1_shortcut
    reviewer_replay_audio_2 = C_reviewer_replay_audio_2_shortcut
    reviewer_seek_backward = C_reviewer_seek_backward_shortcut
    reviewer_seek_forward = C_reviewer_seek_forward_shortcut
    reviewer_set_due_date = C_reviewer_set_due_date_shortcut
    reviewer_set_flag_0 = C_reviewer_set_flag_0_shortcut
    reviewer_set_flag_2 = C_reviewer_set_flag_2_shortcut
    reviewer_set_flag_1 = C_reviewer_set_flag_1_shortcut
    reviewer_set_flag_4 = C_reviewer_set_flag_4_shortcut
    reviewer_set_flag_3 = C_reviewer_set_flag_3_shortcut
    reviewer_suspend_card = C_reviewer_suspend_card_shortcut
    reviewer_suspend_note = C_reviewer_suspend_note_shortcut
    window_browser_add_note = C_window_browser_add_note_shortcut
    window_browser_add_tag = C_window_browser_add_tag_shortcut
    window_browser_change_deck = C_window_browser_change_deck_shortcut
    window_browser_change_note_type = C_window_browser_change_note_type_shortcut
    window_browser_clear_unused_tags = C_window_browser_clear_unused_tags_shortcut
    window_browser_close = C_window_browser_close_shortcut
    window_browser_delete = C_window_browser_delete_shortcut
    window_browser_filter = C_window_browser_filter_shortcut
    window_browser_find = C_window_browser_find_shortcut
    window_browser_find_and_replace = C_window_browser_find_and_replace_shortcut
    window_browser_find_duplicates = C_window_browser_find_duplicates_shortcut
    window_browser_first_card = C_window_browser_first_card_shortcut
    window_browser_flag_blue = C_window_browser_flag_blue_shortcut
    window_browser_flag_green = C_window_browser_flag_green_shortcut
    window_browser_flag_orange = C_window_browser_flag_orange_shortcut
    window_browser_flag_red = C_window_browser_flag_red_shortcut
    window_browser_goto_card_list = C_window_browser_goto_card_list_shortcut
    window_browser_goto_next_note = C_window_browser_goto_next_note_shortcut
    window_browser_goto_note = C_window_browser_goto_note_shortcut
    window_browser_goto_previous_note = C_window_browser_goto_previous_note_shortcut
    window_browser_goto_sidebar = C_window_browser_goto_sidebar_shortcut
    window_browser_info = C_window_browser_info_shortcut
    window_browser_invert_selection = C_window_browser_invert_selection_shortcut
    window_browser_last_card = C_window_browser_last_card_shortcut
    window_browser_manage_note_types = C_window_browser_manage_note_types_shortcut
    window_browser_preview = C_window_browser_preview_shortcut
    window_browser_remove_current_filter = C_window_browser_remove_current_filter_shortcut
    window_browser_remove_tag = C_window_browser_remove_tag_shortcut
    window_browser_reposition = C_window_browser_reposition_shortcut
    window_browser_reschedule = C_window_browser_reschedule_shortcut
    window_browser_save_current_filter = C_window_browser_save_current_filter_shortcut
    window_browser_select_all = C_window_browser_select_all_shortcut
    window_browser_select_notes = C_window_browser_select_notes_shortcut
    window_browser_sidebar_search = C_window_browser_sidebar_search_shortcut
    window_browser_sidebar_select = C_window_browser_sidebar_select_shortcut
    window_browser_suspend = C_window_browser_suspend_shortcut
    window_browser_toggle_mark = C_window_browser_toggle_mark_shortcut
    window_browser_undo = C_window_browser_undo_shortcut
    color1_shortcut = C_color1_shortcut_shortcut
    color2_shortcut = C_color2_shortcut_shortcut
    color3_shortcut = C_color3_shortcut_shortcut
    color4_shortcut = C_color4_shortcut_shortcut
    color5_shortcut = C_color5_shortcut_shortcut
    color6_shortcut = C_color6_shortcut_shortcut
    fore_color1 = C_color1_color_shortcut
    fore_color2 = C_color2_color_shortcut
    fore_color3 = C_color3_color_shortcut
    fore_color4 = C_color4_color_shortcut
    fore_color5 = C_color5_color_shortcut
    fore_color6 = C_color6_color_shortcut
    create_deck = C_create_deck_shortcut
    hide_ans = C_hide_ans_shortcut
    resched_addon = C_resched_addon_shortcut
    show_skipped = C_show_skipped_shortcut
    deck_rename = C_deck_rename_shortcut
    deck_options = C_deck_options_shortcut
    deck_export = C_deck_export_shortcut
    deck_delete = C_deck_delete_shortcut
    deck_create_sub_deck = C_deck_create_sub_deck_shortcut
    deck_move = C_deck_move_shortcut
    deck_overview = C_deck_overview_shortcut
    deck_unbury = C_deck_unbury_shortcut
    deck_filter = C_deck_filter_shortcut
    deck_custom = C_deck_custom_shortcut
    deck_rebuild_f_deck = C_deck_rebuild_f_deck_shortcut
    deck_empty = C_deck_empty_shortcut

    Button_Skip_Button = C_Button_Skip_Button_shortcut
    Button_Info_Button = C_Button_Info_Button_shortcut
    Button_Undo_Button = C_Button_Undo_Button_shortcut

    Button_Defer_Button = C_Button_Defer_Button_shortcut

    qforec1 = C_qforec1_shortcut
    qforec2 = C_qforec2_shortcut
    qforec3 = C_qforec3_shortcut
    qforec4 = C_qforec4_shortcut
    qforec5 = C_qforec5_shortcut
    qforec6 = C_qforec6_shortcut
    Qccolor1 = C_Qccolor1_shortcut
    Qccolor2 = C_Qccolor2_shortcut
    Qccolor3 = C_Qccolor3_shortcut
    Qccolor4 = C_Qccolor4_shortcut
    Qccolor5 = C_Qccolor5_shortcut
    Qccolor6 = C_Qccolor6_shortcut
    Qbold = C_Qbold_shortcut
    Qindent = C_Qindent_shortcut
    QjustifyCenter = C_QjustifyCenter_shortcut
    QjustifyFull = C_QjustifyFull_shortcut
    QjustifyLeft = C_QjustifyLeft_shortcut
    QjustifyRight = C_QjustifyRight_shortcut
    QinsertOrderedList = C_QinsertOrderedList_shortcut
    Qoutdent = C_Qoutdent_shortcut
    QremoveFormat = C_QremoveFormat_shortcut
    QstrikeThrough = C_QstrikeThrough_shortcut
    Qsubscript = C_Qsubscript_shortcut
    Qsuperscript = C_Qsuperscript_shortcut
    QinsertUnorderedList = C_QinsertUnorderedList_shortcut

    remove_cloze = C_remove_cloze
    browser_refresh = C_browser_refresh_shortcut
    review_fontsize = C_review_fontsize_shortcut
    review_fontfamily = C_review_fontfamily_shortcut
    editor_fontsize = C_editor_fontsize_shortcut
    editor_fontfamily = C_editor_fontfamily_shortcut

    def __init__(self, parent=None):
        super(SettingsMenu, self).__init__(parent)
        self.mainWindow()

    def mainWindow(self):
        images = self.images
        self.createFirstTab()
        self.createSecondTab()
        self.createFifthTab()
        self.createThirdTab()
        self.createFourthTab()
        self.loadCurrent()
        # buttonbox = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        # restoreDefaults = buttonbox.addButton("שחזר הגדרות ברירת מחדל", QDialogButtonBox.ButtonRole.ResetRole)
        # buttonbox.accepted.connect(self.onApplynotsave)
        # buttonbox.rejected.connect(self.reject)
        # buttonbox.rejected.connect(lambda: tooltip("השינויים בוטלו."))
        # restoreDefaults.clicked.connect(self.onRestoreDefaults)

        langlabel = QLabel(
            "● לפני הגדרת הקיצור בדוק אם המקלדת מכוונת לעברית או לאנגלית מכיון שהקיצור נקבע לפי השפה הנוכחית של המקלדת.")

        # // create tabs widget and adds each tab
        tabs = QTabWidget()
        tabs.addTab(self.tab1, "מסך ראשי")
        tabs.addTab(self.tab2, "מבחן")
        tabs.addTab(self.tab5, "עריכה במבחן")
        tabs.addTab(self.tab3, "עורך")
        tabs.addTab(self.tab4, "דפדוף")

        restoreDefaults = QPushButton("&שחזר הגדרות ברירת מחדל")
        restoreDefaults.clicked.connect(self.onRestoreDefaults)
        saveSettingsButton = QPushButton("&גבה הגדרות")
        saveSettingsButton.clicked.connect(self.onSaveSettings)
        loadSettingsButton = QPushButton("&שחזר מגיבוי")
        loadSettingsButton.clicked.connect(self.onLoadSettings)
        acceptButton = QPushButton("&אישור")
        acceptButton.clicked.connect(self.onApplynotsave)
        rejectButton = QPushButton("&ביטול")
        rejectButton.clicked.connect(self.reject)
        rejectButton.clicked.connect(lambda: tooltip("השינויים בוטלו."))
        buttonbox = QHBoxLayout()
        buttonbox.addWidget(restoreDefaults)
        buttonbox.addWidget(saveSettingsButton)
        buttonbox.addWidget(loadSettingsButton)
        buttonbox.addStretch()
        buttonbox.addWidget(acceptButton)
        buttonbox.addWidget(rejectButton)

        vbox = QVBoxLayout()
        vbox.addWidget(langlabel)
        vbox.addWidget(tabs)
        vbox.addLayout(buttonbox)
        # vbox.addWidget(buttonbox)

        self.setLayout(vbox)
        self.setWindowTitle("הגדרות מקשי קיצור")
        self.setWindowIcon(QIcon(images + "/icon.png"))

    def createFirstTab(self):
        begin = self.begin
        end = self.end
        images = self.images
        ################################
        create_deckShortcut_label = QLabel("צור חפיסה")
        create_deckShortcut_label.setFixedWidth(125)
        self.create_deckShortcut_button = QPushButton(self)
        self.create_deckShortcut_button.setFixedWidth(300)
        self.create_deckShortcut_button.clicked.connect(lambda: self.showGetShortcut("create_deck"))
        create_deckShortcut_holder = QHBoxLayout()
        create_deckShortcut_holder.addWidget(create_deckShortcut_label)
        create_deckShortcut_holder.addStretch()
        create_deckShortcut_holder.addWidget(self.create_deckShortcut_button)
        main_addShortcut_label = QLabel("כתוב שאלה")
        main_addShortcut_label.setFixedWidth(230)
        self.main_addShortcut_button = QPushButton(self)
        self.main_addShortcut_button.setFixedWidth(300)
        self.main_addShortcut_button.clicked.connect(lambda: self.showGetShortcut("_add"))
        main_addShortcut_holder = QHBoxLayout()
        main_addShortcut_holder.addWidget(main_addShortcut_label)
        main_addShortcut_holder.addStretch()
        main_addShortcut_holder.addWidget(self.main_addShortcut_button)
        main_browseShortcut_label = QLabel("דפדוף")
        main_browseShortcut_label.setFixedWidth(230)
        self.main_browseShortcut_button = QPushButton(self)
        self.main_browseShortcut_button.setFixedWidth(300)
        self.main_browseShortcut_button.clicked.connect(lambda: self.showGetShortcut("_browse"))
        main_browseShortcut_holder = QHBoxLayout()
        main_browseShortcut_holder.addWidget(main_browseShortcut_label)
        main_browseShortcut_holder.addStretch()
        main_browseShortcut_holder.addWidget(self.main_browseShortcut_button)
        main_deckbrowserShortcut_label = QLabel("מסך ראשי")
        main_deckbrowserShortcut_label.setFixedWidth(230)
        self.main_deckbrowserShortcut_button = QPushButton(self)
        self.main_deckbrowserShortcut_button.setFixedWidth(300)
        self.main_deckbrowserShortcut_button.clicked.connect(lambda: self.showGetShortcut("_deckbrowser"))
        main_deckbrowserShortcut_holder = QHBoxLayout()
        main_deckbrowserShortcut_holder.addWidget(main_deckbrowserShortcut_label)
        main_deckbrowserShortcut_holder.addStretch()
        main_deckbrowserShortcut_holder.addWidget(self.main_deckbrowserShortcut_button)
        main_statsShortcut_label = QLabel("סטטיסטיקה")
        main_statsShortcut_label.setFixedWidth(230)
        self.main_statsShortcut_button = QPushButton(self)
        self.main_statsShortcut_button.setFixedWidth(300)
        self.main_statsShortcut_button.clicked.connect(lambda: self.showGetShortcut("_stats"))
        main_statsShortcut_holder = QHBoxLayout()
        main_statsShortcut_holder.addWidget(main_statsShortcut_label)
        main_statsShortcut_holder.addStretch()
        main_statsShortcut_holder.addWidget(self.main_statsShortcut_button)
        main_studyShortcut_label = QLabel("למד חפיסה נוכחית")
        main_studyShortcut_label.setFixedWidth(230)
        self.main_studyShortcut_button = QPushButton(self)
        self.main_studyShortcut_button.setFixedWidth(300)
        self.main_studyShortcut_button.clicked.connect(lambda: self.showGetShortcut("_study"))
        main_studyShortcut_holder = QHBoxLayout()
        main_studyShortcut_holder.addWidget(main_studyShortcut_label)
        main_studyShortcut_holder.addStretch()
        main_studyShortcut_holder.addWidget(self.main_studyShortcut_button)
        main_syncShortcut_label = QLabel("סינכרון")
        main_syncShortcut_label.setFixedWidth(230)
        self.main_syncShortcut_button = QPushButton(self)
        self.main_syncShortcut_button.setFixedWidth(300)
        self.main_syncShortcut_button.clicked.connect(lambda: self.showGetShortcut("_sync"))
        main_syncShortcut_holder = QHBoxLayout()
        main_syncShortcut_holder.addWidget(main_syncShortcut_label)
        main_syncShortcut_holder.addStretch()
        main_syncShortcut_holder.addWidget(self.main_syncShortcut_button)
        #####
        buttonShortcutsPart = QVBoxLayout()
        buttonShortcutsPart.addLayout(create_deckShortcut_holder)
        buttonShortcutsPart.addLayout(main_deckbrowserShortcut_holder)
        buttonShortcutsPart.addLayout(main_studyShortcut_holder)
        buttonShortcutsPart.addLayout(main_addShortcut_holder)
        buttonShortcutsPart.addLayout(main_browseShortcut_holder)
        # buttonShortcutsPart.addLayout(main_debugShortcut_holder)
        buttonShortcutsPart.addLayout(main_statsShortcut_holder)
        buttonShortcutsBox = QGroupBox("מקשי קיצור למסך הראשי ולמבחן")
        buttonShortcutsBox.setLayout(buttonShortcutsPart)
        ############
        deck_renameShortcut_label = QLabel("שנה שם")
        deck_renameShortcut_label.setFixedWidth(125)
        self.deck_renameShortcut_button = QPushButton(self)
        self.deck_renameShortcut_button.setFixedWidth(300)
        self.deck_renameShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_rename"))
        deck_renameShortcut_holder = QHBoxLayout()
        deck_renameShortcut_holder.addWidget(deck_renameShortcut_label)
        deck_renameShortcut_holder.addStretch()
        deck_renameShortcut_holder.addWidget(self.deck_renameShortcut_button)
        deck_optionsShortcut_label = QLabel("אפשרויות")
        deck_optionsShortcut_label.setFixedWidth(125)
        self.deck_optionsShortcut_button = QPushButton(self)
        self.deck_optionsShortcut_button.setFixedWidth(300)
        self.deck_optionsShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_options"))
        deck_optionsShortcut_holder = QHBoxLayout()
        deck_optionsShortcut_holder.addWidget(deck_optionsShortcut_label)
        deck_optionsShortcut_holder.addStretch()
        deck_optionsShortcut_holder.addWidget(self.deck_optionsShortcut_button)
        deck_exportShortcut_label = QLabel("ייצוא")
        deck_exportShortcut_label.setFixedWidth(125)
        self.deck_exportShortcut_button = QPushButton(self)
        self.deck_exportShortcut_button.setFixedWidth(300)
        self.deck_exportShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_export"))
        deck_exportShortcut_holder = QHBoxLayout()
        deck_exportShortcut_holder.addWidget(deck_exportShortcut_label)
        deck_exportShortcut_holder.addStretch()
        deck_exportShortcut_holder.addWidget(self.deck_exportShortcut_button)
        deck_deleteShortcut_label = QLabel("מחק")
        deck_deleteShortcut_label.setFixedWidth(125)
        self.deck_deleteShortcut_button = QPushButton(self)
        self.deck_deleteShortcut_button.setFixedWidth(300)
        self.deck_deleteShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_delete"))
        deck_deleteShortcut_holder = QHBoxLayout()
        deck_deleteShortcut_holder.addWidget(deck_deleteShortcut_label)
        deck_deleteShortcut_holder.addStretch()
        deck_deleteShortcut_holder.addWidget(self.deck_deleteShortcut_button)
        deck_create_sub_deckShortcut_label = QLabel("צור תת חפיסה")
        deck_create_sub_deckShortcut_label.setFixedWidth(125)
        self.deck_create_sub_deckShortcut_button = QPushButton(self)
        self.deck_create_sub_deckShortcut_button.setFixedWidth(300)
        self.deck_create_sub_deckShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_create_sub_deck"))
        deck_create_sub_deckShortcut_holder = QHBoxLayout()
        deck_create_sub_deckShortcut_holder.addWidget(deck_create_sub_deckShortcut_label)
        deck_create_sub_deckShortcut_holder.addStretch()
        deck_create_sub_deckShortcut_holder.addWidget(self.deck_create_sub_deckShortcut_button)
        deck_moveShortcut_label = QLabel("העבר לחפיסה...")
        deck_moveShortcut_label.setFixedWidth(125)
        self.deck_moveShortcut_button = QPushButton(self)
        self.deck_moveShortcut_button.setFixedWidth(300)
        self.deck_moveShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_move"))
        deck_moveShortcut_holder = QHBoxLayout()
        deck_moveShortcut_holder.addWidget(deck_moveShortcut_label)
        deck_moveShortcut_holder.addStretch()
        deck_moveShortcut_holder.addWidget(self.deck_moveShortcut_button)
        deck_overviewShortcut_label = QLabel("סיכום")
        deck_overviewShortcut_label.setFixedWidth(125)
        self.deck_overviewShortcut_button = QPushButton(self)
        self.deck_overviewShortcut_button.setFixedWidth(300)
        self.deck_overviewShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_overview"))
        deck_overviewShortcut_holder = QHBoxLayout()
        deck_overviewShortcut_holder.addWidget(deck_overviewShortcut_label)
        deck_overviewShortcut_holder.addStretch()
        deck_overviewShortcut_holder.addWidget(self.deck_overviewShortcut_button)
        deck_unburyShortcut_label = QLabel("הוצא מהטמנה")
        deck_unburyShortcut_label.setFixedWidth(125)
        self.deck_unburyShortcut_button = QPushButton(self)
        self.deck_unburyShortcut_button.setFixedWidth(300)
        self.deck_unburyShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_unbury"))
        deck_unburyShortcut_holder = QHBoxLayout()
        deck_unburyShortcut_holder.addWidget(deck_unburyShortcut_label)
        deck_unburyShortcut_holder.addStretch()
        deck_unburyShortcut_holder.addWidget(self.deck_unburyShortcut_button)
        deck_filterShortcut_label = QLabel("סנן שאלות")
        deck_filterShortcut_label.setFixedWidth(125)
        self.deck_filterShortcut_button = QPushButton(self)
        self.deck_filterShortcut_button.setFixedWidth(300)
        self.deck_filterShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_filter"))
        deck_filterShortcut_holder = QHBoxLayout()
        deck_filterShortcut_holder.addWidget(deck_filterShortcut_label)
        deck_filterShortcut_holder.addStretch()
        deck_filterShortcut_holder.addWidget(self.deck_filterShortcut_button)
        deck_customShortcut_label = QLabel("לימוד מותאם")
        deck_customShortcut_label.setFixedWidth(125)
        self.deck_customShortcut_button = QPushButton(self)
        self.deck_customShortcut_button.setFixedWidth(300)
        self.deck_customShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_custom"))
        deck_customShortcut_holder = QHBoxLayout()
        deck_customShortcut_holder.addWidget(deck_customShortcut_label)
        deck_customShortcut_holder.addStretch()
        deck_customShortcut_holder.addWidget(self.deck_customShortcut_button)
        deck_rebuild_f_deckShortcut_label = QLabel("בנה מחדש")
        deck_rebuild_f_deckShortcut_label.setFixedWidth(125)
        self.deck_rebuild_f_deckShortcut_button = QPushButton(self)
        self.deck_rebuild_f_deckShortcut_button.setFixedWidth(300)
        self.deck_rebuild_f_deckShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_rebuild_f_deck"))
        deck_rebuild_f_deckShortcut_holder = QHBoxLayout()
        deck_rebuild_f_deckShortcut_holder.addWidget(deck_rebuild_f_deckShortcut_label)
        deck_rebuild_f_deckShortcut_holder.addStretch()
        deck_rebuild_f_deckShortcut_holder.addWidget(self.deck_rebuild_f_deckShortcut_button)
        deck_emptyShortcut_label = QLabel("רוקן")
        deck_emptyShortcut_label.setFixedWidth(125)
        self.deck_emptyShortcut_button = QPushButton(self)
        self.deck_emptyShortcut_button.setFixedWidth(300)
        self.deck_emptyShortcut_button.clicked.connect(lambda: self.showGetShortcut("deck_empty"))
        deck_emptyShortcut_holder = QHBoxLayout()
        deck_emptyShortcut_holder.addWidget(deck_emptyShortcut_label)
        deck_emptyShortcut_holder.addStretch()
        deck_emptyShortcut_holder.addWidget(self.deck_emptyShortcut_button)
        ####

        buttonShortcutsPart2 = QVBoxLayout()
        buttonShortcutsPart2.addLayout(deck_renameShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_optionsShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_exportShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_deleteShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_create_sub_deckShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_moveShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_overviewShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_unburyShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_filterShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_customShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_rebuild_f_deckShortcut_holder)
        buttonShortcutsPart2.addLayout(deck_emptyShortcut_holder)

        buttonShortcutsBox2 = QGroupBox("מקשי קיצור לאפשרויות חפיסה (לחפיסה נבחרת)")
        buttonShortcutsBox2.setLayout(buttonShortcutsPart2)

        ########
        m_toolbox__duplicatesShortcut_label = QLabel("מצא כפולים")
        m_toolbox__duplicatesShortcut_label.setFixedWidth(230)
        self.m_toolbox__duplicatesShortcut_button = QPushButton(self)
        self.m_toolbox__duplicatesShortcut_button.setFixedWidth(300)
        self.m_toolbox__duplicatesShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox__duplicates"))
        m_toolbox__duplicatesShortcut_holder = QHBoxLayout()
        m_toolbox__duplicatesShortcut_holder.addWidget(m_toolbox__duplicatesShortcut_label)
        m_toolbox__duplicatesShortcut_holder.addStretch()
        m_toolbox__duplicatesShortcut_holder.addWidget(self.m_toolbox__duplicatesShortcut_button)
        m_toolbox_addonsShortcut_label = QLabel("תוספים")
        m_toolbox_addonsShortcut_label.setFixedWidth(230)
        self.m_toolbox_addonsShortcut_button = QPushButton(self)
        self.m_toolbox_addonsShortcut_button.setFixedWidth(300)
        self.m_toolbox_addonsShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_addons"))
        m_toolbox_addonsShortcut_holder = QHBoxLayout()
        m_toolbox_addonsShortcut_holder.addWidget(m_toolbox_addonsShortcut_label)
        m_toolbox_addonsShortcut_holder.addStretch()
        m_toolbox_addonsShortcut_holder.addWidget(self.m_toolbox_addonsShortcut_button)
        m_toolbox_create_filtered_deckShortcut_label = QLabel("צור חפיסה מסוננת")
        m_toolbox_create_filtered_deckShortcut_label.setFixedWidth(230)
        self.m_toolbox_create_filtered_deckShortcut_button = QPushButton(self)
        self.m_toolbox_create_filtered_deckShortcut_button.setFixedWidth(300)
        self.m_toolbox_create_filtered_deckShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("toolbox_create_filtered_deck"))
        m_toolbox_create_filtered_deckShortcut_holder = QHBoxLayout()
        m_toolbox_create_filtered_deckShortcut_holder.addWidget(m_toolbox_create_filtered_deckShortcut_label)
        m_toolbox_create_filtered_deckShortcut_holder.addStretch()
        m_toolbox_create_filtered_deckShortcut_holder.addWidget(self.m_toolbox_create_filtered_deckShortcut_button)
        m_toolbox_exportShortcut_label = QLabel("ייצוא")
        m_toolbox_exportShortcut_label.setFixedWidth(230)
        self.m_toolbox_exportShortcut_button = QPushButton(self)
        self.m_toolbox_exportShortcut_button.setFixedWidth(300)
        self.m_toolbox_exportShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_export"))
        m_toolbox_exportShortcut_holder = QHBoxLayout()
        m_toolbox_exportShortcut_holder.addWidget(m_toolbox_exportShortcut_label)
        m_toolbox_exportShortcut_holder.addStretch()
        m_toolbox_exportShortcut_holder.addWidget(self.m_toolbox_exportShortcut_button)
        m_toolbox_importShortcut_label = QLabel("ייבוא")
        m_toolbox_importShortcut_label.setFixedWidth(230)
        self.m_toolbox_importShortcut_button = QPushButton(self)
        self.m_toolbox_importShortcut_button.setFixedWidth(300)
        self.m_toolbox_importShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_import"))
        m_toolbox_importShortcut_holder = QHBoxLayout()
        m_toolbox_importShortcut_holder.addWidget(m_toolbox_importShortcut_label)
        m_toolbox_importShortcut_holder.addStretch()
        m_toolbox_importShortcut_holder.addWidget(self.m_toolbox_importShortcut_button)
        m_toolbox_preferencesShortcut_label = QLabel("העדפות")
        m_toolbox_preferencesShortcut_label.setFixedWidth(230)
        self.m_toolbox_preferencesShortcut_button = QPushButton(self)
        self.m_toolbox_preferencesShortcut_button.setFixedWidth(300)
        self.m_toolbox_preferencesShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_preferences"))
        m_toolbox_preferencesShortcut_holder = QHBoxLayout()
        m_toolbox_preferencesShortcut_holder.addWidget(m_toolbox_preferencesShortcut_label)
        m_toolbox_preferencesShortcut_holder.addStretch()
        m_toolbox_preferencesShortcut_holder.addWidget(self.m_toolbox_preferencesShortcut_button)
        m_toolbox_quitShortcut_label = QLabel("סגור את התוכנה")
        m_toolbox_quitShortcut_label.setFixedWidth(230)
        self.m_toolbox_quitShortcut_button = QPushButton(self)
        self.m_toolbox_quitShortcut_button.setFixedWidth(300)
        self.m_toolbox_quitShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_quit"))
        m_toolbox_quitShortcut_holder = QHBoxLayout()
        m_toolbox_quitShortcut_holder.addWidget(m_toolbox_quitShortcut_label)
        m_toolbox_quitShortcut_holder.addStretch()
        m_toolbox_quitShortcut_holder.addWidget(self.m_toolbox_quitShortcut_button)
        #        m_toolbox_see_documentationShortcut_label = QLabel("מדריך")
        #        m_toolbox_see_documentationShortcut_label.setFixedWidth(230)
        #        self.m_toolbox_see_documentationShortcut_button = QPushButton(self)
        #        self.m_toolbox_see_documentationShortcut_button.setFixedWidth(300)
        #        self.m_toolbox_see_documentationShortcut_button.clicked.connect(
        #            lambda: self.showGetShortcut("toolbox_see_documentation"))
        #        m_toolbox_see_documentationShortcut_holder = QHBoxLayout()
        #        m_toolbox_see_documentationShortcut_holder.addWidget(m_toolbox_see_documentationShortcut_label)
        #        m_toolbox_see_documentationShortcut_holder.addStretch()
        #        m_toolbox_see_documentationShortcut_holder.addWidget(self.m_toolbox_see_documentationShortcut_button)
        m_toolbox_studyShortcut_label = QLabel("התחל לימוד חפיסה נבחרת")
        m_toolbox_studyShortcut_label.setFixedWidth(230)
        self.m_toolbox_studyShortcut_button = QPushButton(self)
        self.m_toolbox_studyShortcut_button.setFixedWidth(300)
        self.m_toolbox_studyShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_study"))
        m_toolbox_studyShortcut_holder = QHBoxLayout()
        m_toolbox_studyShortcut_holder.addWidget(m_toolbox_studyShortcut_label)
        m_toolbox_studyShortcut_holder.addStretch()
        m_toolbox_studyShortcut_holder.addWidget(self.m_toolbox_studyShortcut_button)
        m_toolbox_switch_profileShortcut_label = QLabel("החלף פרופיל")
        m_toolbox_switch_profileShortcut_label.setFixedWidth(230)
        self.m_toolbox_switch_profileShortcut_button = QPushButton(self)
        self.m_toolbox_switch_profileShortcut_button.setFixedWidth(300)
        self.m_toolbox_switch_profileShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("toolbox_switch_profile"))
        m_toolbox_switch_profileShortcut_holder = QHBoxLayout()
        m_toolbox_switch_profileShortcut_holder.addWidget(m_toolbox_switch_profileShortcut_label)
        m_toolbox_switch_profileShortcut_holder.addStretch()
        m_toolbox_switch_profileShortcut_holder.addWidget(self.m_toolbox_switch_profileShortcut_button)
        m_toolbox_undoShortcut_label = QLabel("בטל פעולה אחרונה")
        m_toolbox_undoShortcut_label.setFixedWidth(230)
        self.m_toolbox_undoShortcut_button = QPushButton(self)
        self.m_toolbox_undoShortcut_button.setFixedWidth(300)
        self.m_toolbox_undoShortcut_button.clicked.connect(lambda: self.showGetShortcut("toolbox_undo"))
        m_toolbox_undoShortcut_holder = QHBoxLayout()
        m_toolbox_undoShortcut_holder.addWidget(m_toolbox_undoShortcut_label)
        m_toolbox_undoShortcut_holder.addStretch()
        m_toolbox_undoShortcut_holder.addWidget(self.m_toolbox_undoShortcut_button)
        ########
        buttonShortcutsPart3 = QVBoxLayout()
        buttonShortcutsPart3.addLayout(m_toolbox_studyShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_undoShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox__duplicatesShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_create_filtered_deckShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_importShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_exportShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_preferencesShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_switch_profileShortcut_holder)
        buttonShortcutsPart3.addLayout(main_syncShortcut_holder)
        #       buttonShortcutsPart3.addLayout(m_toolbox_see_documentationShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_addonsShortcut_holder)
        buttonShortcutsPart3.addLayout(m_toolbox_quitShortcut_holder)
        ########
        buttonShortcutsBox3 = QGroupBox("מקשי קיצור לאפשרויות בתפריט")
        buttonShortcutsBox3.setLayout(buttonShortcutsPart3)
        ########
        about_text = """
        <body dir="rtl"><p style="line-height: 1.1; text-align: justify;"><span style="font-size: 12pt;"><b>ניתן לעבור בין חפיסות במסך הראשי באופן הבא:</b></span><br />
        <span style="font-size: 12pt;">מעבר לחפיסה הבאה: "חץ למטה"</span><br />
        <span style="font-size: 12pt;">מעבר לחפיסה קודמת: "חץ למעלה"</span><br />
        <span style="font-size: 12pt;">התחל מבחן: "אנטר"</span><br />
        <span style="font-size: 12pt;">מעבר לחפיסה הראשונה: "Home"</span><br />
        <span style="font-size: 12pt;">מעבר לחפיסה האחרונה: "End"</span><br />
        <span style="font-size: 12pt;">מעבר לחפיסת האב הבאה: "PgDown"</span><br />
        <span style="font-size: 12pt;">מעבר לחפיסת האב הקודמת: "PgUp"</span><br />
        <span style="font-size: 12pt;">מעבר מתת חפיסה לחפיסת אב: "h"</span><br />
        <span style="font-size: 12pt;">הצג תתי חפיסות: "+"</span><br />
        <span style="font-size: 12pt;">הסתר תתי חפיסות: "-"</span></p></body>
        """
        about = QLabel("מעבר בין חפיסות במסך הראשי")
        about.setText(about_text)
        about_scroll = QScrollArea()
        about_scroll.setFixedHeight(235)
        about_scroll.setWidget(about)
        #####
        layout = QVBoxLayout()
        layout.addWidget(buttonShortcutsBox)
        layout.addWidget(buttonShortcutsBox2)
        layout.addWidget(buttonShortcutsBox3)
        layout.addWidget(about_scroll)
        layout.addStretch()
        # self.tab1 = QWidget()
        # self.tab1.setLayout(layout)

        layout_holder = QWidget()
        layout_holder.setLayout(layout)
        self.tab1 = QScrollArea()
        self.tab1.setFixedWidth(640)
        self.tab1.setFixedHeight(500)
        self.tab1.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.tab1.setWidgetResizable(True)
        self.tab1.setWidget(layout_holder)

    def createSecondTab(self):
        reviewer_bury_cardShortcut_label = QLabel("הטמן כרטיס")
        reviewer_bury_cardShortcut_label.setFixedWidth(230)
        self.reviewer_bury_cardShortcut_button = QPushButton(self)
        self.reviewer_bury_cardShortcut_button.setFixedWidth(300)
        self.reviewer_bury_cardShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_bury_card"))
        reviewer_bury_cardShortcut_holder = QHBoxLayout()
        reviewer_bury_cardShortcut_holder.addWidget(reviewer_bury_cardShortcut_label)
        reviewer_bury_cardShortcut_holder.addStretch()
        reviewer_bury_cardShortcut_holder.addWidget(self.reviewer_bury_cardShortcut_button)
        reviewer_bury_noteShortcut_label = QLabel("הטמן רשומה")
        reviewer_bury_noteShortcut_label.setFixedWidth(230)
        self.reviewer_bury_noteShortcut_button = QPushButton(self)
        self.reviewer_bury_noteShortcut_button.setFixedWidth(300)
        self.reviewer_bury_noteShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_bury_note"))
        reviewer_bury_noteShortcut_holder = QHBoxLayout()
        reviewer_bury_noteShortcut_holder.addWidget(reviewer_bury_noteShortcut_label)
        reviewer_bury_noteShortcut_holder.addStretch()
        reviewer_bury_noteShortcut_holder.addWidget(self.reviewer_bury_noteShortcut_button)
        reviewer_card_infoShortcut_label = QLabel("מידע כרטיס")
        reviewer_card_infoShortcut_label.setFixedWidth(230)
        self.reviewer_card_infoShortcut_button = QPushButton(self)
        self.reviewer_card_infoShortcut_button.setFixedWidth(300)
        self.reviewer_card_infoShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_card_info"))
        reviewer_card_infoShortcut_holder = QHBoxLayout()
        reviewer_card_infoShortcut_holder.addWidget(reviewer_card_infoShortcut_label)
        reviewer_card_infoShortcut_holder.addStretch()
        reviewer_card_infoShortcut_holder.addWidget(self.reviewer_card_infoShortcut_button)
        reviewer_choice_1Shortcut_label = QLabel("לחצן תשובה 1")
        reviewer_choice_1Shortcut_label.setFixedWidth(230)
        self.reviewer_choice_1Shortcut_button = QPushButton(self)
        self.reviewer_choice_1Shortcut_button.setFixedWidth(300)
        self.reviewer_choice_1Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_choice_1"))
        reviewer_choice_1Shortcut_holder = QHBoxLayout()
        reviewer_choice_1Shortcut_holder.addWidget(reviewer_choice_1Shortcut_label)
        reviewer_choice_1Shortcut_holder.addStretch()
        reviewer_choice_1Shortcut_holder.addWidget(self.reviewer_choice_1Shortcut_button)
        reviewer_choice_2Shortcut_label = QLabel("לחצן תשובה 2")
        reviewer_choice_2Shortcut_label.setFixedWidth(230)
        self.reviewer_choice_2Shortcut_button = QPushButton(self)
        self.reviewer_choice_2Shortcut_button.setFixedWidth(300)
        self.reviewer_choice_2Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_choice_2"))
        reviewer_choice_2Shortcut_holder = QHBoxLayout()
        reviewer_choice_2Shortcut_holder.addWidget(reviewer_choice_2Shortcut_label)
        reviewer_choice_2Shortcut_holder.addStretch()
        reviewer_choice_2Shortcut_holder.addWidget(self.reviewer_choice_2Shortcut_button)
        reviewer_choice_3Shortcut_label = QLabel("לחצן תשובה 3")
        reviewer_choice_3Shortcut_label.setFixedWidth(230)
        self.reviewer_choice_3Shortcut_button = QPushButton(self)
        self.reviewer_choice_3Shortcut_button.setFixedWidth(300)
        self.reviewer_choice_3Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_choice_3"))
        reviewer_choice_3Shortcut_holder = QHBoxLayout()
        reviewer_choice_3Shortcut_holder.addWidget(reviewer_choice_3Shortcut_label)
        reviewer_choice_3Shortcut_holder.addStretch()
        reviewer_choice_3Shortcut_holder.addWidget(self.reviewer_choice_3Shortcut_button)
        reviewer_choice_4Shortcut_label = QLabel("לחצן תשובה 4")
        reviewer_choice_4Shortcut_label.setFixedWidth(230)
        self.reviewer_choice_4Shortcut_button = QPushButton(self)
        self.reviewer_choice_4Shortcut_button.setFixedWidth(300)
        self.reviewer_choice_4Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_choice_4"))
        reviewer_choice_4Shortcut_holder = QHBoxLayout()
        reviewer_choice_4Shortcut_holder.addWidget(reviewer_choice_4Shortcut_label)
        reviewer_choice_4Shortcut_holder.addStretch()
        reviewer_choice_4Shortcut_holder.addWidget(self.reviewer_choice_4Shortcut_button)
        reviewer_delete_noteShortcut_label = QLabel("מחק רשומה")
        reviewer_delete_noteShortcut_label.setFixedWidth(230)
        self.reviewer_delete_noteShortcut_button = QPushButton(self)
        self.reviewer_delete_noteShortcut_button.setFixedWidth(300)
        self.reviewer_delete_noteShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_delete_note"))
        reviewer_delete_noteShortcut_holder = QHBoxLayout()
        reviewer_delete_noteShortcut_holder.addWidget(reviewer_delete_noteShortcut_label)
        reviewer_delete_noteShortcut_holder.addStretch()
        reviewer_delete_noteShortcut_holder.addWidget(self.reviewer_delete_noteShortcut_button)
        reviewer_edit_currentShortcut_label = QLabel("ערוך שאלה")
        reviewer_edit_currentShortcut_label.setFixedWidth(230)
        self.reviewer_edit_currentShortcut_button = QPushButton(self)
        self.reviewer_edit_currentShortcut_button.setFixedWidth(300)
        self.reviewer_edit_currentShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_edit_current"))
        reviewer_edit_currentShortcut_holder = QHBoxLayout()
        reviewer_edit_currentShortcut_holder.addWidget(reviewer_edit_currentShortcut_label)
        reviewer_edit_currentShortcut_holder.addStretch()
        reviewer_edit_currentShortcut_holder.addWidget(self.reviewer_edit_currentShortcut_button)
        reviewer_flip_card_1Shortcut_label = QLabel("הצג תשובה 1")
        reviewer_flip_card_1Shortcut_label.setFixedWidth(230)
        self.reviewer_flip_card_1Shortcut_button = QPushButton(self)
        self.reviewer_flip_card_1Shortcut_button.setFixedWidth(300)
        self.reviewer_flip_card_1Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_flip_card_1"))
        reviewer_flip_card_1Shortcut_holder = QHBoxLayout()
        reviewer_flip_card_1Shortcut_holder.addWidget(reviewer_flip_card_1Shortcut_label)
        reviewer_flip_card_1Shortcut_holder.addStretch()
        reviewer_flip_card_1Shortcut_holder.addWidget(self.reviewer_flip_card_1Shortcut_button)
        reviewer_flip_card_2Shortcut_label = QLabel("הצג תשובה 2")
        reviewer_flip_card_2Shortcut_label.setFixedWidth(230)
        self.reviewer_flip_card_2Shortcut_button = QPushButton(self)
        self.reviewer_flip_card_2Shortcut_button.setFixedWidth(300)
        self.reviewer_flip_card_2Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_flip_card_2"))
        reviewer_flip_card_2Shortcut_holder = QHBoxLayout()
        reviewer_flip_card_2Shortcut_holder.addWidget(reviewer_flip_card_2Shortcut_label)
        reviewer_flip_card_2Shortcut_holder.addStretch()
        reviewer_flip_card_2Shortcut_holder.addWidget(self.reviewer_flip_card_2Shortcut_button)
        reviewer_flip_card_3Shortcut_label = QLabel("הצג תשובה 3")
        reviewer_flip_card_3Shortcut_label.setFixedWidth(230)
        self.reviewer_flip_card_3Shortcut_button = QPushButton(self)
        self.reviewer_flip_card_3Shortcut_button.setFixedWidth(300)
        self.reviewer_flip_card_3Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_flip_card_3"))
        reviewer_flip_card_3Shortcut_holder = QHBoxLayout()
        reviewer_flip_card_3Shortcut_holder.addWidget(reviewer_flip_card_3Shortcut_label)
        reviewer_flip_card_3Shortcut_holder.addStretch()
        reviewer_flip_card_3Shortcut_holder.addWidget(self.reviewer_flip_card_3Shortcut_button)
        reviewer_mark_cardShortcut_label = QLabel("סמן שאלה")
        reviewer_mark_cardShortcut_label.setFixedWidth(230)
        self.reviewer_mark_cardShortcut_button = QPushButton(self)
        self.reviewer_mark_cardShortcut_button.setFixedWidth(300)
        self.reviewer_mark_cardShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_mark_card"))
        reviewer_mark_cardShortcut_holder = QHBoxLayout()
        reviewer_mark_cardShortcut_holder.addWidget(reviewer_mark_cardShortcut_label)
        reviewer_mark_cardShortcut_holder.addStretch()
        reviewer_mark_cardShortcut_holder.addWidget(self.reviewer_mark_cardShortcut_button)
        reviewer_more_optionsShortcut_label = QLabel("תפריט אפשרויות נוספות")
        reviewer_more_optionsShortcut_label.setFixedWidth(230)
        self.reviewer_more_optionsShortcut_button = QPushButton(self)
        self.reviewer_more_optionsShortcut_button.setFixedWidth(300)
        self.reviewer_more_optionsShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_more_options"))
        reviewer_more_optionsShortcut_holder = QHBoxLayout()
        reviewer_more_optionsShortcut_holder.addWidget(reviewer_more_optionsShortcut_label)
        reviewer_more_optionsShortcut_holder.addStretch()
        reviewer_more_optionsShortcut_holder.addWidget(self.reviewer_more_optionsShortcut_button)
        reviewer_options_menuShortcut_label = QLabel("הגדרות חפיסה")
        reviewer_options_menuShortcut_label.setFixedWidth(230)
        self.reviewer_options_menuShortcut_button = QPushButton(self)
        self.reviewer_options_menuShortcut_button.setFixedWidth(300)
        self.reviewer_options_menuShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_options_menu"))
        reviewer_options_menuShortcut_holder = QHBoxLayout()
        reviewer_options_menuShortcut_holder.addWidget(reviewer_options_menuShortcut_label)
        reviewer_options_menuShortcut_holder.addStretch()
        reviewer_options_menuShortcut_holder.addWidget(self.reviewer_options_menuShortcut_button)
        reviewer_pause_audioShortcut_label = QLabel("הפסק שמע")
        reviewer_pause_audioShortcut_label.setFixedWidth(230)
        self.reviewer_pause_audioShortcut_button = QPushButton(self)
        self.reviewer_pause_audioShortcut_button.setFixedWidth(300)
        self.reviewer_pause_audioShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_pause_audio"))
        reviewer_pause_audioShortcut_holder = QHBoxLayout()
        reviewer_pause_audioShortcut_holder.addWidget(reviewer_pause_audioShortcut_label)
        reviewer_pause_audioShortcut_holder.addStretch()
        reviewer_pause_audioShortcut_holder.addWidget(self.reviewer_pause_audioShortcut_button)
        reviewer_play_recorded_voiceShortcut_label = QLabel("השמע הקלטה")
        reviewer_play_recorded_voiceShortcut_label.setFixedWidth(230)
        self.reviewer_play_recorded_voiceShortcut_button = QPushButton(self)
        self.reviewer_play_recorded_voiceShortcut_button.setFixedWidth(300)
        self.reviewer_play_recorded_voiceShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("reviewer_play_recorded_voice"))
        reviewer_play_recorded_voiceShortcut_holder = QHBoxLayout()
        reviewer_play_recorded_voiceShortcut_holder.addWidget(reviewer_play_recorded_voiceShortcut_label)
        reviewer_play_recorded_voiceShortcut_holder.addStretch()
        reviewer_play_recorded_voiceShortcut_holder.addWidget(self.reviewer_play_recorded_voiceShortcut_button)
        reviewer_previous_card_infoShortcut_label = QLabel("מידע כרטיס קודם")
        reviewer_previous_card_infoShortcut_label.setFixedWidth(230)
        self.reviewer_previous_card_infoShortcut_button = QPushButton(self)
        self.reviewer_previous_card_infoShortcut_button.setFixedWidth(300)
        self.reviewer_previous_card_infoShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("reviewer_previous_card_info"))
        reviewer_previous_card_infoShortcut_holder = QHBoxLayout()
        reviewer_previous_card_infoShortcut_holder.addWidget(reviewer_previous_card_infoShortcut_label)
        reviewer_previous_card_infoShortcut_holder.addStretch()
        reviewer_previous_card_infoShortcut_holder.addWidget(self.reviewer_previous_card_infoShortcut_button)
        reviewer_record_voiceShortcut_label = QLabel("הקלט")
        reviewer_record_voiceShortcut_label.setFixedWidth(230)
        self.reviewer_record_voiceShortcut_button = QPushButton(self)
        self.reviewer_record_voiceShortcut_button.setFixedWidth(300)
        self.reviewer_record_voiceShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_record_voice"))
        reviewer_record_voiceShortcut_holder = QHBoxLayout()
        reviewer_record_voiceShortcut_holder.addWidget(reviewer_record_voiceShortcut_label)
        reviewer_record_voiceShortcut_holder.addStretch()
        reviewer_record_voiceShortcut_holder.addWidget(self.reviewer_record_voiceShortcut_button)
        reviewer_replay_audio_1Shortcut_label = QLabel("השמע שוב 1")
        reviewer_replay_audio_1Shortcut_label.setFixedWidth(230)
        self.reviewer_replay_audio_1Shortcut_button = QPushButton(self)
        self.reviewer_replay_audio_1Shortcut_button.setFixedWidth(300)
        self.reviewer_replay_audio_1Shortcut_button.clicked.connect(
            lambda: self.showGetShortcut("reviewer_replay_audio_1"))
        reviewer_replay_audio_1Shortcut_holder = QHBoxLayout()
        reviewer_replay_audio_1Shortcut_holder.addWidget(reviewer_replay_audio_1Shortcut_label)
        reviewer_replay_audio_1Shortcut_holder.addStretch()
        reviewer_replay_audio_1Shortcut_holder.addWidget(self.reviewer_replay_audio_1Shortcut_button)
        reviewer_replay_audio_2Shortcut_label = QLabel("השמע שוב 2")
        reviewer_replay_audio_2Shortcut_label.setFixedWidth(230)
        self.reviewer_replay_audio_2Shortcut_button = QPushButton(self)
        self.reviewer_replay_audio_2Shortcut_button.setFixedWidth(300)
        self.reviewer_replay_audio_2Shortcut_button.clicked.connect(
            lambda: self.showGetShortcut("reviewer_replay_audio_2"))
        reviewer_replay_audio_2Shortcut_holder = QHBoxLayout()
        reviewer_replay_audio_2Shortcut_holder.addWidget(reviewer_replay_audio_2Shortcut_label)
        reviewer_replay_audio_2Shortcut_holder.addStretch()
        reviewer_replay_audio_2Shortcut_holder.addWidget(self.reviewer_replay_audio_2Shortcut_button)
        reviewer_seek_backwardShortcut_label = QLabel("החזר את השמע לאחור 5 שניות")
        reviewer_seek_backwardShortcut_label.setFixedWidth(230)
        self.reviewer_seek_backwardShortcut_button = QPushButton(self)
        self.reviewer_seek_backwardShortcut_button.setFixedWidth(300)
        self.reviewer_seek_backwardShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("reviewer_seek_backward"))
        reviewer_seek_backwardShortcut_holder = QHBoxLayout()
        reviewer_seek_backwardShortcut_holder.addWidget(reviewer_seek_backwardShortcut_label)
        reviewer_seek_backwardShortcut_holder.addStretch()
        reviewer_seek_backwardShortcut_holder.addWidget(self.reviewer_seek_backwardShortcut_button)
        reviewer_seek_forwardShortcut_label = QLabel("השמע קדימה 5 שניות")
        reviewer_seek_forwardShortcut_label.setFixedWidth(230)
        self.reviewer_seek_forwardShortcut_button = QPushButton(self)
        self.reviewer_seek_forwardShortcut_button.setFixedWidth(300)
        self.reviewer_seek_forwardShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_seek_forward"))
        reviewer_seek_forwardShortcut_holder = QHBoxLayout()
        reviewer_seek_forwardShortcut_holder.addWidget(reviewer_seek_forwardShortcut_label)
        reviewer_seek_forwardShortcut_holder.addStretch()
        reviewer_seek_forwardShortcut_holder.addWidget(self.reviewer_seek_forwardShortcut_button)
        reviewer_set_due_dateShortcut_label = QLabel("קבע תאריך מותאם")
        reviewer_set_due_dateShortcut_label.setFixedWidth(230)
        self.reviewer_set_due_dateShortcut_button = QPushButton(self)
        self.reviewer_set_due_dateShortcut_button.setFixedWidth(300)
        self.reviewer_set_due_dateShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_due_date"))
        reviewer_set_due_dateShortcut_holder = QHBoxLayout()
        reviewer_set_due_dateShortcut_holder.addWidget(reviewer_set_due_dateShortcut_label)
        reviewer_set_due_dateShortcut_holder.addStretch()
        reviewer_set_due_dateShortcut_holder.addWidget(self.reviewer_set_due_dateShortcut_button)
        reviewer_set_flag_0Shortcut_label = QLabel("הגדר דגל 0")
        reviewer_set_flag_0Shortcut_label.setFixedWidth(230)
        self.reviewer_set_flag_0Shortcut_button = QPushButton(self)
        self.reviewer_set_flag_0Shortcut_button.setFixedWidth(300)
        self.reviewer_set_flag_0Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_flag_0"))
        reviewer_set_flag_0Shortcut_holder = QHBoxLayout()
        reviewer_set_flag_0Shortcut_holder.addWidget(reviewer_set_flag_0Shortcut_label)
        reviewer_set_flag_0Shortcut_holder.addStretch()
        reviewer_set_flag_0Shortcut_holder.addWidget(self.reviewer_set_flag_0Shortcut_button)
        reviewer_set_flag_2Shortcut_label = QLabel("הגדר דגל 2")
        reviewer_set_flag_2Shortcut_label.setFixedWidth(230)
        self.reviewer_set_flag_2Shortcut_button = QPushButton(self)
        self.reviewer_set_flag_2Shortcut_button.setFixedWidth(300)
        self.reviewer_set_flag_2Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_flag_2"))
        reviewer_set_flag_2Shortcut_holder = QHBoxLayout()
        reviewer_set_flag_2Shortcut_holder.addWidget(reviewer_set_flag_2Shortcut_label)
        reviewer_set_flag_2Shortcut_holder.addStretch()
        reviewer_set_flag_2Shortcut_holder.addWidget(self.reviewer_set_flag_2Shortcut_button)
        reviewer_set_flag_1Shortcut_label = QLabel("הגדר דגל 1")
        reviewer_set_flag_1Shortcut_label.setFixedWidth(230)
        self.reviewer_set_flag_1Shortcut_button = QPushButton(self)
        self.reviewer_set_flag_1Shortcut_button.setFixedWidth(300)
        self.reviewer_set_flag_1Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_flag_1"))
        reviewer_set_flag_1Shortcut_holder = QHBoxLayout()
        reviewer_set_flag_1Shortcut_holder.addWidget(reviewer_set_flag_1Shortcut_label)
        reviewer_set_flag_1Shortcut_holder.addStretch()
        reviewer_set_flag_1Shortcut_holder.addWidget(self.reviewer_set_flag_1Shortcut_button)
        reviewer_set_flag_4Shortcut_label = QLabel("הגדר דגל 4")
        reviewer_set_flag_4Shortcut_label.setFixedWidth(230)
        self.reviewer_set_flag_4Shortcut_button = QPushButton(self)
        self.reviewer_set_flag_4Shortcut_button.setFixedWidth(300)
        self.reviewer_set_flag_4Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_flag_4"))
        reviewer_set_flag_4Shortcut_holder = QHBoxLayout()
        reviewer_set_flag_4Shortcut_holder.addWidget(reviewer_set_flag_4Shortcut_label)
        reviewer_set_flag_4Shortcut_holder.addStretch()
        reviewer_set_flag_4Shortcut_holder.addWidget(self.reviewer_set_flag_4Shortcut_button)
        reviewer_set_flag_3Shortcut_label = QLabel("הגדר דגל 3")
        reviewer_set_flag_3Shortcut_label.setFixedWidth(230)
        self.reviewer_set_flag_3Shortcut_button = QPushButton(self)
        self.reviewer_set_flag_3Shortcut_button.setFixedWidth(300)
        self.reviewer_set_flag_3Shortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_set_flag_3"))
        reviewer_set_flag_3Shortcut_holder = QHBoxLayout()
        reviewer_set_flag_3Shortcut_holder.addWidget(reviewer_set_flag_3Shortcut_label)
        reviewer_set_flag_3Shortcut_holder.addStretch()
        reviewer_set_flag_3Shortcut_holder.addWidget(self.reviewer_set_flag_3Shortcut_button)
        reviewer_suspend_cardShortcut_label = QLabel("השהה כרטיס")
        reviewer_suspend_cardShortcut_label.setFixedWidth(230)
        self.reviewer_suspend_cardShortcut_button = QPushButton(self)
        self.reviewer_suspend_cardShortcut_button.setFixedWidth(300)
        self.reviewer_suspend_cardShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_suspend_card"))
        reviewer_suspend_cardShortcut_holder = QHBoxLayout()
        reviewer_suspend_cardShortcut_holder.addWidget(reviewer_suspend_cardShortcut_label)
        reviewer_suspend_cardShortcut_holder.addStretch()
        reviewer_suspend_cardShortcut_holder.addWidget(self.reviewer_suspend_cardShortcut_button)
        reviewer_suspend_noteShortcut_label = QLabel("השהה רשומה")
        reviewer_suspend_noteShortcut_label.setFixedWidth(230)
        self.reviewer_suspend_noteShortcut_button = QPushButton(self)
        self.reviewer_suspend_noteShortcut_button.setFixedWidth(300)
        self.reviewer_suspend_noteShortcut_button.clicked.connect(lambda: self.showGetShortcut("reviewer_suspend_note"))
        reviewer_suspend_noteShortcut_holder = QHBoxLayout()
        reviewer_suspend_noteShortcut_holder.addWidget(reviewer_suspend_noteShortcut_label)
        reviewer_suspend_noteShortcut_holder.addStretch()
        reviewer_suspend_noteShortcut_holder.addWidget(self.reviewer_suspend_noteShortcut_button)
        Skip_ButtonShortcut_label = QLabel("דלג")
        Skip_ButtonShortcut_label.setFixedWidth(125)
        self.Skip_ButtonShortcut_button = QPushButton(self)
        self.Skip_ButtonShortcut_button.setFixedWidth(300)
        self.Skip_ButtonShortcut_button.clicked.connect(lambda: self.showGetShortcut("Button_Skip_Button"))
        Skip_ButtonShortcut_holder = QHBoxLayout()
        Skip_ButtonShortcut_holder.addWidget(Skip_ButtonShortcut_label)
        Skip_ButtonShortcut_holder.addStretch()
        Skip_ButtonShortcut_holder.addWidget(self.Skip_ButtonShortcut_button)
        Info_ButtonShortcut_label = QLabel("מידע")
        Info_ButtonShortcut_label.setFixedWidth(125)
        self.Info_ButtonShortcut_button = QPushButton(self)
        self.Info_ButtonShortcut_button.setFixedWidth(300)
        self.Info_ButtonShortcut_button.clicked.connect(lambda: self.showGetShortcut("Button_Info_Button"))
        Info_ButtonShortcut_holder = QHBoxLayout()
        Info_ButtonShortcut_holder.addWidget(Info_ButtonShortcut_label)
        Info_ButtonShortcut_holder.addStretch()
        Info_ButtonShortcut_holder.addWidget(self.Info_ButtonShortcut_button)
        Undo_ButtonShortcut_label = QLabel("בטל פעולה אחרונה")
        Undo_ButtonShortcut_label.setFixedWidth(125)
        self.Undo_ButtonShortcut_button = QPushButton(self)
        self.Undo_ButtonShortcut_button.setFixedWidth(300)
        self.Undo_ButtonShortcut_button.clicked.connect(lambda: self.showGetShortcut("Button_Undo_Button"))
        Undo_ButtonShortcut_holder = QHBoxLayout()
        Undo_ButtonShortcut_holder.addWidget(Undo_ButtonShortcut_label)
        Undo_ButtonShortcut_holder.addStretch()
        Undo_ButtonShortcut_holder.addWidget(self.Undo_ButtonShortcut_button)
        Defer_ButtonShortcut_label = QLabel("העבר לטיפול בהמשך")
        Defer_ButtonShortcut_label.setFixedWidth(230)
        self.Defer_ButtonShortcut_button = QPushButton(self)
        self.Defer_ButtonShortcut_button.setFixedWidth(300)
        self.Defer_ButtonShortcut_button.clicked.connect(lambda: self.showGetShortcut("Button_Defer_Button"))
        Defer_ButtonShortcut_holder = QHBoxLayout()
        Defer_ButtonShortcut_holder.addWidget(Defer_ButtonShortcut_label)
        Defer_ButtonShortcut_holder.addStretch()
        Defer_ButtonShortcut_holder.addWidget(self.Defer_ButtonShortcut_button)
        hide_ansShortcut_label = QLabel("הסתר תשובה")
        hide_ansShortcut_label.setFixedWidth(125)
        self.hide_ansShortcut_button = QPushButton(self)
        self.hide_ansShortcut_button.setFixedWidth(300)
        self.hide_ansShortcut_button.clicked.connect(lambda: self.showGetShortcut("hide_ans"))
        hide_ansShortcut_holder = QHBoxLayout()
        hide_ansShortcut_holder.addWidget(hide_ansShortcut_label)
        hide_ansShortcut_holder.addStretch()
        hide_ansShortcut_holder.addWidget(self.hide_ansShortcut_button)
        resched_addonShortcut_label = QLabel("תזמון ידני משודרג")
        resched_addonShortcut_label.setFixedWidth(125)
        self.resched_addonShortcut_button = QPushButton(self)
        self.resched_addonShortcut_button.setFixedWidth(300)
        self.resched_addonShortcut_button.clicked.connect(lambda: self.showGetShortcut("resched_addon"))
        resched_addonShortcut_holder = QHBoxLayout()
        resched_addonShortcut_holder.addWidget(resched_addonShortcut_label)
        resched_addonShortcut_holder.addStretch()
        resched_addonShortcut_holder.addWidget(self.resched_addonShortcut_button)
        show_skippedShortcut_label = QLabel("הצג כרטיסים שדולגו")
        show_skippedShortcut_label.setFixedWidth(125)
        self.show_skippedShortcut_button = QPushButton(self)
        self.show_skippedShortcut_button.setFixedWidth(300)
        self.show_skippedShortcut_button.clicked.connect(lambda: self.showGetShortcut("show_skipped"))
        show_skippedShortcut_holder = QHBoxLayout()
        show_skippedShortcut_holder.addWidget(show_skippedShortcut_label)
        show_skippedShortcut_holder.addStretch()
        show_skippedShortcut_holder.addWidget(self.show_skippedShortcut_button)

        #####
        buttonShortcutsPart = QVBoxLayout()
        #####
        buttonShortcutsPart.addLayout(reviewer_flip_card_1Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_flip_card_2Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_flip_card_3Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_choice_1Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_choice_2Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_choice_3Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_choice_4Shortcut_holder)
        buttonShortcutsPart.addLayout(Skip_ButtonShortcut_holder)
        buttonShortcutsPart.addLayout(Info_ButtonShortcut_holder)
        buttonShortcutsPart.addLayout(Undo_ButtonShortcut_holder)
        buttonShortcutsPart.addLayout(Defer_ButtonShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_due_dateShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_mark_cardShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_edit_currentShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_bury_cardShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_bury_noteShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_suspend_cardShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_suspend_noteShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_card_infoShortcut_holder)
        buttonShortcutsPart.addLayout(hide_ansShortcut_holder)
        buttonShortcutsPart.addLayout(resched_addonShortcut_holder)
        buttonShortcutsPart.addLayout(show_skippedShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_flag_0Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_flag_2Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_flag_1Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_flag_3Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_set_flag_4Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_delete_noteShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_more_optionsShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_options_menuShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_pause_audioShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_play_recorded_voiceShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_record_voiceShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_replay_audio_2Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_replay_audio_1Shortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_seek_backwardShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_seek_forwardShortcut_holder)
        buttonShortcutsPart.addLayout(reviewer_previous_card_infoShortcut_holder)

        ########
        buttonShortcutsBox = QGroupBox("מקשי קיצור למסך המבחן")
        buttonShortcutsBox.setLayout(buttonShortcutsPart)
        ########
        layout = QVBoxLayout()
        layout.addWidget(buttonShortcutsBox)
        layout.addStretch()

        layout_holder = QWidget()
        layout_holder.setLayout(layout)
        self.tab2 = QScrollArea()
        self.tab2.setFixedWidth(640)
        self.tab2.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.tab2.setWidgetResizable(True)
        self.tab2.setWidget(layout_holder)

    def createThirdTab(self):

        Tab_label = QLabel("למעבר לשדה הבא יש להשתמש ב\"טאב\". למעבר לשדה הקודם יש להשתמש ב\"שיפט\" +\"טאב\".")
        add_card_close_windowShortcut_label = QLabel("סגור חלון הוספת כרטיס")
        add_card_close_windowShortcut_label.setFixedWidth(230)
        self.add_card_close_windowShortcut_button = QPushButton(self)
        self.add_card_close_windowShortcut_button.setFixedWidth(300)
        self.add_card_close_windowShortcut_button.clicked.connect(
            lambda: self.showGetShortcut(" editor_add_card_close_window"))
        add_card_close_windowShortcut_holder = QHBoxLayout()
        add_card_close_windowShortcut_holder.addWidget(add_card_close_windowShortcut_label)
        add_card_close_windowShortcut_holder.addStretch()
        add_card_close_windowShortcut_holder.addWidget(self.add_card_close_windowShortcut_button)
        editor_fontsizeShortcut_label = QLabel("גודל")
        editor_fontsizeShortcut_label.setFixedWidth(125)
        self.editor_fontsizeShortcut_button = QPushButton(self)
        self.editor_fontsizeShortcut_button.setFixedWidth(300)
        self.editor_fontsizeShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_fontsize"))
        editor_fontsizeShortcut_holder = QHBoxLayout()
        editor_fontsizeShortcut_holder.addWidget(editor_fontsizeShortcut_label)
        editor_fontsizeShortcut_holder.addStretch()
        editor_fontsizeShortcut_holder.addWidget(self.editor_fontsizeShortcut_button)
        editor_fontfamilyShortcut_label = QLabel("סוג גופן")
        editor_fontfamilyShortcut_label.setFixedWidth(125)
        self.editor_fontfamilyShortcut_button = QPushButton(self)
        self.editor_fontfamilyShortcut_button.setFixedWidth(300)
        self.editor_fontfamilyShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_fontfamily"))
        editor_fontfamilyShortcut_holder = QHBoxLayout()
        editor_fontfamilyShortcut_holder.addWidget(editor_fontfamilyShortcut_label)
        editor_fontfamilyShortcut_holder.addStretch()
        editor_fontfamilyShortcut_holder.addWidget(self.editor_fontfamilyShortcut_button)
        add_mediaShortcut_label = QLabel("צרף מדיה")
        add_mediaShortcut_label.setFixedWidth(230)
        self.add_mediaShortcut_button = QPushButton(self)
        self.add_mediaShortcut_button.setFixedWidth(300)
        self.add_mediaShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_add_media"))
        add_mediaShortcut_holder = QHBoxLayout()
        add_mediaShortcut_holder.addWidget(add_mediaShortcut_label)
        add_mediaShortcut_holder.addStretch()
        add_mediaShortcut_holder.addWidget(self.add_mediaShortcut_button)
        boldShortcut_label = QLabel("הדגשת טקסט ")
        boldShortcut_label.setFixedWidth(230)
        self.boldShortcut_button = QPushButton(self)
        self.boldShortcut_button.setFixedWidth(300)
        self.boldShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_bold"))
        boldShortcut_holder = QHBoxLayout()
        boldShortcut_holder.addWidget(boldShortcut_label)
        boldShortcut_holder.addStretch()
        boldShortcut_holder.addWidget(self.boldShortcut_button)
        card_layoutShortcut_label = QLabel("פריסת כרטיס")
        card_layoutShortcut_label.setFixedWidth(230)
        self.card_layoutShortcut_button = QPushButton(self)
        self.card_layoutShortcut_button.setFixedWidth(300)
        self.card_layoutShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_card_layout"))
        card_layoutShortcut_holder = QHBoxLayout()
        card_layoutShortcut_holder.addWidget(card_layoutShortcut_label)
        card_layoutShortcut_holder.addStretch()
        card_layoutShortcut_holder.addWidget(self.card_layoutShortcut_button)
        change_colShortcut_label = QLabel("שנה מאגר")
        change_colShortcut_label.setFixedWidth(230)
        self.change_colShortcut_button = QPushButton(self)
        self.change_colShortcut_button.setFixedWidth(300)
        self.change_colShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_change_col"))
        change_colShortcut_holder = QHBoxLayout()
        change_colShortcut_holder.addWidget(change_colShortcut_label)
        change_colShortcut_holder.addStretch()
        change_colShortcut_holder.addWidget(self.change_colShortcut_button)
        change_deckShortcut_label = QLabel("שנה חפיסה")
        change_deckShortcut_label.setFixedWidth(230)
        self.change_deckShortcut_button = QPushButton(self)
        self.change_deckShortcut_button.setFixedWidth(300)
        self.change_deckShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_change_deck"))
        change_deckShortcut_holder = QHBoxLayout()
        change_deckShortcut_holder.addWidget(change_deckShortcut_label)
        change_deckShortcut_holder.addStretch()
        change_deckShortcut_holder.addWidget(self.change_deckShortcut_button)
        change_note_typeShortcut_label = QLabel("שנה סוג רשומה")
        change_note_typeShortcut_label.setFixedWidth(230)
        self.change_note_typeShortcut_button = QPushButton(self)
        self.change_note_typeShortcut_button.setFixedWidth(300)
        self.change_note_typeShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_change_note_type"))
        change_note_typeShortcut_holder = QHBoxLayout()
        change_note_typeShortcut_holder.addWidget(change_note_typeShortcut_label)
        change_note_typeShortcut_holder.addStretch()
        change_note_typeShortcut_holder.addWidget(self.change_note_typeShortcut_button)
        clozeShortcut_label = QLabel("השלם את החסר")
        clozeShortcut_label.setFixedWidth(230)
        self.clozeShortcut_button = QPushButton(self)
        self.clozeShortcut_button.setFixedWidth(300)
        self.clozeShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_cloze"))
        clozeShortcut_holder = QHBoxLayout()
        clozeShortcut_holder.addWidget(clozeShortcut_label)
        clozeShortcut_holder.addStretch()
        clozeShortcut_holder.addWidget(self.clozeShortcut_button)
        # cloze_altShortcut_label = QLabel("cloze alt")
        # cloze_altShortcut_label.setFixedWidth(230)
        # self.cloze_altShortcut_button = QPushButton(self)
        # self.cloze_altShortcut_button.setFixedWidth(300)
        # self.cloze_altShortcut_button.clicked.connect(lambda: self.showGetShortcut("clozer"))
        # cloze_altShortcut_holder = QHBoxLayout()
        # cloze_altShortcut_holder.addWidget(cloze_altShortcut_label)
        # cloze_altShortcut_holder.addStretch()
        # cloze_altShortcut_holder.addWidget(self.cloze_altShortcut_button)
        # cloze_forced_incrementShortcut_label = QLabel("cloze forced increment")
        # cloze_forced_incrementShortcut_label.setFixedWidth(230)
        # self.cloze_forced_incrementShortcut_button = QPushButton(self)
        # self.cloze_forced_incrementShortcut_button.setFixedWidth(300)
        # self.cloze_forced_incrementShortcut_button.clicked.connect(lambda: self.showGetShortcut("clozus"))
        # cloze_forced_incrementShortcut_holder = QHBoxLayout()
        # cloze_forced_incrementShortcut_holder.addWidget(cloze_forced_incrementShortcut_label)
        # cloze_forced_incrementShortcut_holder.addStretch()
        # cloze_forced_incrementShortcut_holder.addWidget(self.cloze_forced_incrementShortcut_button)
        # cloze_no_incrementShortcut_label = QLabel("cloluz")
        # cloze_no_incrementShortcut_label.setFixedWidth(230)
        # self.cloze_no_incrementShortcut_button = QPushButton(self)
        # self.cloze_no_incrementShortcut_button.setFixedWidth(300)
        # self.cloze_no_incrementShortcut_button.clicked.connect(lambda: self.showGetShortcut("clozenoincrement"))
        # cloze_no_incrementShortcut_holder = QHBoxLayout()
        # cloze_no_incrementShortcut_holder.addWidget(cloze_no_incrementShortcut_label)
        # cloze_no_incrementShortcut_holder.addStretch()
        # cloze_no_incrementShortcut_holder.addWidget(self.cloze_no_incrementShortcut_button)
        confirm_add_cardShortcut_label = QLabel("אשר הוספת כרטיס")
        confirm_add_cardShortcut_label.setFixedWidth(230)
        self.confirm_add_cardShortcut_button = QPushButton(self)
        self.confirm_add_cardShortcut_button.setFixedWidth(300)
        self.confirm_add_cardShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_confirm_add_card"))
        confirm_add_cardShortcut_holder = QHBoxLayout()
        confirm_add_cardShortcut_holder.addWidget(confirm_add_cardShortcut_label)
        confirm_add_cardShortcut_holder.addStretch()
        confirm_add_cardShortcut_holder.addWidget(self.confirm_add_cardShortcut_button)
        focus_tagsShortcut_label = QLabel("עבור לשדה התגיות")
        focus_tagsShortcut_label.setFixedWidth(230)
        self.focus_tagsShortcut_button = QPushButton(self)
        self.focus_tagsShortcut_button.setFixedWidth(300)
        self.focus_tagsShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_focus_tags"))
        focus_tagsShortcut_holder = QHBoxLayout()
        focus_tagsShortcut_holder.addWidget(focus_tagsShortcut_label)
        focus_tagsShortcut_holder.addStretch()
        focus_tagsShortcut_holder.addWidget(self.focus_tagsShortcut_button)
        foregroundShortcut_label = QLabel("צבע טקסט")
        foregroundShortcut_label.setFixedWidth(230)
        self.foregroundShortcut_button = QPushButton(self)
        self.foregroundShortcut_button.setFixedWidth(300)
        self.foregroundShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_foreground"))
        foregroundShortcut_holder = QHBoxLayout()
        foregroundShortcut_holder.addWidget(foregroundShortcut_label)
        foregroundShortcut_holder.addStretch()
        foregroundShortcut_holder.addWidget(self.foregroundShortcut_button)
        italicShortcut_label = QLabel("טקסט אלכסוני")
        italicShortcut_label.setFixedWidth(230)
        self.italicShortcut_button = QPushButton(self)
        self.italicShortcut_button.setFixedWidth(300)
        self.italicShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_italic"))
        italicShortcut_holder = QHBoxLayout()
        italicShortcut_holder.addWidget(italicShortcut_label)
        italicShortcut_holder.addStretch()
        italicShortcut_holder.addWidget(self.italicShortcut_button)
        record_soundShortcut_label = QLabel("הקלט קול")
        record_soundShortcut_label.setFixedWidth(230)
        self.record_soundShortcut_button = QPushButton(self)
        self.record_soundShortcut_button.setFixedWidth(300)
        self.record_soundShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_record_sound"))
        record_soundShortcut_holder = QHBoxLayout()
        record_soundShortcut_holder.addWidget(record_soundShortcut_label)
        record_soundShortcut_holder.addStretch()
        record_soundShortcut_holder.addWidget(self.record_soundShortcut_button)
        remove_formatShortcut_label = QLabel("נקה עיצוב")
        remove_formatShortcut_label.setFixedWidth(230)
        self.remove_formatShortcut_button = QPushButton(self)
        self.remove_formatShortcut_button.setFixedWidth(300)
        self.remove_formatShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_remove_format"))
        remove_formatShortcut_holder = QHBoxLayout()
        remove_formatShortcut_holder.addWidget(remove_formatShortcut_label)
        remove_formatShortcut_holder.addStretch()
        remove_formatShortcut_holder.addWidget(self.remove_formatShortcut_button)
        subscriptShortcut_label = QLabel("כתב עליון")
        subscriptShortcut_label.setFixedWidth(230)
        self.subscriptShortcut_button = QPushButton(self)
        self.subscriptShortcut_button.setFixedWidth(300)
        self.subscriptShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_subscript"))
        subscriptShortcut_holder = QHBoxLayout()
        subscriptShortcut_holder.addWidget(subscriptShortcut_label)
        subscriptShortcut_holder.addStretch()
        subscriptShortcut_holder.addWidget(self.subscriptShortcut_button)
        superscriptShortcut_label = QLabel("כתב תחתון")
        superscriptShortcut_label.setFixedWidth(230)
        self.superscriptShortcut_button = QPushButton(self)
        self.superscriptShortcut_button.setFixedWidth(300)
        self.superscriptShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_superscript"))
        superscriptShortcut_holder = QHBoxLayout()
        superscriptShortcut_holder.addWidget(superscriptShortcut_label)
        superscriptShortcut_holder.addStretch()
        superscriptShortcut_holder.addWidget(self.superscriptShortcut_button)
        toggle_sticky_allShortcut_label = QLabel("זכור את כל השדות לשאלה הבאה")
        toggle_sticky_allShortcut_label.setFixedWidth(230)
        self.toggle_sticky_allShortcut_button = QPushButton(self)
        self.toggle_sticky_allShortcut_button.setFixedWidth(300)
        self.toggle_sticky_allShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_toggle_sticky_all"))
        toggle_sticky_allShortcut_holder = QHBoxLayout()
        toggle_sticky_allShortcut_holder.addWidget(toggle_sticky_allShortcut_label)
        toggle_sticky_allShortcut_holder.addStretch()
        toggle_sticky_allShortcut_holder.addWidget(self.toggle_sticky_allShortcut_button)
        toggle_sticky_currentShortcut_label = QLabel("זכור שדה נוכחי לשאלה הבאה")
        toggle_sticky_currentShortcut_label.setFixedWidth(230)
        self.toggle_sticky_currentShortcut_button = QPushButton(self)
        self.toggle_sticky_currentShortcut_button.setFixedWidth(300)
        self.toggle_sticky_currentShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("editor_toggle_sticky_current"))
        toggle_sticky_currentShortcut_holder = QHBoxLayout()
        toggle_sticky_currentShortcut_holder.addWidget(toggle_sticky_currentShortcut_label)
        toggle_sticky_currentShortcut_holder.addStretch()
        toggle_sticky_currentShortcut_holder.addWidget(self.toggle_sticky_currentShortcut_button)
        underlineShortcut_label = QLabel("קו תחתון")
        underlineShortcut_label.setFixedWidth(230)
        self.underlineShortcut_button = QPushButton(self)
        self.underlineShortcut_button.setFixedWidth(300)
        self.underlineShortcut_button.clicked.connect(lambda: self.showGetShortcut("editor_underline"))
        underlineShortcut_holder = QHBoxLayout()
        underlineShortcut_holder.addWidget(underlineShortcut_label)
        underlineShortcut_holder.addStretch()
        underlineShortcut_holder.addWidget(self.underlineShortcut_button)
        #remove_cloze_label = QLabel("הסרת סימוני השלם את החסר")
        #remove_cloze_label.setFixedWidth(230)
        #self.remove_cloze_button = QPushButton(self)
        #self.remove_cloze_button.setFixedWidth(300)
        #self.remove_cloze_button.clicked.connect(lambda: self.showGetShortcut("remove_cloze"))
        #remove_cloze_holder = QHBoxLayout()
        #remove_cloze_holder.addWidget(remove_cloze_label)
        #remove_cloze_holder.addStretch()
        #remove_cloze_holder.addWidget(self.remove_cloze_button)

        ###
        buttonShortcutsPart = QVBoxLayout()
        buttonShortcutsPart.addWidget(Tab_label)
        buttonShortcutsPart.addLayout(editor_fontfamilyShortcut_holder)
        buttonShortcutsPart.addLayout(editor_fontsizeShortcut_holder)
        buttonShortcutsPart.addLayout(focus_tagsShortcut_holder)
        buttonShortcutsPart.addLayout(toggle_sticky_currentShortcut_holder)
        buttonShortcutsPart.addLayout(toggle_sticky_allShortcut_holder)
        buttonShortcutsPart.addLayout(foregroundShortcut_holder)
        buttonShortcutsPart.addLayout(boldShortcut_holder)
        buttonShortcutsPart.addLayout(italicShortcut_holder)
        buttonShortcutsPart.addLayout(underlineShortcut_holder)
        buttonShortcutsPart.addLayout(subscriptShortcut_holder)
        buttonShortcutsPart.addLayout(superscriptShortcut_holder)
        buttonShortcutsPart.addLayout(remove_formatShortcut_holder)
        buttonShortcutsPart.addLayout(clozeShortcut_holder)
        buttonShortcutsPart.addLayout(card_layoutShortcut_holder)
        buttonShortcutsPart.addLayout(change_deckShortcut_holder)
        buttonShortcutsPart.addLayout(change_colShortcut_holder)
        buttonShortcutsPart.addLayout(add_mediaShortcut_holder)
        buttonShortcutsPart.addLayout(record_soundShortcut_holder)
        buttonShortcutsPart.addLayout(change_note_typeShortcut_holder)
        buttonShortcutsPart.addLayout(confirm_add_cardShortcut_holder)
        buttonShortcutsPart.addLayout(add_card_close_windowShortcut_holder)
        #buttonShortcutsPart.addLayout(remove_cloze_holder)
        # buttonShortcutsPart.addLayout(cloze_altShortcut_holder)
        # buttonShortcutsPart.addLayout(cloze_forced_incrementShortcut_holder)
        # buttonShortcutsPart.addLayout(cloze_no_incrementShortcut_holder)
        buttonShortcutsBox = QGroupBox("מקשי קיצור למסך הוספת שאלה")
        buttonShortcutsBox.setLayout(buttonShortcutsPart)

        #############
        color1Shortcut_label = QLabel("קיצור לצבע טקסט 1")
        color1Shortcut_label.setFixedWidth(125)
        self.fore_color1_button = QPushButton()
        self.fore_color1_button.clicked.connect(
            lambda: self.getNewColor("fore_color1", self.fore_color1_button, self.getcolorconfig(0, 0)))
        self.fore_color1_button.setFixedWidth(150)
        self.shortcutColor1_button = QPushButton()
        self.shortcutColor1_button.setFixedWidth(300)
        self.color1Shortcut_button = QPushButton(self)
        self.color1Shortcut_button.setFixedWidth(300)
        self.color1Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color1_shortcut"))
        color1Shortcut_holder = QHBoxLayout()
        color1Shortcut_holder.addWidget(color1Shortcut_label)
        color1Shortcut_holder.addStretch()
        color1Shortcut_holder.addWidget(self.fore_color1_button)
        color1Shortcut_holder.addWidget(self.color1Shortcut_button)
        color2Shortcut_label = QLabel("קיצור לצבע טקסט 2")
        color2Shortcut_label.setFixedWidth(125)
        self.fore_color2_button = QPushButton()
        self.fore_color2_button.clicked.connect(
            lambda: self.getNewColor("fore_color2", self.fore_color2_button, self.getcolorconfig(1, 0)))
        self.fore_color2_button.setFixedWidth(150)
        self.color2Shortcut_button = QPushButton(self)
        self.color2Shortcut_button.setFixedWidth(300)
        self.color2Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color2_shortcut"))
        color2Shortcut_holder = QHBoxLayout()
        color2Shortcut_holder.addWidget(color2Shortcut_label)
        color2Shortcut_holder.addStretch()
        color2Shortcut_holder.addWidget(self.fore_color2_button)
        color2Shortcut_holder.addWidget(self.color2Shortcut_button)
        color3Shortcut_label = QLabel("קיצור לצבע טקסט 3")
        color3Shortcut_label.setFixedWidth(125)
        self.fore_color3_button = QPushButton()
        self.fore_color3_button.clicked.connect(
            lambda: self.getNewColor("fore_color3", self.fore_color3_button, self.getcolorconfig(2, 0)))
        self.fore_color3_button.setFixedWidth(150)
        self.color3Shortcut_button = QPushButton(self)
        self.color3Shortcut_button.setFixedWidth(300)
        self.color3Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color3_shortcut"))
        color3Shortcut_holder = QHBoxLayout()
        color3Shortcut_holder.addWidget(color3Shortcut_label)
        color3Shortcut_holder.addStretch()
        color3Shortcut_holder.addWidget(self.fore_color3_button)
        color3Shortcut_holder.addWidget(self.color3Shortcut_button)
        color4Shortcut_label = QLabel("קיצור לצבע טקסט 4")
        color4Shortcut_label.setFixedWidth(125)
        self.fore_color4_button = QPushButton()
        self.fore_color4_button.clicked.connect(
            lambda: self.getNewColor("fore_color4", self.fore_color4_button, self.getcolorconfig(3, 0)))
        self.fore_color4_button.setFixedWidth(150)
        self.color4Shortcut_button = QPushButton(self)
        self.color4Shortcut_button.setFixedWidth(300)
        self.color4Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color4_shortcut"))
        color4Shortcut_holder = QHBoxLayout()
        color4Shortcut_holder.addWidget(color4Shortcut_label)
        color4Shortcut_holder.addStretch()
        color4Shortcut_holder.addWidget(self.fore_color4_button)
        color4Shortcut_holder.addWidget(self.color4Shortcut_button)
        color5Shortcut_label = QLabel("קיצור לצבע טקסט 5")
        color5Shortcut_label.setFixedWidth(125)
        self.fore_color5_button = QPushButton()
        self.fore_color5_button.clicked.connect(
            lambda: self.getNewColor("fore_color5", self.fore_color5_button, self.getcolorconfig(4, 0)))
        self.fore_color5_button.setFixedWidth(150)
        self.color5Shortcut_button = QPushButton(self)
        self.color5Shortcut_button.setFixedWidth(300)
        self.color5Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color5_shortcut"))
        color5Shortcut_holder = QHBoxLayout()
        color5Shortcut_holder.addWidget(color5Shortcut_label)
        color5Shortcut_holder.addStretch()
        color5Shortcut_holder.addWidget(self.fore_color5_button)
        color5Shortcut_holder.addWidget(self.color5Shortcut_button)
        color6Shortcut_label = QLabel("קיצור לצבע טקסט 6")
        color6Shortcut_label.setFixedWidth(125)
        self.fore_color6_button = QPushButton()
        self.fore_color6_button.clicked.connect(
            lambda: self.getNewColor("fore_color6", self.fore_color6_button, self.getcolorconfig(5, 0)))
        self.fore_color6_button.setFixedWidth(150)
        self.color6Shortcut_button = QPushButton(self)
        self.color6Shortcut_button.setFixedWidth(300)
        self.color6Shortcut_button.clicked.connect(lambda: self.showGetShortcut("color6_shortcut"))
        color6Shortcut_holder = QHBoxLayout()
        color6Shortcut_holder.addWidget(color6Shortcut_label)
        color6Shortcut_holder.addStretch()
        color6Shortcut_holder.addWidget(self.fore_color6_button)
        color6Shortcut_holder.addWidget(self.color6Shortcut_button)
        ###
        buttonShortcutsPart2 = QVBoxLayout()
        ####               2
        buttonShortcutsPart2.addLayout(color1Shortcut_holder)
        buttonShortcutsPart2.addLayout(color2Shortcut_holder)
        buttonShortcutsPart2.addLayout(color3Shortcut_holder)
        buttonShortcutsPart2.addLayout(color4Shortcut_holder)
        buttonShortcutsPart2.addLayout(color5Shortcut_holder)
        buttonShortcutsPart2.addLayout(color6Shortcut_holder)
        #######
        buttonShortcutsBox2 = QGroupBox("קיצורי מקשים לשינוי צבע")
        buttonShortcutsBox2.setLayout(buttonShortcutsPart2)
        #####
        #    layout = QVBoxLayout()
        #    layout.addWidget(buttonShortcutsBox2)
        #    layout.addStretch()
        #
        #    layout_holder = QWidget()
        #    layout_holder.setLayout(layout)
        #    self.tab9 = QScrollArea()
        #    self.tab9.setFixedWidth(640)
        #    self.tab9.setAlignment(Qt.AlignHCenter)
        #    self.tab9.setWidgetResizable(True)
        #    self.tab9.setWidget(layout_holder)
        ###################################
        layout = QVBoxLayout()
        layout.addWidget(buttonShortcutsBox)
        layout.addWidget(buttonShortcutsBox2)
        layout.addStretch()
        # self.tab3 = QWidget()
        # self.tab3.setLayout(layout)

        layout_holder = QWidget()
        layout_holder.setLayout(layout)
        self.tab3 = QScrollArea()
        self.tab3.setFixedWidth(640)
        self.tab3.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.tab3.setWidgetResizable(True)
        self.tab3.setWidget(layout_holder)

    def createFourthTab(self):
        begin = self.begin
        end = self.end
        images = self.images
        ################################

        window_browser_add_noteShortcut_label = QLabel("הוסף רשומה")
        window_browser_add_noteShortcut_label.setFixedWidth(230)
        self.window_browser_add_noteShortcut_button = QPushButton(self)
        self.window_browser_add_noteShortcut_button.setFixedWidth(300)
        self.window_browser_add_noteShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_add_note"))
        window_browser_add_noteShortcut_holder = QHBoxLayout()
        window_browser_add_noteShortcut_holder.addWidget(window_browser_add_noteShortcut_label)
        window_browser_add_noteShortcut_holder.addStretch()
        window_browser_add_noteShortcut_holder.addWidget(self.window_browser_add_noteShortcut_button)
        window_browser_add_tagShortcut_label = QLabel("הוסף תגית")
        window_browser_add_tagShortcut_label.setFixedWidth(230)
        self.window_browser_add_tagShortcut_button = QPushButton(self)
        self.window_browser_add_tagShortcut_button.setFixedWidth(300)
        self.window_browser_add_tagShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_add_tag"))
        window_browser_add_tagShortcut_holder = QHBoxLayout()
        window_browser_add_tagShortcut_holder.addWidget(window_browser_add_tagShortcut_label)
        window_browser_add_tagShortcut_holder.addStretch()
        window_browser_add_tagShortcut_holder.addWidget(self.window_browser_add_tagShortcut_button)
        window_browser_change_deckShortcut_label = QLabel("שנה חפיסה")
        window_browser_change_deckShortcut_label.setFixedWidth(230)
        self.window_browser_change_deckShortcut_button = QPushButton(self)
        self.window_browser_change_deckShortcut_button.setFixedWidth(300)
        self.window_browser_change_deckShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_change_deck"))
        window_browser_change_deckShortcut_holder = QHBoxLayout()
        window_browser_change_deckShortcut_holder.addWidget(window_browser_change_deckShortcut_label)
        window_browser_change_deckShortcut_holder.addStretch()
        window_browser_change_deckShortcut_holder.addWidget(self.window_browser_change_deckShortcut_button)
        window_browser_change_note_typeShortcut_label = QLabel("שנה סוג רשומה")
        window_browser_change_note_typeShortcut_label.setFixedWidth(230)
        self.window_browser_change_note_typeShortcut_button = QPushButton(self)
        self.window_browser_change_note_typeShortcut_button.setFixedWidth(300)
        self.window_browser_change_note_typeShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_change_note_type"))
        window_browser_change_note_typeShortcut_holder = QHBoxLayout()
        window_browser_change_note_typeShortcut_holder.addWidget(window_browser_change_note_typeShortcut_label)
        window_browser_change_note_typeShortcut_holder.addStretch()
        window_browser_change_note_typeShortcut_holder.addWidget(self.window_browser_change_note_typeShortcut_button)
        window_browser_clear_unused_tagsShortcut_label = QLabel("נקה תגיות שאינן בשימוש")
        window_browser_clear_unused_tagsShortcut_label.setFixedWidth(230)
        self.window_browser_clear_unused_tagsShortcut_button = QPushButton(self)
        self.window_browser_clear_unused_tagsShortcut_button.setFixedWidth(300)
        self.window_browser_clear_unused_tagsShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_clear_unused_tags"))
        window_browser_clear_unused_tagsShortcut_holder = QHBoxLayout()
        window_browser_clear_unused_tagsShortcut_holder.addWidget(window_browser_clear_unused_tagsShortcut_label)
        window_browser_clear_unused_tagsShortcut_holder.addStretch()
        window_browser_clear_unused_tagsShortcut_holder.addWidget(self.window_browser_clear_unused_tagsShortcut_button)
        browser_refreshShortcut_label = QLabel("רענן חלון דפדוף")
        browser_refreshShortcut_label.setFixedWidth(125)
        self.browser_refreshShortcut_button = QPushButton(self)
        self.browser_refreshShortcut_button.setFixedWidth(300)
        self.browser_refreshShortcut_button.clicked.connect(lambda: self.showGetShortcut("browser_refresh"))
        browser_refreshShortcut_holder = QHBoxLayout()
        browser_refreshShortcut_holder.addWidget(browser_refreshShortcut_label)
        browser_refreshShortcut_holder.addStretch()
        browser_refreshShortcut_holder.addWidget(self.browser_refreshShortcut_button)
        window_browser_closeShortcut_label = QLabel("סגור חלון דפדוף")
        window_browser_closeShortcut_label.setFixedWidth(230)
        self.window_browser_closeShortcut_button = QPushButton(self)
        self.window_browser_closeShortcut_button.setFixedWidth(300)
        self.window_browser_closeShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_close"))
        window_browser_closeShortcut_holder = QHBoxLayout()
        window_browser_closeShortcut_holder.addWidget(window_browser_closeShortcut_label)
        window_browser_closeShortcut_holder.addStretch()
        window_browser_closeShortcut_holder.addWidget(self.window_browser_closeShortcut_button)
        window_browser_deleteShortcut_label = QLabel("מחק")
        window_browser_deleteShortcut_label.setFixedWidth(230)
        self.window_browser_deleteShortcut_button = QPushButton(self)
        self.window_browser_deleteShortcut_button.setFixedWidth(300)
        self.window_browser_deleteShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_delete"))
        window_browser_deleteShortcut_holder = QHBoxLayout()
        window_browser_deleteShortcut_holder.addWidget(window_browser_deleteShortcut_label)
        window_browser_deleteShortcut_holder.addStretch()
        window_browser_deleteShortcut_holder.addWidget(self.window_browser_deleteShortcut_button)
        window_browser_filterShortcut_label = QLabel("הוסף מסננים לחיפוש")
        window_browser_filterShortcut_label.setFixedWidth(230)
        self.window_browser_filterShortcut_button = QPushButton(self)
        self.window_browser_filterShortcut_button.setFixedWidth(300)
        self.window_browser_filterShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_filter"))
        window_browser_filterShortcut_holder = QHBoxLayout()
        window_browser_filterShortcut_holder.addWidget(window_browser_filterShortcut_label)
        window_browser_filterShortcut_holder.addStretch()
        window_browser_filterShortcut_holder.addWidget(self.window_browser_filterShortcut_button)
        window_browser_findShortcut_label = QLabel("חפש")
        window_browser_findShortcut_label.setFixedWidth(230)
        self.window_browser_findShortcut_button = QPushButton(self)
        self.window_browser_findShortcut_button.setFixedWidth(300)
        self.window_browser_findShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_find"))
        window_browser_findShortcut_holder = QHBoxLayout()
        window_browser_findShortcut_holder.addWidget(window_browser_findShortcut_label)
        window_browser_findShortcut_holder.addStretch()
        window_browser_findShortcut_holder.addWidget(self.window_browser_findShortcut_button)
        window_browser_find_and_replaceShortcut_label = QLabel("חיפוש והחלפה")
        window_browser_find_and_replaceShortcut_label.setFixedWidth(230)
        self.window_browser_find_and_replaceShortcut_button = QPushButton(self)
        self.window_browser_find_and_replaceShortcut_button.setFixedWidth(300)
        self.window_browser_find_and_replaceShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_find_and_replace"))
        window_browser_find_and_replaceShortcut_holder = QHBoxLayout()
        window_browser_find_and_replaceShortcut_holder.addWidget(window_browser_find_and_replaceShortcut_label)
        window_browser_find_and_replaceShortcut_holder.addStretch()
        window_browser_find_and_replaceShortcut_holder.addWidget(self.window_browser_find_and_replaceShortcut_button)
        window_browser_find_duplicatesShortcut_label = QLabel("מצא כפולים")
        window_browser_find_duplicatesShortcut_label.setFixedWidth(230)
        self.window_browser_find_duplicatesShortcut_button = QPushButton(self)
        self.window_browser_find_duplicatesShortcut_button.setFixedWidth(300)
        self.window_browser_find_duplicatesShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_find_duplicates"))
        window_browser_find_duplicatesShortcut_holder = QHBoxLayout()
        window_browser_find_duplicatesShortcut_holder.addWidget(window_browser_find_duplicatesShortcut_label)
        window_browser_find_duplicatesShortcut_holder.addStretch()
        window_browser_find_duplicatesShortcut_holder.addWidget(self.window_browser_find_duplicatesShortcut_button)
        window_browser_first_cardShortcut_label = QLabel("עבור לכרטיס הראשון ברשימה")
        window_browser_first_cardShortcut_label.setFixedWidth(230)
        self.window_browser_first_cardShortcut_button = QPushButton(self)
        self.window_browser_first_cardShortcut_button.setFixedWidth(300)
        self.window_browser_first_cardShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_first_card"))
        window_browser_first_cardShortcut_holder = QHBoxLayout()
        window_browser_first_cardShortcut_holder.addWidget(window_browser_first_cardShortcut_label)
        window_browser_first_cardShortcut_holder.addStretch()
        window_browser_first_cardShortcut_holder.addWidget(self.window_browser_first_cardShortcut_button)
        window_browser_flag_blueShortcut_label = QLabel("סמן בדגל כחול")
        window_browser_flag_blueShortcut_label.setFixedWidth(230)
        self.window_browser_flag_blueShortcut_button = QPushButton(self)
        self.window_browser_flag_blueShortcut_button.setFixedWidth(300)
        self.window_browser_flag_blueShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_flag_blue"))
        window_browser_flag_blueShortcut_holder = QHBoxLayout()
        window_browser_flag_blueShortcut_holder.addWidget(window_browser_flag_blueShortcut_label)
        window_browser_flag_blueShortcut_holder.addStretch()
        window_browser_flag_blueShortcut_holder.addWidget(self.window_browser_flag_blueShortcut_button)
        window_browser_flag_greenShortcut_label = QLabel("סמן בדגל ירוק")
        window_browser_flag_greenShortcut_label.setFixedWidth(230)
        self.window_browser_flag_greenShortcut_button = QPushButton(self)
        self.window_browser_flag_greenShortcut_button.setFixedWidth(300)
        self.window_browser_flag_greenShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_flag_green"))
        window_browser_flag_greenShortcut_holder = QHBoxLayout()
        window_browser_flag_greenShortcut_holder.addWidget(window_browser_flag_greenShortcut_label)
        window_browser_flag_greenShortcut_holder.addStretch()
        window_browser_flag_greenShortcut_holder.addWidget(self.window_browser_flag_greenShortcut_button)
        window_browser_flag_orangeShortcut_label = QLabel("סמן בדגל כתוב")
        window_browser_flag_orangeShortcut_label.setFixedWidth(230)
        self.window_browser_flag_orangeShortcut_button = QPushButton(self)
        self.window_browser_flag_orangeShortcut_button.setFixedWidth(300)
        self.window_browser_flag_orangeShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_flag_orange"))
        window_browser_flag_orangeShortcut_holder = QHBoxLayout()
        window_browser_flag_orangeShortcut_holder.addWidget(window_browser_flag_orangeShortcut_label)
        window_browser_flag_orangeShortcut_holder.addStretch()
        window_browser_flag_orangeShortcut_holder.addWidget(self.window_browser_flag_orangeShortcut_button)
        window_browser_flag_redShortcut_label = QLabel("סמן בדגל אדום")
        window_browser_flag_redShortcut_label.setFixedWidth(230)
        self.window_browser_flag_redShortcut_button = QPushButton(self)
        self.window_browser_flag_redShortcut_button.setFixedWidth(300)
        self.window_browser_flag_redShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_flag_red"))
        window_browser_flag_redShortcut_holder = QHBoxLayout()
        window_browser_flag_redShortcut_holder.addWidget(window_browser_flag_redShortcut_label)
        window_browser_flag_redShortcut_holder.addStretch()
        window_browser_flag_redShortcut_holder.addWidget(self.window_browser_flag_redShortcut_button)
        window_browser_goto_card_listShortcut_label = QLabel("עבור לרשימת הכרטיסים")
        window_browser_goto_card_listShortcut_label.setFixedWidth(230)
        self.window_browser_goto_card_listShortcut_button = QPushButton(self)
        self.window_browser_goto_card_listShortcut_button.setFixedWidth(300)
        self.window_browser_goto_card_listShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_goto_card_list"))
        window_browser_goto_card_listShortcut_holder = QHBoxLayout()
        window_browser_goto_card_listShortcut_holder.addWidget(window_browser_goto_card_listShortcut_label)
        window_browser_goto_card_listShortcut_holder.addStretch()
        window_browser_goto_card_listShortcut_holder.addWidget(self.window_browser_goto_card_listShortcut_button)
        window_browser_goto_next_noteShortcut_label = QLabel("עבור לכרטיס הבא")
        window_browser_goto_next_noteShortcut_label.setFixedWidth(230)
        self.window_browser_goto_next_noteShortcut_button = QPushButton(self)
        self.window_browser_goto_next_noteShortcut_button.setFixedWidth(300)
        self.window_browser_goto_next_noteShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_goto_next_note"))
        window_browser_goto_next_noteShortcut_holder = QHBoxLayout()
        window_browser_goto_next_noteShortcut_holder.addWidget(window_browser_goto_next_noteShortcut_label)
        window_browser_goto_next_noteShortcut_holder.addStretch()
        window_browser_goto_next_noteShortcut_holder.addWidget(self.window_browser_goto_next_noteShortcut_button)
        window_browser_goto_noteShortcut_label = QLabel("שנה למצב רשומות")
        window_browser_goto_noteShortcut_label.setFixedWidth(230)
        self.window_browser_goto_noteShortcut_button = QPushButton(self)
        self.window_browser_goto_noteShortcut_button.setFixedWidth(300)
        self.window_browser_goto_noteShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_goto_note"))
        window_browser_goto_noteShortcut_holder = QHBoxLayout()
        window_browser_goto_noteShortcut_holder.addWidget(window_browser_goto_noteShortcut_label)
        window_browser_goto_noteShortcut_holder.addStretch()
        window_browser_goto_noteShortcut_holder.addWidget(self.window_browser_goto_noteShortcut_button)
        window_browser_goto_previous_noteShortcut_label = QLabel("עבור לכרטיס קודם")
        window_browser_goto_previous_noteShortcut_label.setFixedWidth(230)
        self.window_browser_goto_previous_noteShortcut_button = QPushButton(self)
        self.window_browser_goto_previous_noteShortcut_button.setFixedWidth(300)
        self.window_browser_goto_previous_noteShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_goto_previous_note"))
        window_browser_goto_previous_noteShortcut_holder = QHBoxLayout()
        window_browser_goto_previous_noteShortcut_holder.addWidget(window_browser_goto_previous_noteShortcut_label)
        window_browser_goto_previous_noteShortcut_holder.addStretch()
        window_browser_goto_previous_noteShortcut_holder.addWidget(
            self.window_browser_goto_previous_noteShortcut_button)
        window_browser_goto_sidebarShortcut_label = QLabel("עבור לסרגל צד")
        window_browser_goto_sidebarShortcut_label.setFixedWidth(230)
        self.window_browser_goto_sidebarShortcut_button = QPushButton(self)
        self.window_browser_goto_sidebarShortcut_button.setFixedWidth(300)
        self.window_browser_goto_sidebarShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_goto_sidebar"))
        window_browser_goto_sidebarShortcut_holder = QHBoxLayout()
        window_browser_goto_sidebarShortcut_holder.addWidget(window_browser_goto_sidebarShortcut_label)
        window_browser_goto_sidebarShortcut_holder.addStretch()
        window_browser_goto_sidebarShortcut_holder.addWidget(self.window_browser_goto_sidebarShortcut_button)
        #  window_browser_guideShortcut_label = QLabel("מדריך")
        #  window_browser_guideShortcut_label.setFixedWidth(230)
        #  self.window_browser_guideShortcut_button = QPushButton(self)
        #  self.window_browser_guideShortcut_button.setFixedWidth(300)
        #  self.window_browser_guideShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_guide"))
        #  window_browser_guideShortcut_holder = QHBoxLayout()
        #  window_browser_guideShortcut_holder.addWidget(window_browser_guideShortcut_label)
        #  window_browser_guideShortcut_holder.addStretch()
        #  window_browser_guideShortcut_holder.addWidget(self.window_browser_guideShortcut_button)
        window_browser_infoShortcut_label = QLabel("מידע כרטיס")
        window_browser_infoShortcut_label.setFixedWidth(230)
        self.window_browser_infoShortcut_button = QPushButton(self)
        self.window_browser_infoShortcut_button.setFixedWidth(300)
        self.window_browser_infoShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_info"))
        window_browser_infoShortcut_holder = QHBoxLayout()
        window_browser_infoShortcut_holder.addWidget(window_browser_infoShortcut_label)
        window_browser_infoShortcut_holder.addStretch()
        window_browser_infoShortcut_holder.addWidget(self.window_browser_infoShortcut_button)
        window_browser_invert_selectionShortcut_label = QLabel("בטל בחירה")
        window_browser_invert_selectionShortcut_label.setFixedWidth(230)
        self.window_browser_invert_selectionShortcut_button = QPushButton(self)
        self.window_browser_invert_selectionShortcut_button.setFixedWidth(300)
        self.window_browser_invert_selectionShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_invert_selection"))
        window_browser_invert_selectionShortcut_holder = QHBoxLayout()
        window_browser_invert_selectionShortcut_holder.addWidget(window_browser_invert_selectionShortcut_label)
        window_browser_invert_selectionShortcut_holder.addStretch()
        window_browser_invert_selectionShortcut_holder.addWidget(self.window_browser_invert_selectionShortcut_button)
        window_browser_last_cardShortcut_label = QLabel("עבור לכרטיס אחרון")
        window_browser_last_cardShortcut_label.setFixedWidth(230)
        self.window_browser_last_cardShortcut_button = QPushButton(self)
        self.window_browser_last_cardShortcut_button.setFixedWidth(300)
        self.window_browser_last_cardShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_last_card"))
        window_browser_last_cardShortcut_holder = QHBoxLayout()
        window_browser_last_cardShortcut_holder.addWidget(window_browser_last_cardShortcut_label)
        window_browser_last_cardShortcut_holder.addStretch()
        window_browser_last_cardShortcut_holder.addWidget(self.window_browser_last_cardShortcut_button)
        window_browser_manage_note_typesShortcut_label = QLabel("נהל סוגי רשומות")
        window_browser_manage_note_typesShortcut_label.setFixedWidth(230)
        self.window_browser_manage_note_typesShortcut_button = QPushButton(self)
        self.window_browser_manage_note_typesShortcut_button.setFixedWidth(300)
        self.window_browser_manage_note_typesShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_manage_note_types"))
        window_browser_manage_note_typesShortcut_holder = QHBoxLayout()
        window_browser_manage_note_typesShortcut_holder.addWidget(window_browser_manage_note_typesShortcut_label)
        window_browser_manage_note_typesShortcut_holder.addStretch()
        window_browser_manage_note_typesShortcut_holder.addWidget(self.window_browser_manage_note_typesShortcut_button)
        window_browser_previewShortcut_label = QLabel("הצג את השאלה בתצוגה מקדימה")
        window_browser_previewShortcut_label.setFixedWidth(230)
        self.window_browser_previewShortcut_button = QPushButton(self)
        self.window_browser_previewShortcut_button.setFixedWidth(300)
        self.window_browser_previewShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_preview"))
        window_browser_previewShortcut_holder = QHBoxLayout()
        window_browser_previewShortcut_holder.addWidget(window_browser_previewShortcut_label)
        window_browser_previewShortcut_holder.addStretch()
        window_browser_previewShortcut_holder.addWidget(self.window_browser_previewShortcut_button)
        window_browser_remove_current_filterShortcut_label = QLabel("נקה חיפוש נוכחי")
        window_browser_remove_current_filterShortcut_label.setFixedWidth(230)
        self.window_browser_remove_current_filterShortcut_button = QPushButton(self)
        self.window_browser_remove_current_filterShortcut_button.setFixedWidth(300)
        self.window_browser_remove_current_filterShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_remove_current_filter"))
        window_browser_remove_current_filterShortcut_holder = QHBoxLayout()
        window_browser_remove_current_filterShortcut_holder.addWidget(
            window_browser_remove_current_filterShortcut_label)
        window_browser_remove_current_filterShortcut_holder.addStretch()
        window_browser_remove_current_filterShortcut_holder.addWidget(
            self.window_browser_remove_current_filterShortcut_button)
        window_browser_remove_tagShortcut_label = QLabel("הסר תגית")
        window_browser_remove_tagShortcut_label.setFixedWidth(230)
        self.window_browser_remove_tagShortcut_button = QPushButton(self)
        self.window_browser_remove_tagShortcut_button.setFixedWidth(300)
        self.window_browser_remove_tagShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_remove_tag"))
        window_browser_remove_tagShortcut_holder = QHBoxLayout()
        window_browser_remove_tagShortcut_holder.addWidget(window_browser_remove_tagShortcut_label)
        window_browser_remove_tagShortcut_holder.addStretch()
        window_browser_remove_tagShortcut_holder.addWidget(self.window_browser_remove_tagShortcut_button)
        window_browser_repositionShortcut_label = QLabel("מקם מחדש בסדר החזרה")
        window_browser_repositionShortcut_label.setFixedWidth(230)
        self.window_browser_repositionShortcut_button = QPushButton(self)
        self.window_browser_repositionShortcut_button.setFixedWidth(300)
        self.window_browser_repositionShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_reposition"))
        window_browser_repositionShortcut_holder = QHBoxLayout()
        window_browser_repositionShortcut_holder.addWidget(window_browser_repositionShortcut_label)
        window_browser_repositionShortcut_holder.addStretch()
        window_browser_repositionShortcut_holder.addWidget(self.window_browser_repositionShortcut_button)
        window_browser_rescheduleShortcut_label = QLabel("תזמן מחדש")
        window_browser_rescheduleShortcut_label.setFixedWidth(230)
        self.window_browser_rescheduleShortcut_button = QPushButton(self)
        self.window_browser_rescheduleShortcut_button.setFixedWidth(300)
        self.window_browser_rescheduleShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_reschedule"))
        window_browser_rescheduleShortcut_holder = QHBoxLayout()
        window_browser_rescheduleShortcut_holder.addWidget(window_browser_rescheduleShortcut_label)
        window_browser_rescheduleShortcut_holder.addStretch()
        window_browser_rescheduleShortcut_holder.addWidget(self.window_browser_rescheduleShortcut_button)
        window_browser_save_current_filterShortcut_label = QLabel("שמור חיפוש נוכחי?")
        window_browser_save_current_filterShortcut_label.setFixedWidth(230)
        self.window_browser_save_current_filterShortcut_button = QPushButton(self)
        self.window_browser_save_current_filterShortcut_button.setFixedWidth(300)
        self.window_browser_save_current_filterShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_save_current_filter"))
        window_browser_save_current_filterShortcut_holder = QHBoxLayout()
        window_browser_save_current_filterShortcut_holder.addWidget(window_browser_save_current_filterShortcut_label)
        window_browser_save_current_filterShortcut_holder.addStretch()
        window_browser_save_current_filterShortcut_holder.addWidget(
            self.window_browser_save_current_filterShortcut_button)
        window_browser_select_allShortcut_label = QLabel("בחר הכל")
        window_browser_select_allShortcut_label.setFixedWidth(230)
        self.window_browser_select_allShortcut_button = QPushButton(self)
        self.window_browser_select_allShortcut_button.setFixedWidth(300)
        self.window_browser_select_allShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_select_all"))
        window_browser_select_allShortcut_holder = QHBoxLayout()
        window_browser_select_allShortcut_holder.addWidget(window_browser_select_allShortcut_label)
        window_browser_select_allShortcut_holder.addStretch()
        window_browser_select_allShortcut_holder.addWidget(self.window_browser_select_allShortcut_button)
        window_browser_select_notesShortcut_label = QLabel("בחר רשומות")
        window_browser_select_notesShortcut_label.setFixedWidth(230)
        self.window_browser_select_notesShortcut_button = QPushButton(self)
        self.window_browser_select_notesShortcut_button.setFixedWidth(300)
        self.window_browser_select_notesShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_select_notes"))
        window_browser_select_notesShortcut_holder = QHBoxLayout()
        window_browser_select_notesShortcut_holder.addWidget(window_browser_select_notesShortcut_label)
        window_browser_select_notesShortcut_holder.addStretch()
        window_browser_select_notesShortcut_holder.addWidget(self.window_browser_select_notesShortcut_button)
        window_browser_sidebar_searchShortcut_label = QLabel("חיפוש בסרגל צד")
        window_browser_sidebar_searchShortcut_label.setFixedWidth(230)
        self.window_browser_sidebar_searchShortcut_button = QPushButton(self)
        self.window_browser_sidebar_searchShortcut_button.setFixedWidth(300)
        self.window_browser_sidebar_searchShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_sidebar_search"))
        window_browser_sidebar_searchShortcut_holder = QHBoxLayout()
        window_browser_sidebar_searchShortcut_holder.addWidget(window_browser_sidebar_searchShortcut_label)
        window_browser_sidebar_searchShortcut_holder.addStretch()
        window_browser_sidebar_searchShortcut_holder.addWidget(self.window_browser_sidebar_searchShortcut_button)
        window_browser_sidebar_selectShortcut_label = QLabel("בחר בסרגל צד")
        window_browser_sidebar_selectShortcut_label.setFixedWidth(230)
        self.window_browser_sidebar_selectShortcut_button = QPushButton(self)
        self.window_browser_sidebar_selectShortcut_button.setFixedWidth(300)
        self.window_browser_sidebar_selectShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_sidebar_select"))
        window_browser_sidebar_selectShortcut_holder = QHBoxLayout()
        window_browser_sidebar_selectShortcut_holder.addWidget(window_browser_sidebar_selectShortcut_label)
        window_browser_sidebar_selectShortcut_holder.addStretch()
        window_browser_sidebar_selectShortcut_holder.addWidget(self.window_browser_sidebar_selectShortcut_button)
        window_browser_suspendShortcut_label = QLabel("השהה")
        window_browser_suspendShortcut_label.setFixedWidth(230)
        self.window_browser_suspendShortcut_button = QPushButton(self)
        self.window_browser_suspendShortcut_button.setFixedWidth(300)
        self.window_browser_suspendShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_suspend"))
        window_browser_suspendShortcut_holder = QHBoxLayout()
        window_browser_suspendShortcut_holder.addWidget(window_browser_suspendShortcut_label)
        window_browser_suspendShortcut_holder.addStretch()
        window_browser_suspendShortcut_holder.addWidget(self.window_browser_suspendShortcut_button)
        window_browser_toggle_markShortcut_label = QLabel("סמן/בטל סימון")
        window_browser_toggle_markShortcut_label.setFixedWidth(230)
        self.window_browser_toggle_markShortcut_button = QPushButton(self)
        self.window_browser_toggle_markShortcut_button.setFixedWidth(300)
        self.window_browser_toggle_markShortcut_button.clicked.connect(
            lambda: self.showGetShortcut("window_browser_toggle_mark"))
        window_browser_toggle_markShortcut_holder = QHBoxLayout()
        window_browser_toggle_markShortcut_holder.addWidget(window_browser_toggle_markShortcut_label)
        window_browser_toggle_markShortcut_holder.addStretch()
        window_browser_toggle_markShortcut_holder.addWidget(self.window_browser_toggle_markShortcut_button)
        window_browser_undoShortcut_label = QLabel("בטל פעולה אחרונה")
        window_browser_undoShortcut_label.setFixedWidth(230)
        self.window_browser_undoShortcut_button = QPushButton(self)
        self.window_browser_undoShortcut_button.setFixedWidth(300)
        self.window_browser_undoShortcut_button.clicked.connect(lambda: self.showGetShortcut("window_browser_undo"))
        window_browser_undoShortcut_holder = QHBoxLayout()
        window_browser_undoShortcut_holder.addWidget(window_browser_undoShortcut_label)
        window_browser_undoShortcut_holder.addStretch()
        window_browser_undoShortcut_holder.addWidget(self.window_browser_undoShortcut_button)

        #####
        buttonShortcutsPart = QVBoxLayout()
        #####
        buttonShortcutsPart.addLayout(window_browser_add_noteShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_change_deckShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_change_note_typeShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_add_tagShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_remove_tagShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_clear_unused_tagsShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_previewShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_infoShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_repositionShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_rescheduleShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_suspendShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_toggle_markShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_flag_blueShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_flag_greenShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_flag_redShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_flag_orangeShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_undoShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_deleteShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_findShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_filterShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_remove_current_filterShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_save_current_filterShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_find_and_replaceShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_find_duplicatesShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_goto_card_listShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_goto_next_noteShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_goto_previous_noteShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_goto_sidebarShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_sidebar_searchShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_sidebar_selectShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_select_notesShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_first_cardShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_last_cardShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_select_allShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_invert_selectionShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_goto_noteShortcut_holder)
        #   buttonShortcutsPart.addLayout(window_browser_guideShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_manage_note_typesShortcut_holder)
        buttonShortcutsPart.addLayout(browser_refreshShortcut_holder)
        buttonShortcutsPart.addLayout(window_browser_closeShortcut_holder)

        ########
        buttonShortcutsBox = QGroupBox("מקשי קיצור למסך דפדוף")
        buttonShortcutsBox.setLayout(buttonShortcutsPart)

        ########
        layout = QVBoxLayout()
        layout.addWidget(buttonShortcutsBox)
        layout.addStretch()

        layout_holder = QWidget()
        layout_holder.setLayout(layout)
        self.tab4 = QScrollArea()
        self.tab4.setFixedWidth(640)
        self.tab4.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.tab4.setWidgetResizable(True)
        self.tab4.setWidget(layout_holder)

    def createFifthTab(self):
        begin = self.begin
        end = self.end
        images = self.images
        ################################

        Q_forec1Shortcut_label = QLabel("צבע טקסט 1")
        Q_forec1Shortcut_label.setFixedWidth(125)
        self.Qccolor1Shortcut_button = QPushButton()
        self.Qccolor1Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor1", self.Qccolor1Shortcut_button, C_Qccolor1_shortcut))
        self.Qccolor1Shortcut_button.setFixedWidth(150)
        self.Q_forec1Shortcut_button = QPushButton(self)
        self.Q_forec1Shortcut_button.setFixedWidth(300)
        self.Q_forec1Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec1"))
        Q_forec1Shortcut_holder = QHBoxLayout()
        Q_forec1Shortcut_holder.addWidget(Q_forec1Shortcut_label)
        Q_forec1Shortcut_holder.addStretch()
        Q_forec1Shortcut_holder.addWidget(self.Qccolor1Shortcut_button)
        Q_forec1Shortcut_holder.addWidget(self.Q_forec1Shortcut_button)
        Q_forec2Shortcut_label = QLabel("צבע טקסט 2")
        Q_forec2Shortcut_label.setFixedWidth(125)
        self.Qccolor2Shortcut_button = QPushButton()
        self.Qccolor2Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor2", self.Qccolor2Shortcut_button, C_Qccolor2_shortcut))
        self.Qccolor2Shortcut_button.setFixedWidth(150)
        self.Q_forec2Shortcut_button = QPushButton(self)
        self.Q_forec2Shortcut_button.setFixedWidth(300)
        self.Q_forec2Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec2"))
        Q_forec2Shortcut_holder = QHBoxLayout()
        Q_forec2Shortcut_holder.addWidget(Q_forec2Shortcut_label)
        Q_forec2Shortcut_holder.addStretch()
        Q_forec2Shortcut_holder.addWidget(self.Qccolor2Shortcut_button)
        Q_forec2Shortcut_holder.addWidget(self.Q_forec2Shortcut_button)
        Q_forec3Shortcut_label = QLabel("צבע טקסט 3")
        Q_forec3Shortcut_label.setFixedWidth(125)
        self.Qccolor3Shortcut_button = QPushButton()
        self.Qccolor3Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor3", self.Qccolor3Shortcut_button, C_Qccolor3_shortcut))
        self.Qccolor3Shortcut_button.setFixedWidth(150)
        self.Q_forec3Shortcut_button = QPushButton(self)
        self.Q_forec3Shortcut_button.setFixedWidth(300)
        self.Q_forec3Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec3"))
        Q_forec3Shortcut_holder = QHBoxLayout()
        Q_forec3Shortcut_holder.addWidget(Q_forec3Shortcut_label)
        Q_forec3Shortcut_holder.addStretch()
        Q_forec3Shortcut_holder.addWidget(self.Qccolor3Shortcut_button)
        Q_forec3Shortcut_holder.addWidget(self.Q_forec3Shortcut_button)
        Q_forec4Shortcut_label = QLabel("צבע טקסט 4")
        Q_forec4Shortcut_label.setFixedWidth(125)
        self.Qccolor4Shortcut_button = QPushButton()
        self.Qccolor4Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor4", self.Qccolor4Shortcut_button, C_Qccolor4_shortcut))
        self.Qccolor4Shortcut_button.setFixedWidth(150)
        self.Q_forec4Shortcut_button = QPushButton(self)
        self.Q_forec4Shortcut_button.setFixedWidth(300)
        self.Q_forec4Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec4"))
        Q_forec4Shortcut_holder = QHBoxLayout()
        Q_forec4Shortcut_holder.addWidget(Q_forec4Shortcut_label)
        Q_forec4Shortcut_holder.addStretch()
        Q_forec4Shortcut_holder.addWidget(self.Qccolor4Shortcut_button)
        Q_forec4Shortcut_holder.addWidget(self.Q_forec4Shortcut_button)
        Q_forec5Shortcut_label = QLabel("צבע טקסט 5")
        Q_forec5Shortcut_label.setFixedWidth(125)
        self.Qccolor5Shortcut_button = QPushButton()
        self.Qccolor5Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor5", self.Qccolor5Shortcut_button, C_Qccolor5_shortcut))
        self.Qccolor5Shortcut_button.setFixedWidth(150)
        self.Q_forec5Shortcut_button = QPushButton(self)
        self.Q_forec5Shortcut_button.setFixedWidth(300)
        self.Q_forec5Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec5"))
        Q_forec5Shortcut_holder = QHBoxLayout()
        Q_forec5Shortcut_holder.addWidget(Q_forec5Shortcut_label)
        Q_forec5Shortcut_holder.addStretch()
        Q_forec5Shortcut_holder.addWidget(self.Qccolor5Shortcut_button)
        Q_forec5Shortcut_holder.addWidget(self.Q_forec5Shortcut_button)
        Q_forec6Shortcut_label = QLabel("צבע טקסט 6")
        Q_forec6Shortcut_label.setFixedWidth(125)
        self.Qccolor6Shortcut_button = QPushButton()
        self.Qccolor6Shortcut_button.clicked.connect(
            lambda: self.getNewColor("Qccolor6", self.Qccolor6Shortcut_button, C_Qccolor6_shortcut))
        self.Qccolor6Shortcut_button.setFixedWidth(150)
        self.Q_forec6Shortcut_button = QPushButton(self)
        self.Q_forec6Shortcut_button.setFixedWidth(300)
        self.Q_forec6Shortcut_button.clicked.connect(lambda: self.showGetShortcut("qforec6"))
        Q_forec6Shortcut_holder = QHBoxLayout()
        Q_forec6Shortcut_holder.addWidget(Q_forec6Shortcut_label)
        Q_forec6Shortcut_holder.addStretch()
        Q_forec6Shortcut_holder.addWidget(self.Qccolor6Shortcut_button)
        Q_forec6Shortcut_holder.addWidget(self.Q_forec6Shortcut_button)
        review_fontsizeShortcut_label = QLabel("גודל")
        review_fontsizeShortcut_label.setFixedWidth(125)
        self.review_fontsizeShortcut_button = QPushButton(self)
        self.review_fontsizeShortcut_button.setFixedWidth(300)
        self.review_fontsizeShortcut_button.clicked.connect(lambda: self.showGetShortcut("review_fontsize"))
        review_fontsizeShortcut_holder = QHBoxLayout()
        review_fontsizeShortcut_holder.addWidget(review_fontsizeShortcut_label)
        review_fontsizeShortcut_holder.addStretch()
        review_fontsizeShortcut_holder.addWidget(self.review_fontsizeShortcut_button)
        review_fontfamilyShortcut_label = QLabel("סוג גופן")
        review_fontfamilyShortcut_label.setFixedWidth(125)
        self.review_fontfamilyShortcut_button = QPushButton(self)
        self.review_fontfamilyShortcut_button.setFixedWidth(300)
        self.review_fontfamilyShortcut_button.clicked.connect(lambda: self.showGetShortcut("review_fontfamily"))
        review_fontfamilyShortcut_holder = QHBoxLayout()
        review_fontfamilyShortcut_holder.addWidget(review_fontfamilyShortcut_label)
        review_fontfamilyShortcut_holder.addStretch()
        review_fontfamilyShortcut_holder.addWidget(self.review_fontfamilyShortcut_button)
        QboldShortcut_label = QLabel("הדגשת טקסט")
        QboldShortcut_label.setFixedWidth(125)
        self.QboldShortcut_button = QPushButton(self)
        self.QboldShortcut_button.setFixedWidth(300)
        self.QboldShortcut_button.clicked.connect(lambda: self.showGetShortcut("Qbold"))
        QboldShortcut_holder = QHBoxLayout()
        QboldShortcut_holder.addWidget(QboldShortcut_label)
        QboldShortcut_holder.addStretch()
        QboldShortcut_holder.addWidget(self.QboldShortcut_button)
        QindentShortcut_label = QLabel("הגדל הזחה")
        QindentShortcut_label.setFixedWidth(125)
        self.QindentShortcut_button = QPushButton(self)
        self.QindentShortcut_button.setFixedWidth(300)
        self.QindentShortcut_button.clicked.connect(lambda: self.showGetShortcut("Qindent"))
        QindentShortcut_holder = QHBoxLayout()
        QindentShortcut_holder.addWidget(QindentShortcut_label)
        QindentShortcut_holder.addStretch()
        QindentShortcut_holder.addWidget(self.QindentShortcut_button)
        QjustifyCenterShortcut_label = QLabel("יישור למרכז")
        QjustifyCenterShortcut_label.setFixedWidth(125)
        self.QjustifyCenterShortcut_button = QPushButton(self)
        self.QjustifyCenterShortcut_button.setFixedWidth(300)
        self.QjustifyCenterShortcut_button.clicked.connect(lambda: self.showGetShortcut("QjustifyCenter"))
        QjustifyCenterShortcut_holder = QHBoxLayout()
        QjustifyCenterShortcut_holder.addWidget(QjustifyCenterShortcut_label)
        QjustifyCenterShortcut_holder.addStretch()
        QjustifyCenterShortcut_holder.addWidget(self.QjustifyCenterShortcut_button)
        QjustifyFullShortcut_label = QLabel("יישור לשני הצדדים")
        QjustifyFullShortcut_label.setFixedWidth(125)
        self.QjustifyFullShortcut_button = QPushButton(self)
        self.QjustifyFullShortcut_button.setFixedWidth(300)
        self.QjustifyFullShortcut_button.clicked.connect(lambda: self.showGetShortcut("QjustifyFull"))
        QjustifyFullShortcut_holder = QHBoxLayout()
        QjustifyFullShortcut_holder.addWidget(QjustifyFullShortcut_label)
        QjustifyFullShortcut_holder.addStretch()
        QjustifyFullShortcut_holder.addWidget(self.QjustifyFullShortcut_button)
        QjustifyLeftShortcut_label = QLabel("יישור לשמאל")
        QjustifyLeftShortcut_label.setFixedWidth(125)
        self.QjustifyLeftShortcut_button = QPushButton(self)
        self.QjustifyLeftShortcut_button.setFixedWidth(300)
        self.QjustifyLeftShortcut_button.clicked.connect(lambda: self.showGetShortcut("QjustifyLeft"))
        QjustifyLeftShortcut_holder = QHBoxLayout()
        QjustifyLeftShortcut_holder.addWidget(QjustifyLeftShortcut_label)
        QjustifyLeftShortcut_holder.addStretch()
        QjustifyLeftShortcut_holder.addWidget(self.QjustifyLeftShortcut_button)
        QjustifyRightShortcut_label = QLabel("יישור לימין")
        QjustifyRightShortcut_label.setFixedWidth(125)
        self.QjustifyRightShortcut_button = QPushButton(self)
        self.QjustifyRightShortcut_button.setFixedWidth(300)
        self.QjustifyRightShortcut_button.clicked.connect(lambda: self.showGetShortcut("QjustifyRight"))
        QjustifyRightShortcut_holder = QHBoxLayout()
        QjustifyRightShortcut_holder.addWidget(QjustifyRightShortcut_label)
        QjustifyRightShortcut_holder.addStretch()
        QjustifyRightShortcut_holder.addWidget(self.QjustifyRightShortcut_button)
        QinsertOrderedListShortcut_label = QLabel("הפוך לרשימה")
        QinsertOrderedListShortcut_label.setFixedWidth(125)
        self.QinsertOrderedListShortcut_button = QPushButton(self)
        self.QinsertOrderedListShortcut_button.setFixedWidth(300)
        self.QinsertOrderedListShortcut_button.clicked.connect(lambda: self.showGetShortcut("QinsertOrderedList"))
        QinsertOrderedListShortcut_holder = QHBoxLayout()
        QinsertOrderedListShortcut_holder.addWidget(QinsertOrderedListShortcut_label)
        QinsertOrderedListShortcut_holder.addStretch()
        QinsertOrderedListShortcut_holder.addWidget(self.QinsertOrderedListShortcut_button)
        QoutdentShortcut_label = QLabel("הקטן הזחה")
        QoutdentShortcut_label.setFixedWidth(125)
        self.QoutdentShortcut_button = QPushButton(self)
        self.QoutdentShortcut_button.setFixedWidth(300)
        self.QoutdentShortcut_button.clicked.connect(lambda: self.showGetShortcut("Qoutdent"))
        QoutdentShortcut_holder = QHBoxLayout()
        QoutdentShortcut_holder.addWidget(QoutdentShortcut_label)
        QoutdentShortcut_holder.addStretch()
        QoutdentShortcut_holder.addWidget(self.QoutdentShortcut_button)
        QremoveFormatShortcut_label = QLabel("נקה עיצוב")
        QremoveFormatShortcut_label.setFixedWidth(125)
        self.QremoveFormatShortcut_button = QPushButton(self)
        self.QremoveFormatShortcut_button.setFixedWidth(300)
        self.QremoveFormatShortcut_button.clicked.connect(lambda: self.showGetShortcut("QremoveFormat"))
        QremoveFormatShortcut_holder = QHBoxLayout()
        QremoveFormatShortcut_holder.addWidget(QremoveFormatShortcut_label)
        QremoveFormatShortcut_holder.addStretch()
        QremoveFormatShortcut_holder.addWidget(self.QremoveFormatShortcut_button)
        QstrikeThroughShortcut_label = QLabel("קו באמצע אותיות")
        QstrikeThroughShortcut_label.setFixedWidth(125)
        self.QstrikeThroughShortcut_button = QPushButton(self)
        self.QstrikeThroughShortcut_button.setFixedWidth(300)
        self.QstrikeThroughShortcut_button.clicked.connect(lambda: self.showGetShortcut("QstrikeThrough"))
        QstrikeThroughShortcut_holder = QHBoxLayout()
        QstrikeThroughShortcut_holder.addWidget(QstrikeThroughShortcut_label)
        QstrikeThroughShortcut_holder.addStretch()
        QstrikeThroughShortcut_holder.addWidget(self.QstrikeThroughShortcut_button)
        QsubscriptShortcut_label = QLabel("כתב תחתון")
        QsubscriptShortcut_label.setFixedWidth(125)
        self.QsubscriptShortcut_button = QPushButton(self)
        self.QsubscriptShortcut_button.setFixedWidth(300)
        self.QsubscriptShortcut_button.clicked.connect(lambda: self.showGetShortcut("Qsubscript"))
        QsubscriptShortcut_holder = QHBoxLayout()
        QsubscriptShortcut_holder.addWidget(QsubscriptShortcut_label)
        QsubscriptShortcut_holder.addStretch()
        QsubscriptShortcut_holder.addWidget(self.QsubscriptShortcut_button)
        QsuperscriptShortcut_label = QLabel("כתב עליון")
        QsuperscriptShortcut_label.setFixedWidth(125)
        self.QsuperscriptShortcut_button = QPushButton(self)
        self.QsuperscriptShortcut_button.setFixedWidth(300)
        self.QsuperscriptShortcut_button.clicked.connect(lambda: self.showGetShortcut("Qsuperscript"))
        QsuperscriptShortcut_holder = QHBoxLayout()
        QsuperscriptShortcut_holder.addWidget(QsuperscriptShortcut_label)
        QsuperscriptShortcut_holder.addStretch()
        QsuperscriptShortcut_holder.addWidget(self.QsuperscriptShortcut_button)
        QinsertUnorderedListShortcut_label = QLabel("ביטול רשימה")
        QinsertUnorderedListShortcut_label.setFixedWidth(125)
        self.QinsertUnorderedListShortcut_button = QPushButton(self)
        self.QinsertUnorderedListShortcut_button.setFixedWidth(300)
        self.QinsertUnorderedListShortcut_button.clicked.connect(lambda: self.showGetShortcut("QinsertUnorderedList"))
        QinsertUnorderedListShortcut_holder = QHBoxLayout()
        QinsertUnorderedListShortcut_holder.addWidget(QinsertUnorderedListShortcut_label)
        QinsertUnorderedListShortcut_holder.addStretch()
        QinsertUnorderedListShortcut_holder.addWidget(self.QinsertUnorderedListShortcut_button)

        #####
        buttonShortcutsPart = QVBoxLayout()
        #####
        buttonShortcutsPart.addLayout(review_fontfamilyShortcut_holder)
        buttonShortcutsPart.addLayout(review_fontsizeShortcut_holder)
        buttonShortcutsPart.addLayout(QboldShortcut_holder)
        buttonShortcutsPart.addLayout(QstrikeThroughShortcut_holder)
        buttonShortcutsPart.addLayout(QjustifyCenterShortcut_holder)
        buttonShortcutsPart.addLayout(QjustifyFullShortcut_holder)
        buttonShortcutsPart.addLayout(QjustifyLeftShortcut_holder)
        buttonShortcutsPart.addLayout(QjustifyRightShortcut_holder)
        buttonShortcutsPart.addLayout(QinsertOrderedListShortcut_holder)
        buttonShortcutsPart.addLayout(QinsertUnorderedListShortcut_holder)
        buttonShortcutsPart.addLayout(QindentShortcut_holder)
        buttonShortcutsPart.addLayout(QoutdentShortcut_holder)
        buttonShortcutsPart.addLayout(QremoveFormatShortcut_holder)
        buttonShortcutsPart.addLayout(QsubscriptShortcut_holder)
        buttonShortcutsPart.addLayout(QsuperscriptShortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec1Shortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec2Shortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec3Shortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec4Shortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec5Shortcut_holder)
        buttonShortcutsPart.addLayout(Q_forec6Shortcut_holder)
        ########
        buttonShortcutsBox = QGroupBox("קיצורי מקשים לעריכה במהלך מבחן")
        buttonShortcutsBox.setLayout(buttonShortcutsPart)

        ########
        layout = QVBoxLayout()
        layout.addWidget(buttonShortcutsBox)
        layout.addStretch()

        layout_holder = QWidget()
        layout_holder.setLayout(layout)
        self.tab5 = QScrollArea()
        self.tab5.setFixedWidth(640)
        self.tab5.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.tab5.setWidgetResizable(True)
        self.tab5.setWidget(layout_holder)

    # def createFifthTab(self):
    #
    #     begin = self.begin
    #     end = self.end
    #     images = self.images
    ###############################
    #
    # Ω_enable_conflict_warningShortcut_label = QLabel("אזהרה אם יש מקש נוסף באותו קיצור דרך")
    # Ω_enable_conflict_warningShortcut_label.setFixedWidth(230)
    # self.Ω_enable_conflict_warningShortcut_button = QPushButton(self)
    # self.Ω_enable_conflict_warningShortcut_button.setFixedWidth(300)
    # self.Ω_enable_conflict_warningShortcut_button.clicked.connect(
    #     lambda: self.showGetShortcut("Ω_enable_conflict_warning"))
    # Ω_enable_conflict_warningShortcut_holder = QHBoxLayout()
    # Ω_enable_conflict_warningShortcut_holder.addWidget(Ω_enable_conflict_warningShortcut_label)
    # Ω_enable_conflict_warningShortcut_holder.addStretch()
    # Ω_enable_conflict_warningShortcut_holder.addWidget(self.Ω_enable_conflict_warningShortcut_button)
    # Ω_enable_editorShortcut_label = QLabel("הפעל קיצורי דרך מותאמים בעורך")
    # Ω_enable_editorShortcut_label.setFixedWidth(230)
    # self.Ω_enable_editorShortcut_button = QPushButton(self)
    # self.Ω_enable_editorShortcut_button.setFixedWidth(300)
    # self.Ω_enable_editorShortcut_button.clicked.connect(lambda: self.showGetShortcut("Ω_enable_editor"))
    # Ω_enable_editorShortcut_holder = QHBoxLayout()
    # Ω_enable_editorShortcut_holder.addWidget(Ω_enable_editorShortcut_label)
    # Ω_enable_editorShortcut_holder.addStretch()
    # Ω_enable_editorShortcut_holder.addWidget(self.Ω_enable_editorShortcut_button)
    # Ω_enable_m_toolboxShortcut_label = QLabel("אפשר קיצורי דרך מותאמים בתפריט כלים")
    # Ω_enable_m_toolboxShortcut_label.setFixedWidth(230)
    # self.Ω_enable_m_toolboxShortcut_button = QPushButton(self)
    # self.Ω_enable_m_toolboxShortcut_button.setFixedWidth(300)
    # self.Ω_enable_m_toolboxShortcut_button.clicked.connect(lambda: self.showGetShortcut("Ω_enable_m_toolbox"))
    # Ω_enable_m_toolboxShortcut_holder = QHBoxLayout()
    # Ω_enable_m_toolboxShortcut_holder.addWidget(Ω_enable_m_toolboxShortcut_label)
    # Ω_enable_m_toolboxShortcut_holder.addStretch()
    # Ω_enable_m_toolboxShortcut_holder.addWidget(self.Ω_enable_m_toolboxShortcut_button)
    # Ω_enable_mainShortcut_label = QLabel("אפשר קיצורי דרך מותאמים במסך ראשי")
    # Ω_enable_mainShortcut_label.setFixedWidth(230)
    # self.Ω_enable_mainShortcut_button = QPushButton(self)
    # self.Ω_enable_mainShortcut_button.setFixedWidth(300)
    # self.Ω_enable_mainShortcut_button.clicked.connect(lambda: self.showGetShortcut("Ω_enable_main"))
    # Ω_enable_mainShortcut_holder = QHBoxLayout()
    # Ω_enable_mainShortcut_holder.addWidget(Ω_enable_mainShortcut_label)
    # Ω_enable_mainShortcut_holder.addStretch()
    # Ω_enable_mainShortcut_holder.addWidget(self.Ω_enable_mainShortcut_button)
    # Ω_enable_reviewerShortcut_label = QLabel("אפשר קיצורי דרך מותאמים במבחן")
    # Ω_enable_reviewerShortcut_label.setFixedWidth(230)
    # self.Ω_enable_reviewerShortcut_button = QPushButton(self)
    # self.Ω_enable_reviewerShortcut_button.setFixedWidth(300)
    # self.Ω_enable_reviewerShortcut_button.clicked.connect(lambda: self.showGetShortcut("Ω_enable_reviewer"))
    # Ω_enable_reviewerShortcut_holder = QHBoxLayout()
    # Ω_enable_reviewerShortcut_holder.addWidget(Ω_enable_reviewerShortcut_label)
    # Ω_enable_reviewerShortcut_holder.addStretch()
    # Ω_enable_reviewerShortcut_holder.addWidget(self.Ω_enable_reviewerShortcut_button)
    # Ω_enable_window_browserShortcut_label = QLabel("אפשר יצורי דרך מותאמים בדפדוף")
    # Ω_enable_window_browserShortcut_label.setFixedWidth(230)
    # self.Ω_enable_window_browserShortcut_button = QPushButton(self)
    # self.Ω_enable_window_browserShortcut_button.setFixedWidth(300)
    # self.Ω_enable_window_browserShortcut_button.clicked.connect(
    #     lambda: self.showGetShortcut("Ω_enable_window_browser"))
    # Ω_enable_window_browserShortcut_holder = QHBoxLayout()
    # Ω_enable_window_browserShortcut_holder.addWidget(Ω_enable_window_browserShortcut_label)
    # Ω_enable_window_browserShortcut_holder.addStretch()
    # Ω_enable_window_browserShortcut_holder.addWidget(self.Ω_enable_window_browserShortcut_button)
    #
    ####
    # buttonShortcutsPart = QVBoxLayout()
    ####
    # buttonShortcutsPart.addLayout(Ω_enable_conflict_warningShortcut_holder)
    # buttonShortcutsPart.addLayout(Ω_enable_editorShortcut_holder)
    # buttonShortcutsPart.addLayout(Ω_enable_m_toolboxShortcut_holder)
    # buttonShortcutsPart.addLayout(Ω_enable_mainShortcut_holder)
    # buttonShortcutsPart.addLayout(Ω_enable_reviewerShortcut_holder)
    # buttonShortcutsPart.addLayout(Ω_enable_window_browserShortcut_holder)
    #
    #######
    # buttonShortcutsBox = QGroupBox("הגדרות קיצורי דרך")
    # buttonShortcutsBox.setLayout(buttonShortcutsPart)
    #
    #######
    # layout = QVBoxLayout()
    # layout.addWidget(buttonShortcutsBox)
    # layout.addStretch()
    #
    # layout_holder = QWidget()
    # layout_holder.setLayout(layout)
    # self.tab5 = QScrollArea()
    # self.tab5.setFixedWidth(640)
    # self.tab5.setAlignment(Qt.AlignHCenter)
    # self.tab5.setWidgetResizable(True)
    # self.tab5.setWidget(layout_holder)

    def loadCurrent(self):
        self.create_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_create_deck_shortcut))
        self.add_card_close_windowShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_add_card_close_window_shortcut))
        self.add_mediaShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_add_media_shortcut))
        self.boldShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_bold_shortcut))
        self.card_layoutShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_card_layout_shortcut))
        self.change_colShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_change_col_shortcut))
        self.change_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_change_deck_shortcut))
        self.change_note_typeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_change_note_type_shortcut))
        self.clozeShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_cloze_shortcut))
        # self.cloze_altShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_clozer_shortcut))
        # self.cloze_forced_incrementShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_clozus_shortcut))
        # self.cloze_no_incrementShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_clozenoincrement_shortcut))
        self.confirm_add_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_confirm_add_card_shortcut))
        self.focus_tagsShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_focus_tags_shortcut))
        self.foregroundShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_foreground_shortcut))
        self.italicShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_italic_shortcut))
        self.record_soundShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_record_sound_shortcut))
        self.remove_formatShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_remove_format_shortcut))
        self.subscriptShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_subscript_shortcut))
        self.superscriptShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_superscript_shortcut))
        self.toggle_sticky_allShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_toggle_sticky_all_shortcut))
        self.toggle_sticky_currentShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_toggle_sticky_current_shortcut))
        self.underlineShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_underline_shortcut))
        self.main_addShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__add_shortcut))
        self.main_browseShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__browse_shortcut))
        # self.main_debugShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__debug_shortcut))
        self.main_deckbrowserShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__deckbrowser_shortcut))
        self.main_statsShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__stats_shortcut))
        self.main_studyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__study_shortcut))
        self.main_syncShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C__sync_shortcut))
        self.m_toolbox__duplicatesShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox__duplicates_shortcut))
        self.m_toolbox_addonsShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_addons_shortcut))
        self.m_toolbox_create_filtered_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_create_filtered_deck_shortcut))
        self.m_toolbox_exportShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_export_shortcut))
        self.m_toolbox_importShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_import_shortcut))
        self.m_toolbox_preferencesShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_preferences_shortcut))
        self.m_toolbox_quitShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_quit_shortcut))
        #    self.m_toolbox_see_documentationShortcut_button.setText(
        #        "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_see_documentation_shortcut))
        self.m_toolbox_studyShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_study_shortcut))
        self.m_toolbox_switch_profileShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_switch_profile_shortcut))
        self.m_toolbox_undoShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_toolbox_undo_shortcut))
        self.reviewer_bury_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_bury_card_shortcut))
        self.reviewer_bury_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_bury_note_shortcut))
        self.reviewer_card_infoShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_card_info_shortcut))
        self.reviewer_choice_1Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_choice_1_shortcut))
        self.reviewer_choice_2Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_choice_2_shortcut))
        self.reviewer_choice_3Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_choice_3_shortcut))
        self.reviewer_choice_4Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_choice_4_shortcut))
        self.reviewer_delete_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_delete_note_shortcut))
        self.reviewer_edit_currentShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_edit_current_shortcut))
        self.reviewer_flip_card_1Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_flip_card_1_shortcut))
        self.reviewer_flip_card_2Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_flip_card_2_shortcut))
        self.reviewer_flip_card_3Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_flip_card_3_shortcut))
        self.reviewer_mark_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_mark_card_shortcut))
        self.reviewer_more_optionsShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_more_options_shortcut))
        self.reviewer_options_menuShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_options_menu_shortcut))
        self.reviewer_pause_audioShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_pause_audio_shortcut))
        self.reviewer_play_recorded_voiceShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_play_recorded_voice_shortcut))
        self.reviewer_previous_card_infoShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_previous_card_info_shortcut))
        self.reviewer_record_voiceShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_record_voice_shortcut))
        self.reviewer_replay_audio_1Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_replay_audio_1_shortcut))
        self.reviewer_replay_audio_2Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_replay_audio_2_shortcut))
        self.reviewer_seek_backwardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_seek_backward_shortcut))
        self.reviewer_seek_forwardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_seek_forward_shortcut))
        self.reviewer_set_due_dateShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_due_date_shortcut))
        self.reviewer_set_flag_0Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_flag_0_shortcut))
        self.reviewer_set_flag_2Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_flag_2_shortcut))
        self.reviewer_set_flag_1Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_flag_1_shortcut))
        self.reviewer_set_flag_4Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_flag_4_shortcut))
        self.reviewer_set_flag_3Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_set_flag_3_shortcut))
        self.reviewer_suspend_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_suspend_card_shortcut))
        self.reviewer_suspend_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_reviewer_suspend_note_shortcut))
        self.window_browser_add_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_add_note_shortcut))
        self.window_browser_add_tagShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_add_tag_shortcut))
        self.window_browser_change_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_change_deck_shortcut))
        self.window_browser_change_note_typeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_change_note_type_shortcut))
        self.window_browser_clear_unused_tagsShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_clear_unused_tags_shortcut))
        self.window_browser_closeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_close_shortcut))
        self.window_browser_deleteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_delete_shortcut))
        self.window_browser_filterShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_filter_shortcut))
        self.window_browser_findShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_find_shortcut))
        self.window_browser_find_and_replaceShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_find_and_replace_shortcut))
        self.window_browser_find_duplicatesShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_find_duplicates_shortcut))
        self.window_browser_first_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_first_card_shortcut))
        self.window_browser_flag_blueShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_flag_blue_shortcut))
        self.window_browser_flag_greenShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_flag_green_shortcut))
        self.window_browser_flag_orangeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_flag_orange_shortcut))
        self.window_browser_flag_redShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_flag_red_shortcut))
        self.window_browser_goto_card_listShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_goto_card_list_shortcut))
        self.window_browser_goto_next_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_goto_next_note_shortcut))
        self.window_browser_goto_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_goto_note_shortcut))
        self.window_browser_goto_previous_noteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_goto_previous_note_shortcut))
        self.window_browser_goto_sidebarShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_goto_sidebar_shortcut))
        #    self.window_browser_guideShortcut_button.setText(
        #        "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_guide_shortcut))
        self.window_browser_infoShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_info_shortcut))
        self.window_browser_invert_selectionShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_invert_selection_shortcut))
        self.window_browser_last_cardShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_last_card_shortcut))
        self.window_browser_manage_note_typesShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_manage_note_types_shortcut))
        self.window_browser_previewShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_preview_shortcut))
        self.window_browser_remove_current_filterShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_remove_current_filter_shortcut))
        self.window_browser_remove_tagShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_remove_tag_shortcut))
        self.window_browser_repositionShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_reposition_shortcut))
        self.window_browser_rescheduleShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_reschedule_shortcut))
        self.window_browser_save_current_filterShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_save_current_filter_shortcut))
        self.window_browser_select_allShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_select_all_shortcut))
        self.window_browser_select_notesShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_select_notes_shortcut))
        self.window_browser_sidebar_searchShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_sidebar_search_shortcut))
        self.window_browser_sidebar_selectShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_sidebar_select_shortcut))
        self.window_browser_suspendShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_suspend_shortcut))
        self.window_browser_toggle_markShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_toggle_mark_shortcut))
        self.window_browser_undoShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_window_browser_undo_shortcut))
        # self.Ω_enable_conflict_warningShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_conflict_warning_shortcut))
        # self.Ω_enable_editorShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_editor_shortcut))
        # self.Ω_enable_m_toolboxShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_m_toolbox_shortcut))
        # self.Ω_enable_mainShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_main_shortcut))
        # self.Ω_enable_reviewerShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_reviewer_shortcut))
        # self.Ω_enable_window_browserShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Ω_enable_window_browser_shortcut))
        self.color1Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(0, 1)))
        self.color2Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(1, 1)))
        self.color3Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(2, 1)))
        self.color4Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(3, 1)))
        self.color5Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(4, 1)))
        self.color6Shortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(self.getcolorconfig(5, 1)))
        self.hide_ansShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_hide_ans_shortcut))
        self.resched_addonShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_resched_addon_shortcut))
        self.show_skippedShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_show_skipped_shortcut))
        self.changeButtonColor(self.fore_color1_button, self.getcolorconfig(0, 0))
        self.changeButtonColor(self.fore_color2_button, self.getcolorconfig(1, 0))
        self.changeButtonColor(self.fore_color3_button, self.getcolorconfig(2, 0))
        self.changeButtonColor(self.fore_color4_button, self.getcolorconfig(3, 0))
        self.changeButtonColor(self.fore_color5_button, self.getcolorconfig(4, 0))
        self.changeButtonColor(self.fore_color6_button, self.getcolorconfig(5, 0))
        self.deck_renameShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_rename_shortcut))
        self.deck_optionsShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_options_shortcut))
        self.deck_exportShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_export_shortcut))
        self.deck_deleteShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_delete_shortcut))
        self.deck_create_sub_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_create_sub_deck_shortcut))
        self.deck_moveShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_move_shortcut))
        self.deck_overviewShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_overview_shortcut))
        self.deck_unburyShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_unbury_shortcut))
        self.deck_filterShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_filter_shortcut))
        self.deck_customShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_custom_shortcut))
        self.deck_rebuild_f_deckShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_rebuild_f_deck_shortcut))
        self.deck_emptyShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_deck_empty_shortcut))

        #####################################################################################################
        # שינוי הגדרות בתוסף הגדרות מתקדמות לשורת כפתורים במצב חזרה
        self.Skip_ButtonShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Button_Skip_Button_shortcut))
        self.Info_ButtonShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Button_Info_Button_shortcut))
        self.Undo_ButtonShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Button_Undo_Button_shortcut))
        #################
        self.Defer_ButtonShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Button_Defer_Button_shortcut))
        ##########
        self.Q_forec1Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec1_shortcut))
        self.Q_forec2Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec2_shortcut))
        self.Q_forec3Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec3_shortcut))
        self.Q_forec4Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec4_shortcut))
        self.Q_forec5Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec5_shortcut))
        self.Q_forec6Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_qforec6_shortcut))
        self.changeButtonColor(self.Qccolor1Shortcut_button, C_Qccolor1_shortcut)
        self.changeButtonColor(self.Qccolor2Shortcut_button, C_Qccolor2_shortcut)
        self.changeButtonColor(self.Qccolor3Shortcut_button, C_Qccolor3_shortcut)
        self.changeButtonColor(self.Qccolor4Shortcut_button, C_Qccolor4_shortcut)
        self.changeButtonColor(self.Qccolor5Shortcut_button, C_Qccolor5_shortcut)
        self.changeButtonColor(self.Qccolor6Shortcut_button, C_Qccolor6_shortcut)
        self.QboldShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Qbold_shortcut))
        self.QindentShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Qindent_shortcut))
        self.QjustifyCenterShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QjustifyCenter_shortcut))
        self.QjustifyFullShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QjustifyFull_shortcut))
        self.QjustifyLeftShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QjustifyLeft_shortcut))
        self.QjustifyRightShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QjustifyRight_shortcut))
        self.QinsertOrderedListShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QinsertOrderedList_shortcut))
        self.QoutdentShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Qoutdent_shortcut))
        self.QremoveFormatShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QremoveFormat_shortcut))
        self.QstrikeThroughShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QstrikeThrough_shortcut))
        self.QsubscriptShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Qsubscript_shortcut))
        self.QsuperscriptShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_Qsuperscript_shortcut))
        self.QinsertUnorderedListShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QinsertUnorderedList_shortcut))
        #self.remove_cloze_button.setText(
        #    "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_remove_cloze))
        # self.remove_cloze_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QinsertUnorderedList_shortcut))
        # self.QinsertUnorderedListShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QinsertUnorderedList_shortcut))
        # self.QinsertUnorderedListShortcut_button.setText(
        #     "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_QinsertUnorderedList_shortcut))
        self.browser_refreshShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_browser_refresh_shortcut))
        self.review_fontsizeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_review_fontsize_shortcut))
        self.review_fontfamilyShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_review_fontfamily_shortcut))
        self.editor_fontsizeShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_fontsize_shortcut))
        self.editor_fontfamilyShortcut_button.setText(
            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(C_editor_fontfamily_shortcut))

    def onLoadSettings(self):
        addon_path = dirname(__file__)
        # // Open a file browser to choose the settings file (returns a tuple) the first item in the tuple is the settings file location
        fileName_tuple = QFileDialog.getOpenFileName(self, 'Open file', r'{}\user_files'.format(addon_path), "*.json")
        # // If user cancels the operation and no file is chosen, then return without doing anything
        if not fileName_tuple[0]:
            return
        # // Select the settings file from the tuple
        settingsFile = fileName_tuple[0]
        # // Open and read the JSON File
        settings = open("{}".format(settingsFile), "r")
        conf = json.load(settings)
        settingsFile_name = os.path.basename(settingsFile)
        load = askUser("להחליף הגדרות נוכחיות עם ההגדרות שבקובץ <{}>?".format(settingsFile_name[:-5]), self, None,
                       defaultno=True, title="מנהל קיצורי מקשים")
        global tempsettings, tempconf1, tempconf2, tempconf3, tempconf4, tempconf5, tempconf6, tempconf7, tempconf8, tempconf9, tempconf10

        if load:
            try:
                for i in conf["tempconf1"].keys():
                    tempconf1[i] = conf["tempconf1"][i]
            except:...
            try:
                for i in conf["tempconf2"].keys():
                    tempconf2[i] = conf["tempconf2"][i]
            except:...
            try:
                for i in conf["tempconf3"].keys():
                    tempconf3[i] = conf["tempconf3"][i]
            except:...
            try:
                for i in conf["tempconf4"].keys():
                    tempconf4[i] = conf["tempconf4"][i]
            except:
                ...
            try:
                for i in conf["tempconf5"].keys():
                    tempconf5[i] = conf["tempconf5"][i]
            except:
                ...
            try:
                for i in conf["tempconf6"].keys():
                    tempconf6[i] = conf["tempconf6"][i]
            except:
                ...
            try:
                for i in conf["tempconf7"].keys():
                    tempconf7[i] = conf["tempconf7"][i]
            except:
                ...
            try:
                for i in conf["tempconf8"].keys():
                    tempconf8[i] = conf["tempconf8"][i]
            except:
                ...
            try:
                for i in conf["tempconf9"].keys():
                    tempconf9[i] = conf["tempconf9"][i]
            except:
                ...
            try:
                for i in conf["tempconf10"].keys():
                    tempconf10[i] = conf["tempconf10"][i]
            except:
                ...

            # conf1 = conf["tempconf1"]
            # conf2 = conf["tempconf2"]
            # conf3 = conf["tempconf3"]
            # conf4 = conf["tempconf4"]
            # conf5 = conf["tempconf5"]
            # conf6 = conf["tempconf6"]
            # conf7 = conf["tempconf7"]
            # conf8 = conf["tempconf8"]
            # conf9 = conf["tempconf9"]
            # conf10 = conf["tempconf10"]
            # showInfo(str(tempconf1))

            mw.addonManager.writeConfig(__name__, tempconf1)
            # tempconf1 = conf1
            try:
                mw.addonManager.writeConfig("444444441136455830", tempconf2)
                # mw.addonManager.writeConfig("1136455830", conf2)
                # tempconf2 = conf2
            except:
                pass
            try:
                mw.addonManager.writeConfig(DEFER_ADDON_FOLDER, tempconf3)
                # tempconf3 = conf3
            except:
                pass
            try:
                mw.addonManager.writeConfig("88ערוך שדה במהלך סקירה", tempconf4)
                # tempconf4 = conf4
            except:
                pass
            try:
                mw.addonManager.writeConfig("99תזמון_מחדש", tempconf5)
                # tempconf5 = conf5
            except:
                pass
            try:
                mw.addonManager.writeConfig("1566569834", tempconf6)
                # tempconf6 = conf6
            except:
                pass
            try:
                mw.addonManager.writeConfig("1966460736", tempconf7)
                # tempconf7 = conf7
            except:
                pass
            try:
                mw.addonManager.writeConfig("19664607361", tempconf8)
                # tempconf8 = conf8
            except:
                pass
            try:
                mw.addonManager.writeConfig("19664607361", tempconf9)
                # tempconf9 = conf9
            except:
                pass
            try:
                mw.addonManager.writeConfig("19664607361", tempconf10)
                # tempconf10 = conf10
            except:
                pass
            # mw.addonManager.writeConfig(__name__, conf)
            showInfo("<div style='font-size: 15px;'>הגיבוי נטען בהצלחה.\
            </div><div style='color: red; font-size: 15px;'> הפעל מחדש את התוכנה להחלת השינויים.</div>",
                     title="מנהל קיצורי מקשים")
            self.close()
            refreshConfig()
        else:
            return
        settings.close()

    def onSaveSettings(self):
        addon_path = dirname(__file__)
        # // Choose a name for the backup file
        today_heb = GregorianDate.today().to_heb().hebrew_date_string().replace('"', '')
        now = datetime.now().strftime('%H-%M-%S')
        file_name = f"גיבוי קיצורי מקשים {today_heb} בשעה {now}"
        # path_to_file = "{}\\user_files\\{}.json".format(addon_path, file_name)
        path_to_file = getSaveFile(
            self,
            "בחר מיקום",
            "export",
            "json",
            ".json",
            fname=file_name,
        )
        if path_to_file == "":
            return
        f = open(path_to_file, "w")
        alltempsettings = self.onApply(True)

        conf = {"tempconf1": alltempsettings[0],
                "tempconf2": alltempsettings[1],
                "tempconf3": alltempsettings[2],
                "tempconf4": alltempsettings[3],
                "tempconf5": alltempsettings[4],
                "tempconf6": alltempsettings[5],
                "tempconf7": alltempsettings[6],
                "tempconf8": alltempsettings[7],
                "tempconf9": alltempsettings[8],
                "tempconf10": alltempsettings[9],
                }
        # // Save settings in a JSON file
        json.dump(conf, f, indent=4)
        # // Open file explorer after saving so users know where the backup file is (and maybe save it somewhere else)
        # subprocess.Popen(f'explorer /select, "{path_to_file}"')
        f.close()

    def onApplynotsave(self):
        self.onApply(False)

    def onApply(self, tosave):
        global tempsettings, tempconf1, tempconf2, tempconf3, tempconf4, tempconf5, tempconf6, tempconf7, tempconf8, tempconf9, tempconf10
        tempsettings = 1
        conf = {
            # "Button_ Shortcut_ Skip Button": self.skip_shortcut,
            # "Button_ Shortcut_ Info Button": self.info_shortcut,
            # "Button_ Shortcut_ Undo Button": self.undo_shortcut,
            "editor add card close window": self.editor_add_card_close_window,
            "editor add media": self.editor_add_media,
            "editor bold": self.editor_bold,
            "editor card layout": self.editor_card_layout,
            "editor change col": self.editor_change_col,
            "editor change deck": self.editor_change_deck,
            "editor change note type": self.editor_change_note_type,
            "editor cloze": self.editor_cloze,
            "editor cloze alt": self.clozer,
            "editor cloze forced increment": self.clozus,
            "editor cloze no increment": self.clozenoincrement,
            "editor confirm add card": self.editor_confirm_add_card,
            "editor focus tags": self.editor_focus_tags,
            "editor foreground": self.editor_foreground,
            "editor italic": self.editor_italic,
            "editor record sound": self.editor_record_sound,
            "editor remove format": self.editor_remove_format,
            "editor subscript": self.editor_subscript,
            "editor superscript": self.editor_superscript,
            "editor toggle sticky all": self.editor_toggle_sticky_all,
            "editor toggle sticky current": self.editor_toggle_sticky_current,
            "editor underline": self.editor_underline,
            "create_deck": self.create_deck,
            "main add": self._add,
            "main browse": self._browse,
            "main deckbrowser": self._deckbrowser,
            "main stats": self._stats,
            "main study": self._study,
            "main sync": self._sync,
            "m_toolbox _duplicates": self.toolbox__duplicates,
            "m_toolbox addons": self.toolbox_addons,
            "m_toolbox create filtered deck": self.toolbox_create_filtered_deck,
            "m_toolbox export": self.toolbox_export,
            "m_toolbox import": self.toolbox_import,
            "m_toolbox preferences": self.toolbox_preferences,
            "m_toolbox quit": self.toolbox_quit,
            #   "m_toolbox see documentation": self.toolbox_see_documentation,
            "m_toolbox study": self.toolbox_study,
            "m_toolbox switch profile": self.toolbox_switch_profile,
            "m_toolbox undo": self.toolbox_undo,
            "reviewer bury card": self.reviewer_bury_card,
            "reviewer bury note": self.reviewer_bury_note,
            "reviewer card info": self.reviewer_card_info,
            "reviewer choice 1": self.reviewer_choice_1,
            "reviewer choice 2": self.reviewer_choice_2,
            "reviewer choice 3": self.reviewer_choice_3,
            "reviewer choice 4": self.reviewer_choice_4,
            "reviewer delete note": self.reviewer_delete_note,
            "reviewer edit current": self.reviewer_edit_current,
            "reviewer flip card 1": self.reviewer_flip_card_1,
            "reviewer flip card 2": self.reviewer_flip_card_2,
            "reviewer flip card 3": self.reviewer_flip_card_3,
            "reviewer mark card": self.reviewer_mark_card,
            "reviewer more options": self.reviewer_more_options,
            "reviewer options menu": self.reviewer_options_menu,
            "reviewer pause audio": self.reviewer_pause_audio,
            "reviewer play recorded voice": self.reviewer_play_recorded_voice,
            "reviewer previous card info": self.reviewer_previous_card_info,
            "reviewer record voice": self.reviewer_record_voice,
            "reviewer replay audio 1": self.reviewer_replay_audio_1,
            "reviewer replay audio 2": self.reviewer_replay_audio_2,
            "reviewer seek backward": self.reviewer_seek_backward,
            "reviewer seek forward": self.reviewer_seek_forward,
            "reviewer set due date": self.reviewer_set_due_date,
            "reviewer set flag 0": self.reviewer_set_flag_0,
            "reviewer set flag 2": self.reviewer_set_flag_2,
            "reviewer set flag 1": self.reviewer_set_flag_1,
            "reviewer set flag 4": self.reviewer_set_flag_4,
            "reviewer set flag 3": self.reviewer_set_flag_3,
            "reviewer suspend card": self.reviewer_suspend_card,
            "reviewer suspend note": self.reviewer_suspend_note,
            "window_browser add note": self.window_browser_add_note,
            "window_browser add tag": self.window_browser_add_tag,
            "window_browser change deck": self.window_browser_change_deck,
            "window_browser change note type": self.window_browser_change_note_type,
            "window_browser clear unused tags": self.window_browser_clear_unused_tags,
            "window_browser close": self.window_browser_close,
            "window_browser delete": self.window_browser_delete,
            "window_browser filter": self.window_browser_filter,
            "window_browser find": self.window_browser_find,
            "window_browser find and replace": self.window_browser_find_and_replace,
            "window_browser find duplicates": self.window_browser_find_duplicates,
            "window_browser first card": self.window_browser_first_card,
            "window_browser flag_blue": self.window_browser_flag_blue,
            "window_browser flag_green": self.window_browser_flag_green,
            "window_browser flag_orange": self.window_browser_flag_orange,
            "window_browser flag_red": self.window_browser_flag_red,
            "window_browser goto card list": self.window_browser_goto_card_list,
            "window_browser goto next note": self.window_browser_goto_next_note,
            "window_browser goto note": self.window_browser_goto_note,
            "window_browser goto previous note": self.window_browser_goto_previous_note,
            "window_browser goto sidebar": self.window_browser_goto_sidebar,
            #  "window_browser guide": self.window_browser_guide,
            "window_browser info": self.window_browser_info,
            "window_browser invert selection": self.window_browser_invert_selection,
            "window_browser last card": self.window_browser_last_card,
            "window_browser manage note types": self.window_browser_manage_note_types,
            "window_browser preview": self.window_browser_preview,
            "window_browser _remove current filter": self.window_browser_remove_current_filter,
            "window_browser remove tag": self.window_browser_remove_tag,
            "window_browser reposition": self.window_browser_reposition,
            "window_browser reschedule": self.window_browser_reschedule,
            "window_browser save current filter": self.window_browser_save_current_filter,
            "window_browser select all": self.window_browser_select_all,
            "window_browser select notes": self.window_browser_select_notes,
            "window_browser sidebar search": self.window_browser_sidebar_search,
            "window_browser sidebar select": self.window_browser_sidebar_select,
            "window_browser suspend": self.window_browser_suspend,
            "window_browser toggle mark": self.window_browser_toggle_mark,
            "window_browser undo": self.window_browser_undo,
            "keys": [[self.fore_color1, self.color1_shortcut], [self.fore_color2, self.color2_shortcut],
                     [self.fore_color3, self.color3_shortcut], [self.fore_color4, self.color4_shortcut],
                     [self.fore_color5, self.color5_shortcut], [self.fore_color6, self.color6_shortcut]],
            "^  Style Main Screen Buttons": 123,
            " ^Button Colors": 123,
            'Ω enable conflict warning': "Y",
            'Ω enable editor': "Y",
            'Ω enable m_toolbox': "Y",
            'Ω enable reviewer': "Y",
            'Ω enable window_browser': "Y",
            "Ω enable main": "Y",
            "deck_rename": self.deck_rename,
            "deck_options": self.deck_options,
            "deck_export": self.deck_export,
            "deck_delete": self.deck_delete,
            "deck_create_sub_deck": self.deck_create_sub_deck,
            "deck_move": self.deck_move,
            "deck_overview": self.deck_overview,
            "deck_unbury": self.deck_unbury,
            "deck_filter": self.deck_filter,
            "deck_custom": self.deck_custom,
            "deck_rebuild_f_deck": self.deck_rebuild_f_deck,
            "deck_empty": self.deck_empty,

            # "^Tooltip Text Color": self.reviewTooltipText_color,

        }
        if not tosave:
            mw.pm.set_answer_key(1, self.reviewer_choice_1)
            mw.pm.set_answer_key(2, self.reviewer_choice_2)
            mw.pm.set_answer_key(3, self.reviewer_choice_3)
            mw.pm.set_answer_key(4, self.reviewer_choice_4)
        if not tosave:
            mw.addonManager.writeConfig(__name__, conf)
        tempconf1 = conf

        # כתיבה להגדרות כפתורים במצב חזרה
        try:
            # config = mw.addonManager.getConfig("1136455830")
            config = mw.addonManager.getConfig("444444441136455830")
            config["Button_ Shortcut_ Skip Button"] = self.Button_Skip_Button
            config["Button_ Shortcut_ Info Button"] = self.Button_Info_Button
            config["Button_ Shortcut_ Undo Button"] = self.Button_Undo_Button
            config["Button_ Shortcut_ Show Skipped Button"] = self.show_skipped
            # config['Button_  Custom Button Sizes'] = False

            conf2 = config
            if not tosave:
                # mw.addonManager.writeConfig("1136455830", conf2)
                mw.addonManager.writeConfig("444444441136455830", conf2)
            tempconf2 = conf2
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לשורת כפתורים במצב חזרה: " + str(e))

        try:
            config = mw.addonManager.getConfig(DEFER_ADDON_FOLDER)
            config["hotkey"] = self.Button_Defer_Button
            conf3 = config
            if not tosave:
                mw.addonManager.writeConfig(DEFER_ADDON_FOLDER, conf3)
            tempconf3 = conf3
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לכפתור העברה לטיפול בהמשך:" + str(e))
        try:
            config = mw.addonManager.getConfig("88ערוך שדה במהלך סקירה")
            q_ctrl_click = config["ctrl_click"]
            q_outline = config["outline"]
            q_process_paste = config["process_paste"]
            q_remove_span = config["remove_span"]
            q_tag = config["tag"]
            q_resize_image_default_state = config["resize_image_default_state"]
            q_resize_image_preserve_ratio = config["resize_image_preserve_ratio"]
            q_shortcuts = config["shortcuts"]
            q_version = config["version"]

            config["reviewer_size_shortcut"] = self.review_fontsize
            config["reviewer_font_shortcut"] = self.review_fontfamily
            config["ctrl_click"]= q_ctrl_click
            config["outline"]= q_outline
            config["process_paste"]= q_process_paste
            config["remove_span"]= q_remove_span
            config["tag"]= q_tag
            config["resize_image_default_state"]= q_resize_image_default_state
            config["resize_image_preserve_ratio"]= q_resize_image_preserve_ratio
            config["shortcuts"]= q_shortcuts
            config["special_formatting"]["צבע טקסט 1"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 1"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 1"]["shortcut"] = self.qforec1
            config["special_formatting"]["צבע טקסט 1"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 1"]["arg"]["value"] = self.Qccolor1
            config["special_formatting"]["צבע טקסט 2"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 2"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 2"]["shortcut"] = self.qforec2
            config["special_formatting"]["צבע טקסט 2"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 2"]["arg"]["value"] = self.Qccolor2
            config["special_formatting"]["צבע טקסט 3"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 3"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 3"]["shortcut"] = self.qforec3
            config["special_formatting"]["צבע טקסט 3"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 3"]["arg"]["value"] = self.Qccolor3
            config["special_formatting"]["צבע טקסט 4"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 4"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 4"]["shortcut"] = self.qforec4
            config["special_formatting"]["צבע טקסט 4"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 4"]["arg"]["value"] = self.Qccolor4
            config["special_formatting"]["צבע טקסט 5"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 5"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 5"]["shortcut"] = self.qforec5
            config["special_formatting"]["צבע טקסט 5"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 5"]["arg"]["value"] = self.Qccolor5
            config["special_formatting"]["צבע טקסט 6"]["enabled"] = True
            config["special_formatting"]["צבע טקסט 6"]["command"] = "foreColor"
            config["special_formatting"]["צבע טקסט 6"]["shortcut"] = self.qforec6
            config["special_formatting"]["צבע טקסט 6"]["arg"]["type"] = "color"
            config["special_formatting"]["צבע טקסט 6"]["arg"]["value"] = self.Qccolor6
            config["special_formatting"]["טקסט עליון"]["enabled"] = True
            config["special_formatting"]["טקסט עליון"]["command"] = "superscript"
            config["special_formatting"]["טקסט עליון"]["shortcut"] = self.Qsuperscript
            config["special_formatting"]["טקסט עליון"]["arg"] = None
            config["special_formatting"]["הדגש טקסט"]["enabled"] = True
            config["special_formatting"]["הדגש טקסט"]["command"] = "hiliteColor"
            config["special_formatting"]["הדגש טקסט"]["shortcut"] = self.Qbold
            config["special_formatting"]["הדגש טקסט"]["arg"]["type"] = "color"
            config["special_formatting"]["הדגש טקסט"]["arg"]["value"] = "#00f"
            config["special_formatting"]["הוסף קישור"]["enabled"] = True
            config["special_formatting"]["הוסף קישור"]["command"] = "createLink"
            config["special_formatting"]["הוסף קישור"]["shortcut"] = "Ctrl+Shift+H"
            config["special_formatting"]["הוסף קישור"]["arg"] = None
            config["special_formatting"]["הגדל הזחה"]["enabled"] = True
            config["special_formatting"]["הגדל הזחה"]["command"] = "indent"
            config["special_formatting"]["הגדל הזחה"]["shortcut"] = self.Qindent
            config["special_formatting"]["הגדל הזחה"]["arg"] = None
            config["special_formatting"]["יישור למרכז"]["enabled"] = True
            config["special_formatting"]["יישור למרכז"]["command"] = "justifyCenter"
            config["special_formatting"]["יישור למרכז"]["shortcut"] = self.QjustifyCenter
            config["special_formatting"]["יישור למרכז"]["arg"] = None
            config["special_formatting"]["יישור לשני הצדדים"]["enabled"] = True
            config["special_formatting"]["יישור לשני הצדדים"]["command"] = "justifyFull"
            config["special_formatting"]["יישור לשני הצדדים"]["shortcut"] = self.QjustifyFull
            config["special_formatting"]["יישור לשני הצדדים"]["arg"] = None
            config["special_formatting"]["יישור לשמאל"]["enabled"] = True
            config["special_formatting"]["יישור לשמאל"]["command"] = "justifyLeft"
            config["special_formatting"]["יישור לשמאל"]["shortcut"] = self.QjustifyLeft
            config["special_formatting"]["יישור לשמאל"]["arg"] = None
            config["special_formatting"]["יישור לימין"]["enabled"] = True
            config["special_formatting"]["יישור לימין"]["command"] = "justifyRight"
            config["special_formatting"]["יישור לימין"]["shortcut"] = self.QjustifyRight
            config["special_formatting"]["יישור לימין"]["arg"] = None
            config["special_formatting"]["הפוך לרשימה"]["enabled"] = True
            config["special_formatting"]["הפוך לרשימה"]["command"] = "insertOrderedList"
            config["special_formatting"]["הפוך לרשימה"]["shortcut"] = self.QinsertOrderedList
            config["special_formatting"]["הפוך לרשימה"]["arg"] = None
            config["special_formatting"]["הגדל הזחה"]["enabled"] = True
            config["special_formatting"]["הגדל הזחה"]["command"] = "indent"
            config["special_formatting"]["הגדל הזחה"]["shortcut"] = self.Qindent
            config["special_formatting"]["הגדל הזחה"]["arg"] = None
            config["special_formatting"]["הקטן הזחה"]["enabled"] = True
            config["special_formatting"]["הקטן הזחה"]["command"] = "outdent"
            config["special_formatting"]["הקטן הזחה"]["shortcut"] = self.Qoutdent
            config["special_formatting"]["הקטן הזחה"]["arg"] = None
            config["special_formatting"]["קו באמצע אות"]["enabled"] = True
            config["special_formatting"]["קו באמצע אות"]["command"] = "strikeThrough"
            config["special_formatting"]["קו באמצע אות"]["shortcut"] = self.QstrikeThrough
            config["special_formatting"]["קו באמצע אות"]["arg"] = None
            config["special_formatting"]["טקסט תחתון"]["enabled"] = True
            config["special_formatting"]["טקסט תחתון"]["command"] = "subscript"
            config["special_formatting"]["טקסט תחתון"]["shortcut"] = self.Qsubscript
            config["special_formatting"]["טקסט תחתון"]["arg"] = None
            config["special_formatting"]["מחק קישור"]["enabled"] = True
            config["special_formatting"]["מחק קישור"]["command"] = "createLink"
            config["special_formatting"]["מחק קישור"]["shortcut"] = "Ctrl+Shift+Alt+H"
            config["special_formatting"]["מחק קישור"]["arg"] = None
            config["special_formatting"]["בטל רשימה"]["enabled"] = True
            config["special_formatting"]["בטל רשימה"]["command"] = "insertUnorderedList"
            config["special_formatting"]["בטל רשימה"]["shortcut"] = self.QinsertUnorderedList
            config["special_formatting"]["בטל רשימה"]["arg"] = None
            config["version"]= q_version
            conf4 = config

            if not tosave:
                mw.addonManager.writeConfig("88ערוך שדה במהלך סקירה", conf4)
            tempconf4 = conf4
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לעריכה במהלך מבחן:" + str(e))

        # 'shortcuts': {'cloze': 'Ctrl+Shift+C', 'cloze-alt': 'Ctrl+Shift+Alt+C', 'image-resize': 'Alt+S'},
        # 'special_formatting': {'צבע טקסט 1': {'enabled': True, 'command': 'foreColor', 'shortcut': '2', 'arg': {'type': 'color', 'value': '#000000'}}, 'צבע טקסט 2': {'enabled': True, 'command': 'foreColor', 'shortcut': '3', 'arg': {'type': 'color', 'value': '#3377cc'}}, 'צבע טקסט 3': {'enabled': True, 'command': 'foreColor', 'shortcut': '4', 'arg': {'type': 'color', 'value': '#7e1aee'}}, 'צבע טקסט 4': {'enabled': True, 'command': 'foreColor', 'shortcut': '4', 'arg': {'type': 'color', 'value': '#7e1aee'}}, 'צבע טקסט 5': {'enabled': True, 'command': 'foreColor', 'shortcut': '4', 'arg': {'type': 'color', 'value': '#7e1aee'}}, 'צבע טקסט 6': {'enabled': True, 'command': 'foreColor', 'shortcut': '4', 'arg': {'type': 'color', 'value': '#7e1aee'}}, 'סמן בדגל': {'enabled': False, 'command': 'superscript', 'shortcut': 'Ctrl+Shift+Equal', 'arg': None}, 'הדגש טקסט': {'enabled': False, 'command': 'hiliteColor', 'shortcut': 'Ctrl+Shift+B', 'arg': {'type': 'color', 'value': '#00f'}}, 'הוסף קישור': {'enabled': False, 'command': 'createLink', 'shortcut': 'Ctrl+Shift+H', 'arg': None}, 'הרחקה מהשוליים': {'enabled': False, 'command': 'indent', 'shortcut': 'Ctrl+Shift+BracketRight', 'arg': None}, 'יישור למרכז': {'enabled': False, 'command': 'justifyCenter', 'shortcut': 'Ctrl+Shift+Alt+S', 'arg': None}, 'ישור לשני הצדדים': {'enabled': False, 'command': 'justifyFull', 'shortcut': 'Ctrl+Shift+Alt+B', 'arg': None}, 'יישור לשמאל': {'enabled': False, 'command': 'justifyLeft', 'shortcut': 'Ctrl+Shift+Alt+L', 'arg': None}, 'יישור לימין': {'enabled': False, 'command': 'justifyRight', 'shortcut': 'Ctrl+Shift+Alt+R', 'arg': None}, 'רשימה': {'enabled': False, 'command': 'insertOrderedList', 'shortcut': 'Ctrl+BracketRight', 'arg': None}, 'קרב לשוליים': {'enabled': False, 'command': 'outdent', 'shortcut': 'Ctrl+Shift+BracketLeft', 'arg': None}, 'נקה עיצוב': {'enabled': True, 'command': 'removeFormat', 'shortcut': 'Ctrl+R', 'arg': None}, 'קו באמצע אותיות': {'enabled': False, 'command': 'strikeThrough', 'shortcut': 'Ctrl+Shift+Alt+5', 'arg': None}, 'סמן בדגל כחול': {'enabled': False, 'command': 'subscript', 'shortcut': 'Ctrl+Equal', 'arg': None}, 'סימון אחר': {'enabled': False, 'command': 'superscript', 'shortcut': 'Ctrl+Shift+Equal', 'arg': None}, 'מחק קישור': {'enabled': False, 'command': 'createLink', 'shortcut': 'Ctrl+Shift+Alt+H', 'arg': None}, 'ביטול רשימה': {'enabled': False, 'command': 'insertUnorderedList', 'shortcut': 'Ctrl+BracketLeft', 'arg': None}}

        try:
            config = mw.addonManager.getConfig("99תזמון_מחדש")
            c_add_entry_to_context_menu = config["add_entry_to_context_menu"]
            c_add_num_area_to_dialog = config["add_num_area_to_dialog"]
            c_default_accept_is_ivl_and_due = config["default accept is ivl and due"]
            c_focus_lineedit = config["focus_lineedit"]
            c_one_less_day = config["one_less_day"]
            c_one_more_day = config["one_more_day"]
            c_quick_buttons__left__change_due_and_interval = config["quick_buttons__left__change_due_and_interval"]
            c_quick_buttons__right__change_due_only = config["quick_buttons__right__change_due_only"]
            c_relearn_key = config["relearn_key"]
            c_secondary_accept_1 = config["secondary_accept_1"]
            c_secondary_accept_2 = config["secondary_accept_2"]
            c_show_tooltip = config["show_tooltip"]

            conf5 = {"access_dialog_from_reviewer": self.resched_addon,
                     "add_entry_to_context_menu": c_add_entry_to_context_menu,
                     "add_num_area_to_dialog": c_add_num_area_to_dialog,
                     "default accept is ivl and due": c_default_accept_is_ivl_and_due,
                     "focus_lineedit": c_focus_lineedit,
                     "one_less_day": c_one_less_day,
                     "one_more_day": c_one_more_day,
                     "quick_buttons__left__change_due_and_interval": c_quick_buttons__left__change_due_and_interval,
                     "quick_buttons__right__change_due_only": c_quick_buttons__right__change_due_only,
                     "relearn_key": c_relearn_key,
                     "secondary_accept_1": c_secondary_accept_1,
                     "secondary_accept_2": c_secondary_accept_2,
                     "show_tooltip": c_show_tooltip,
                     }
            if not tosave:
                mw.addonManager.writeConfig("99תזמון_מחדש", conf5)
            tempconf5 = conf5
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לתזמון ידני משודרג:" + str(e))

        conf6 = {"shortcut": self.hide_ans}
        try:
            if not tosave:
                mw.addonManager.writeConfig("1566569834", conf6)
            tempconf6 = conf6
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים להסתרת תשובה:" + str(e))

        conf7 = {"hotkey": self.hide_ans}
        try:
            if not tosave:
                mw.addonManager.writeConfig("1966460736", conf6)
            tempconf7 = conf7
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים להסתרת תשובה:" + str(e))

        conf8 = {"ShortCut": self.browser_refresh}
        try:
            if not tosave:
                mw.addonManager.writeConfig("CTRLF5_to_Refresh_the_Browser", conf8)
            tempconf8 = conf8
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לרענון דפדוף:" + str(e))

        config = mw.addonManager.getConfig("00000000הגדלת_גופן")
        config["size_Shortcut"] = self.editor_fontsize
        config["font_Shortcut"] = self.editor_fontfamily
        conf9 = config
        try:
            if not tosave:
                mw.addonManager.writeConfig("00000000הגדלת_גופן", conf9)
            tempconf9 = conf9
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים לשינוי גודל וכתב בעורך:" + str(e))

        conf10 = {"shortcut": self.hide_ans}
        try:
            if not tosave:
                mw.addonManager.writeConfig("1566569834", conf6)
            tempconf10 = conf10
        except Exception as e:
            showInfo("שגיאה בשמירת שינויים להסתרת תשובה:" + str(e))

        if tosave:
            return tempconf1, tempconf2, tempconf3, tempconf4, tempconf5, tempconf6, tempconf7, tempconf8, tempconf9, tempconf10
        ################################
        showInfo("<div style='color: red;\
        font-size: 15px;'> הפעל מחדש את התוכנה להחלת השינויים. </div>\
        ", title="הגדרות מקשי קיצור")
        refreshConfig()
        self.close()

    def onRestoreDefaults(self):
        global tempsettings, tempconf1, tempconf2, tempconf3, tempconf4, tempconf5, tempconf6, tempconf7, tempconf8, tempconf9, tempconf10
        tempsettings = 1
        conf = {
            "^Button Colors": True,
            "editor add card close window": "<default>",
            "editor add media": "F3",
            "editor bold": "Ctrl+B",
            "editor card layout": "Ctrl+L",
            "editor change col": "F8",
            "editor change deck": "<nop>",
            "editor change note type": "Ctrl+N",
            "editor cloze": "Ctrl+Shift+C",
            "editor cloze alt": "Ctrl+Shift+Alt+C",
            "editor cloze forced increment": "<nop>",
            "editor cloze no increment": "<nop>",
            "editor confirm add card": "Ctrl+Return",
            "editor focus tags": "Ctrl+Shift+T",
            "editor foreground": "F7",
            "editor italic": "Ctrl+I",
            "editor record sound": "F5",
            "editor remove format": "Ctrl+R",
            "editor subscript": "Ctrl+=",
            "editor superscript": "Ctrl++",
            "editor toggle sticky all": "Shift+F9",
            "editor toggle sticky current": "F9",
            "editor underline": "Ctrl+U",
            "create_deck": "ctrl+shift+c",
            "main add": "A",
            "main browse": "B",
            "main deckbrowser": "D",
            "main stats": "T",
            "main study": "S",
            "main sync": "Y",
            "m_toolbox _duplicates": "Ctrl+Shift+.",
            "m_toolbox addons": "Ctrl+Shift+A",
            "m_toolbox create filtered deck": "F",
            "m_toolbox export": "Ctrl+E",
            "m_toolbox import": "Ctrl+Shift+I",
            "m_toolbox preferences": "Ctrl+P",
            "m_toolbox quit": "Ctrl+Q",
            #     "m_toolbox see documentation": "F1",
            "m_toolbox study": "/",
            "m_toolbox switch profile": "Ctrl+Shift+P",
            "m_toolbox undo": "Ctrl+Z",
            "reviewer bury card": "-",
            "reviewer bury note": "=",
            "reviewer card info": "I",
            "reviewer choice 1": "1",
            "reviewer choice 2": "2",
            "reviewer choice 3": "3",
            "reviewer choice 4": "4",
            "reviewer delete note": "Ctrl+Delete",
            "reviewer edit current": "E",
            "reviewer flip card 1": " ",
            "reviewer flip card 2": "Qt.Key_Return",
            "reviewer flip card 3": "Qt.Key_Enter",
            "reviewer mark card": "*",
            "reviewer more options": "M",
            "reviewer options menu": "o",
            "reviewer pause audio": "5",
            "reviewer play recorded voice": "v",
            "reviewer previous card info": "Alt+I",
            "reviewer record voice": "Shift+v",
            "reviewer replay audio 1": "r",
            "reviewer replay audio 2": "F5",
            "reviewer seek backward": "6",
            "reviewer seek forward": "7",
            "reviewer set due date": "Ctrl+Shift+D",
            "reviewer set flag 0": "Ctrl+0",
            "reviewer set flag 1": "Ctrl+1",
            "reviewer set flag 2": "Ctrl+2",
            "reviewer set flag 4": "Ctrl+4",
            "reviewer set flag 3": "Ctrl+3",
            "reviewer suspend card": "@",
            "reviewer suspend note": "!",
            "window_browser add note": "Ctrl+E",
            "window_browser add tag": "Ctrl+Shift+A",
            "window_browser change deck": "Ctrl+D",
            "window_browser change note type": "Ctrl+Shift+M",
            "window_browser clear unused tags": "<nop>",
            "window_browser close": "Ctrl+W",
            "window_browser delete": "Ctrl+Del",
            "window_browser filter": "Ctrl+Shift+F",
            "window_browser find": "Ctrl+F",
            "window_browser find and replace": "Ctrl+Alt+F",
            "window_browser find duplicates": "<nop>",
            "window_browser first card": "Home",
            "window_browser flag_blue": "Ctrl+4",
            "window_browser flag_green": "Ctrl+3",
            "window_browser flag_orange": "Ctrl+2",
            "window_browser flag_red": "Ctrl+1",
            "window_browser goto card list": "Ctrl+Shift+L",
            "window_browser goto next note": "Ctrl+N",
            "window_browser goto note": "Ctrl+Shift+N",
            "window_browser goto previous note": "Ctrl+P",
            "window_browser goto sidebar": "Ctrl+Shift+R",
            #    "window_browser guide": "F1",
            "window_browser info": "Ctrl+Shift+I",
            "window_browser invert selection": "Ctrl+Alt+S",
            "window_browser last card": "End",
            "window_browser manage note types": "<nop>",
            "window_browser preview": "Ctrl+Shift+P",
            "window_browser remove tag": "Ctrl+Alt+Shift+A",
            "window_browser reposition": "Ctrl+Shift+S",
            "window_browser reschedule": "Ctrl+Shift+D",
            "window_browser _remove current filter": "<nop>",
            "window_browser save current filter": "<nop>",
            "window_browser select all": "Ctrl+Alt+A",
            "window_browser select notes": "<nop>",
            "window_browser sidebar search": "Alt+1",
            "window_browser sidebar select": "Alt+2",
            "window_browser suspend": "Ctrl+J",
            "window_browser toggle mark": "Ctrl+K",
            "window_browser undo": "Ctrl+Alt+Z",
            "Ω enable conflict warning": "y",
            "Ω enable editor": "y",
            "Ω enable m_toolbox": "y",
            "Ω enable main": "y",
            "Ω enable reviewer": "y",
            "Ω enable window_browser": "y",
            "keys": [["#aaaa7f", "Ctrl+F7"], ["#ff557f", "Ctrl+F8"], ["#55aaff", "Ctrl+F9"], ["#000000", "Ctrl+F10"],
                     ["#3377cc", "Ctrl+F11"], ["#7e1aee", "Ctrl+F12"]],
            "^Tooltip Text Color": 13,
            "deck_rename": "ctrl+alt+f1",
            "deck_options": "ctrl+alt+f2",
            "deck_export": "ctrl+alt+f3",
            "deck_delete": "ctrl+alt+f4",
            "deck_create_sub_deck": "ctrl+alt+f5",
            "deck_move": "ctrl+alt+f6",
            "deck_overview": "ctrl+alt+f7",
            "deck_unbury": "ctrl+alt+f8",
            "deck_filter": "ctrl+alt+f9",
            "deck_custom": "ctrl+alt+f10",
            "deck_rebuild_f_deck": "ctrl+alt+f11",
            "deck_empty": "ctrl+alt+f12",
            "^  Style Main Screen Buttons": 123,
            " ^Button Colors": 123,
        }
        # config = mw.addonManager.getConfig("1136455830")
        config = mw.addonManager.getConfig("444444441136455830")
        config["Button_ Shortcut_ Skip Button"] = "\u05dc"
        config["Button_ Shortcut_ Info Button"] = "\u05de"
        config["Button_ Shortcut_ Undo Button"] = "\u05d7"
        config["Button_ Shortcut_ Show Skipped Button"] = "ctrl+shift+s"
        conf2 = config

        conf3 = {"hotkey": "`", "show_defer_button": True}

        config = mw.addonManager.getConfig("88ערוך שדה במהלך סקירה")
        q_ctrl_click = config["ctrl_click"]
        q_outline = config["outline"]
        q_process_paste = config["process_paste"]
        q_remove_span = config["remove_span"]
        q_tag = config["tag"]
        q_resize_image_default_state = config["resize_image_default_state"]
        q_resize_image_preserve_ratio = config["resize_image_preserve_ratio"]
        q_shortcuts = config["shortcuts"]
        q_version = config["version"]

        config["reviewer_font_shortcut"] = "ctrl+f1"
        config["reviewer_size_shortcut"] = "ctrl+f2"
        config["ctrl_click"] = q_ctrl_click
        config["outline"] = q_outline
        config["process_paste"] = q_process_paste
        config["remove_span"] = q_remove_span
        config["tag"] = q_tag
        config["resize_image_default_state"] = q_resize_image_default_state
        config["resize_image_preserve_ratio"] = q_resize_image_preserve_ratio
        config["shortcuts"] = q_shortcuts
        config["special_formatting"]["צבע טקסט 1"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 1"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 1"]["shortcut"] = self.qforec1
        config["special_formatting"]["צבע טקסט 1"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 1"]["arg"]["value"] = self.Qccolor1
        config["special_formatting"]["צבע טקסט 2"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 2"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 2"]["shortcut"] = self.qforec2
        config["special_formatting"]["צבע טקסט 2"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 2"]["arg"]["value"] = self.Qccolor2
        config["special_formatting"]["צבע טקסט 3"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 3"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 3"]["shortcut"] = self.qforec3
        config["special_formatting"]["צבע טקסט 3"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 3"]["arg"]["value"] = self.Qccolor3
        config["special_formatting"]["צבע טקסט 4"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 4"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 4"]["shortcut"] = self.qforec4
        config["special_formatting"]["צבע טקסט 4"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 4"]["arg"]["value"] = self.Qccolor4
        config["special_formatting"]["צבע טקסט 5"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 5"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 5"]["shortcut"] = self.qforec5
        config["special_formatting"]["צבע טקסט 5"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 5"]["arg"]["value"] = self.Qccolor5
        config["special_formatting"]["צבע טקסט 6"]["enabled"] = True
        config["special_formatting"]["צבע טקסט 6"]["command"] = "foreColor"
        config["special_formatting"]["צבע טקסט 6"]["shortcut"] = self.qforec6
        config["special_formatting"]["צבע טקסט 6"]["arg"]["type"] = "color"
        config["special_formatting"]["צבע טקסט 6"]["arg"]["value"] = self.Qccolor6
        config["special_formatting"]["טקסט עליון"]["enabled"] = True
        config["special_formatting"]["טקסט עליון"]["command"] = "superscript"
        config["special_formatting"]["טקסט עליון"]["shortcut"] = self.Qsuperscript
        config["special_formatting"]["טקסט עליון"]["arg"] = None
        config["special_formatting"]["הדגש טקסט"]["enabled"] = True
        config["special_formatting"]["הדגש טקסט"]["command"] = "hiliteColor"
        config["special_formatting"]["הדגש טקסט"]["shortcut"] = self.Qbold
        config["special_formatting"]["הדגש טקסט"]["arg"]["type"] = "color"
        config["special_formatting"]["הדגש טקסט"]["arg"]["value"] = "#00f"
        config["special_formatting"]["הוסף קישור"]["enabled"] = True
        config["special_formatting"]["הוסף קישור"]["command"] = "createLink"
        config["special_formatting"]["הוסף קישור"]["shortcut"] = "Ctrl+Shift+H"
        config["special_formatting"]["הוסף קישור"]["arg"] = None
        config["special_formatting"]["הגדל הזחה"]["enabled"] = True
        config["special_formatting"]["הגדל הזחה"]["command"] = "indent"
        config["special_formatting"]["הגדל הזחה"]["shortcut"] = self.Qindent
        config["special_formatting"]["הגדל הזחה"]["arg"] = None
        config["special_formatting"]["יישור למרכז"]["enabled"] = True
        config["special_formatting"]["יישור למרכז"]["command"] = "justifyCenter"
        config["special_formatting"]["יישור למרכז"]["shortcut"] = self.QjustifyCenter
        config["special_formatting"]["יישור למרכז"]["arg"] = None
        config["special_formatting"]["יישור לשני הצדדים"]["enabled"] = True
        config["special_formatting"]["יישור לשני הצדדים"]["command"] = "justifyFull"
        config["special_formatting"]["יישור לשני הצדדים"]["shortcut"] = self.QjustifyFull
        config["special_formatting"]["יישור לשני הצדדים"]["arg"] = None
        config["special_formatting"]["יישור לשמאל"]["enabled"] = True
        config["special_formatting"]["יישור לשמאל"]["command"] = "justifyLeft"
        config["special_formatting"]["יישור לשמאל"]["shortcut"] = self.QjustifyLeft
        config["special_formatting"]["יישור לשמאל"]["arg"] = None
        config["special_formatting"]["יישור לימין"]["enabled"] = True
        config["special_formatting"]["יישור לימין"]["command"] = "justifyRight"
        config["special_formatting"]["יישור לימין"]["shortcut"] = self.QjustifyRight
        config["special_formatting"]["יישור לימין"]["arg"] = None
        config["special_formatting"]["הפוך לרשימה"]["enabled"] = True
        config["special_formatting"]["הפוך לרשימה"]["command"] = "insertOrderedList"
        config["special_formatting"]["הפוך לרשימה"]["shortcut"] = self.QinsertOrderedList
        config["special_formatting"]["הפוך לרשימה"]["arg"] = None
        config["special_formatting"]["הגדל הזחה"]["enabled"] = True
        config["special_formatting"]["הגדל הזחה"]["command"] = "indent"
        config["special_formatting"]["הגדל הזחה"]["shortcut"] = self.Qindent
        config["special_formatting"]["הגדל הזחה"]["arg"] = None
        config["special_formatting"]["הקטן הזחה"]["enabled"] = True
        config["special_formatting"]["הקטן הזחה"]["command"] = "outdent"
        config["special_formatting"]["הקטן הזחה"]["shortcut"] = self.Qoutdent
        config["special_formatting"]["הקטן הזחה"]["arg"] = None
        config["special_formatting"]["קו באמצע אות"]["enabled"] = True
        config["special_formatting"]["קו באמצע אות"]["command"] = "strikeThrough"
        config["special_formatting"]["קו באמצע אות"]["shortcut"] = self.QstrikeThrough
        config["special_formatting"]["קו באמצע אות"]["arg"] = None
        config["special_formatting"]["טקסט תחתון"]["enabled"] = True
        config["special_formatting"]["טקסט תחתון"]["command"] = "subscript"
        config["special_formatting"]["טקסט תחתון"]["shortcut"] = self.Qsubscript
        config["special_formatting"]["טקסט תחתון"]["arg"] = None
        config["special_formatting"]["מחק קישור"]["enabled"] = True
        config["special_formatting"]["מחק קישור"]["command"] = "createLink"
        config["special_formatting"]["מחק קישור"]["shortcut"] = "Ctrl+Shift+Alt+H"
        config["special_formatting"]["מחק קישור"]["arg"] = None
        config["special_formatting"]["בטל רשימה"]["enabled"] = True
        config["special_formatting"]["בטל רשימה"]["command"] = "insertUnorderedList"
        config["special_formatting"]["בטל רשימה"]["shortcut"] = self.QinsertUnorderedList
        config["special_formatting"]["בטל רשימה"]["arg"] = None
        config["version"] = q_version
        conf4 = config

        try:
            config = mw.addonManager.getConfig("99תזמון_מחדש")
            c_add_entry_to_context_menu = config["add_entry_to_context_menu"]
            c_add_num_area_to_dialog = config["add_num_area_to_dialog"]
            c_default_accept_is_ivl_and_due = config["default accept is ivl and due"]
            c_focus_lineedit = config["focus_lineedit"]
            c_one_less_day = config["one_less_day"]
            c_one_more_day = config["one_more_day"]
            c_quick_buttons__left__change_due_and_interval = config["quick_buttons__left__change_due_and_interval"]
            c_quick_buttons__right__change_due_only = config["quick_buttons__right__change_due_only"]
            c_relearn_key = config["relearn_key"]
            c_secondary_accept_1 = config["secondary_accept_1"]
            c_secondary_accept_2 = config["secondary_accept_2"]
            c_show_tooltip = config["show_tooltip"]
            conf5 = {"access_dialog_from_reviewer": "ctrl+shift+r",
                     "add_entry_to_context_menu": c_add_entry_to_context_menu,
                     "add_num_area_to_dialog": c_add_num_area_to_dialog,
                     "default accept is ivl and due": c_default_accept_is_ivl_and_due,
                     "focus_lineedit": c_focus_lineedit,
                     "one_less_day": c_one_less_day,
                     "one_more_day": c_one_more_day,
                     "quick_buttons__left__change_due_and_interval": c_quick_buttons__left__change_due_and_interval,
                     "quick_buttons__right__change_due_only": c_quick_buttons__right__change_due_only,
                     "relearn_key": c_relearn_key,
                     "secondary_accept_1": c_secondary_accept_1,
                     "secondary_accept_2": c_secondary_accept_2,
                     "show_tooltip": c_show_tooltip,
                     }
        except:
            pass

        conf6 = {"shortcut": "ctrl+shift+h"}
        conf7 = {"hotkey": "Ctrl+Alt+Shift+R"}


        conf8 = {"ShortCut": "ctrl+f5"}

        config = mw.addonManager.getConfig("00000000הגדלת_גופן")
        config["font_Shortcut"] = "ctrl+f1"
        config["size_Shortcut"] = "ctrl+f2"
        conf9 = config

        conf10 = {"shortcut": "ctrl+shift+h"}

        restore = askUser("כל המקשי קיצור יחזרו להגדרה המקורית. האם אתה בטוח?", defaultno=True, title="מקשי קיצור")
        if restore:
            mw.addonManager.writeConfig(__name__, conf)
            tempconf1 = conf
            try:
                mw.addonManager.writeConfig("444444441136455830", conf2)
                # mw.addonManager.writeConfig("1136455830", conf2)
                tempconf2 = conf2
            except:
                pass
            try:
                mw.addonManager.writeConfig(DEFER_ADDON_FOLDER, conf3)
                tempconf3 = conf3
            except:
                pass
            try:
                mw.addonManager.writeConfig("88ערוך שדה במהלך סקירה", conf4)
                tempconf4 = conf4
            except:
                pass
            try:
                mw.addonManager.writeConfig("99תזמון_מחדש", conf5)
                tempconf5 = conf5
            except:
                pass
            try:
                mw.addonManager.writeConfig("1566569834", conf6)
                tempconf6 = conf6
            except:
                pass
            try:
                mw.addonManager.writeConfig("1966460736", conf7)
                tempconf7 = conf7
            except:
                pass
            try:
                mw.addonManager.writeConfig("CTRLF5_to_Refresh_the_Browser", conf8)
                tempconf8 = conf8
            except:
                pass
            try:
                mw.addonManager.writeConfig("00000000הגדלת_גופן", conf9)
                tempconf9 = conf9
            except:
                pass
            try:
                mw.addonManager.writeConfig("1566569834", conf10)
                tempconf10 = conf10
            except:
                pass
            self.close()
            refreshConfig()
        else:
            return

    def getNewColor(self, color_variable, color_button, current_color=QColor(255, 0, 0, 127)):
        color_window = QColorDialog()
        qcolor = QColor(0, 0, 0)
        qcolor.setNamedColor(current_color)
        color = color_window.getColor(qcolor)
        if color.isValid():
            color = color.name()
            if color_variable == "fore_color1":
                self.fore_color1 = color
            elif color_variable == "fore_color2":
                self.fore_color2 = color
            elif color_variable == "fore_color3":
                self.fore_color3 = color
            elif color_variable == "fore_color4":
                self.fore_color4 = color
            elif color_variable == "fore_color5":
                self.fore_color5 = color
            elif color_variable == "fore_color6":
                self.fore_color6 = color
            elif color_variable == "Qccolor1":
                self.Qccolor1 = color
            elif color_variable == "Qccolor2":
                self.Qccolor2 = color
            elif color_variable == "Qccolor3":
                self.Qccolor3 = color
            elif color_variable == "Qccolor4":
                self.Qccolor4 = color
            elif color_variable == "Qccolor5":
                self.Qccolor5 = color
            elif color_variable == "Qccolor6":
                self.Qccolor6 = color
            self.changeButtonColor(color_button, color)

    def changeButtonColor(self, button, color):
        pixmap = QPixmap(95, 18)
        qcolour = QColor(0, 0, 0)
        qcolour.setNamedColor(color)
        pixmap.fill(qcolour)
        button.setIcon(QIcon(pixmap))
        button.setIconSize(QSize(95, 18))

    def getcolorconfig(self, a, b):
        config = mw.addonManager.getConfig(__name__)
        colorconfig = config['keys']
        c = colorconfig[a][b]
        return c

    def updateShortcut(self, button_variable, combination=None):
        """Update hotkey label and attribute"""
        if button_variable == " editor_add_card_close_window":
            shortcut = combination or self.editor_add_card_close_window
            self.add_card_close_windowShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_add_media":
            shortcut = combination or self.editor_add_media
            self.add_mediaShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_bold":
            shortcut = combination or self.editor_bold
            self.boldShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_card_layout":
            shortcut = combination or self.editor_card_layout
            self.card_layoutShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_change_col":
            shortcut = combination or self.editor_change_col
            self.change_colShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_change_deck":
            shortcut = combination or self.editor_change_deck
            self.change_deckShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_change_note_type":
            shortcut = combination or self.editor_change_note_type
            self.change_note_typeShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_cloze":
            shortcut = combination or self.editor_cloze
            self.clozeShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        # elif button_variable == "clozer":
        #     shortcut = combination or self.clozer
        #     self.cloze_altShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        # elif button_variable == "clozus":
        #     shortcut = combination or self.clozus
        #     self.cloze_forced_incrementShortcut_button.setText(
        #         "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        # elif button_variable == "clozenoincrement":
        #     shortcut = combination or self.clozenoincrement
        #     self.cloze_no_incrementShortcut_button.setText(
        #         "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_confirm_add_card":
            shortcut = combination or self.editor_confirm_add_card
            self.confirm_add_cardShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_focus_tags":
            shortcut = combination or self.editor_focus_tags
            self.focus_tagsShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_foreground":
            shortcut = combination or self.editor_foreground
            self.foregroundShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_italic":
            shortcut = combination or self.editor_italic
            self.italicShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_record_sound":
            shortcut = combination or self.editor_record_sound
            self.record_soundShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_remove_format":
            shortcut = combination or self.editor_remove_format
            self.remove_formatShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_subscript":
            shortcut = combination or self.editor_subscript
            self.subscriptShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_superscript":
            shortcut = combination or self.editor_superscript
            self.superscriptShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_toggle_sticky_all":
            shortcut = combination or self.editor_toggle_sticky_all
            self.toggle_sticky_allShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_toggle_sticky_current":
            shortcut = combination or self.editor_toggle_sticky_current
            self.toggle_sticky_currentShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_underline":
            shortcut = combination or self.editor_underline
            self.underlineShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_add":
            shortcut = combination or self._add
            self.main_addShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_browse":
            shortcut = combination or self._browse
            self.main_browseShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_deckbrowser":
            shortcut = combination or self._deckbrowser
            self.main_deckbrowserShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_stats":
            shortcut = combination or self._stats
            self.main_statsShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_study":
            shortcut = combination or self._study
            self.main_studyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "_sync":
            shortcut = combination or self._sync
            self.main_syncShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox__duplicates":
            shortcut = combination or self.toolbox__duplicates
            self.m_toolbox__duplicatesShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_addons":
            shortcut = combination or self.toolbox_addons
            self.m_toolbox_addonsShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_create_filtered_deck":
            shortcut = combination or self.toolbox_create_filtered_deck
            self.m_toolbox_create_filtered_deckShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_export":
            shortcut = combination or self.toolbox_export
            self.m_toolbox_exportShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_import":
            shortcut = combination or self.toolbox_import
            self.m_toolbox_importShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_preferences":
            shortcut = combination or self.toolbox_preferences
            self.m_toolbox_preferencesShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_quit":
            shortcut = combination or self.toolbox_quit
            self.m_toolbox_quitShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        #       elif button_variable == "toolbox_see_documentation":
        #           shortcut = combination or self.toolbox_see_documentation
        #           self.m_toolbox_see_documentationShortcut_button.setText(
        #               "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_study":
            shortcut = combination or self.toolbox_study
            self.m_toolbox_studyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_switch_profile":
            shortcut = combination or self.toolbox_switch_profile
            self.m_toolbox_switch_profileShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "toolbox_undo":
            shortcut = combination or self.toolbox_undo
            self.m_toolbox_undoShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_bury_card":
            shortcut = combination or self.reviewer_bury_card
            self.reviewer_bury_cardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_bury_note":
            shortcut = combination or self.reviewer_bury_note
            self.reviewer_bury_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_card_info":
            shortcut = combination or self.reviewer_card_info
            self.reviewer_card_infoShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_choice_1":
            shortcut = combination or self.reviewer_choice_1
            self.reviewer_choice_1Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_choice_2":
            shortcut = combination or self.reviewer_choice_2
            self.reviewer_choice_2Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_choice_3":
            shortcut = combination or self.reviewer_choice_3
            self.reviewer_choice_3Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_choice_4":
            shortcut = combination or self.reviewer_choice_4
            self.reviewer_choice_4Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_delete_note":
            shortcut = combination or self.reviewer_delete_note
            self.reviewer_delete_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_edit_current":
            shortcut = combination or self.reviewer_edit_current
            self.reviewer_edit_currentShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_flip_card_1":
            shortcut = combination or self.reviewer_flip_card_1
            self.reviewer_flip_card_1Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_flip_card_2":
            shortcut = combination or self.reviewer_flip_card_2
            self.reviewer_flip_card_2Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_flip_card_3":
            shortcut = combination or self.reviewer_flip_card_3
            self.reviewer_flip_card_3Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_mark_card":
            shortcut = combination or self.reviewer_mark_card
            self.reviewer_mark_cardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_more_options":
            shortcut = combination or self.reviewer_more_options
            self.reviewer_more_optionsShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_options_menu":
            shortcut = combination or self.reviewer_options_menu
            self.reviewer_options_menuShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_pause_audio":
            shortcut = combination or self.reviewer_pause_audio
            self.reviewer_pause_audioShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_play_recorded_voice":
            shortcut = combination or self.reviewer_play_recorded_voice
            self.reviewer_play_recorded_voiceShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_previous_card_info":
            shortcut = combination or self.reviewer_previous_card_info
            self.reviewer_previous_card_infoShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_record_voice":
            shortcut = combination or self.reviewer_record_voice
            self.reviewer_record_voiceShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_replay_audio_1":
            shortcut = combination or self.reviewer_replay_audio_1
            self.reviewer_replay_audio_1Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_replay_audio_2":
            shortcut = combination or self.reviewer_replay_audio_2
            self.reviewer_replay_audio_2Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_seek_backward":
            shortcut = combination or self.reviewer_seek_backward
            self.reviewer_seek_backwardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_seek_forward":
            shortcut = combination or self.reviewer_seek_forward
            self.reviewer_seek_forwardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_due_date":
            shortcut = combination or self.reviewer_set_due_date
            self.reviewer_set_due_dateShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_flag_0":
            shortcut = combination or self.reviewer_set_flag_0
            self.reviewer_set_flag_0Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_flag_2":
            shortcut = combination or self.reviewer_set_flag_2
            self.reviewer_set_flag_2Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_flag_1":
            shortcut = combination or self.reviewer_set_flag_1
            self.reviewer_set_flag_1Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_flag_4":
            shortcut = combination or self.reviewer_set_flag_4
            self.reviewer_set_flag_4Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_set_flag_3":
            shortcut = combination or self.reviewer_set_flag_3
            self.reviewer_set_flag_3Shortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_suspend_card":
            shortcut = combination or self.reviewer_suspend_card
            self.reviewer_suspend_cardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "reviewer_suspend_note":
            shortcut = combination or self.reviewer_suspend_note
            self.reviewer_suspend_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_add_note":
            shortcut = combination or self.window_browser_add_note
            self.window_browser_add_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_add_tag":
            shortcut = combination or self.window_browser_add_tag
            self.window_browser_add_tagShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_change_deck":
            shortcut = combination or self.window_browser_change_deck
            self.window_browser_change_deckShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_change_note_type":
            shortcut = combination or self.window_browser_change_note_type
            self.window_browser_change_note_typeShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_clear_unused_tags":
            shortcut = combination or self.window_browser_clear_unused_tags
            self.window_browser_clear_unused_tagsShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_close":
            shortcut = combination or self.window_browser_close
            self.window_browser_closeShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_delete":
            shortcut = combination or self.window_browser_delete
            self.window_browser_deleteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_filter":
            shortcut = combination or self.window_browser_filter
            self.window_browser_filterShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_find":
            shortcut = combination or self.window_browser_find
            self.window_browser_findShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_find_and_replace":
            shortcut = combination or self.window_browser_find_and_replace
            self.window_browser_find_and_replaceShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_find_duplicates":
            shortcut = combination or self.window_browser_find_duplicates
            self.window_browser_find_duplicatesShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_first_card":
            shortcut = combination or self.window_browser_first_card
            self.window_browser_first_cardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_flag_blue":
            shortcut = combination or self.window_browser_flag_blue
            self.window_browser_flag_blueShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_flag_green":
            shortcut = combination or self.window_browser_flag_green
            self.window_browser_flag_greenShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_flag_orange":
            shortcut = combination or self.window_browser_flag_orange
            self.window_browser_flag_orangeShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_flag_red":
            shortcut = combination or self.window_browser_flag_red
            self.window_browser_flag_redShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_goto_card_list":
            shortcut = combination or self.window_browser_goto_card_list
            self.window_browser_goto_card_listShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_goto_next_note":
            shortcut = combination or self.window_browser_goto_next_note
            self.window_browser_goto_next_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_goto_note":
            shortcut = combination or self.window_browser_goto_note
            self.window_browser_goto_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_goto_previous_note":
            shortcut = combination or self.window_browser_goto_previous_note
            self.window_browser_goto_previous_noteShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_goto_sidebar":
            shortcut = combination or self.window_browser_goto_sidebar
            self.window_browser_goto_sidebarShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        #    elif button_variable == "window_browser_guide":
        #        shortcut = combination or self.window_browser_guide
        #        self.window_browser_guideShortcut_button.setText(
        #            "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_info":
            shortcut = combination or self.window_browser_info
            self.window_browser_infoShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_invert_selection":
            shortcut = combination or self.window_browser_invert_selection
            self.window_browser_invert_selectionShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_last_card":
            shortcut = combination or self.window_browser_last_card
            self.window_browser_last_cardShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_manage_note_types":
            shortcut = combination or self.window_browser_manage_note_types
            self.window_browser_manage_note_typesShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_preview":
            shortcut = combination or self.window_browser_preview
            self.window_browser_previewShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_remove_current_filter":
            shortcut = combination or self.window_browser_remove_current_filter
            self.window_browser_remove_current_filterShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_remove_tag":
            shortcut = combination or self.window_browser_remove_tag
            self.window_browser_remove_tagShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_reposition":
            shortcut = combination or self.window_browser_reposition
            self.window_browser_repositionShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_reschedule":
            shortcut = combination or self.window_browser_reschedule
            self.window_browser_rescheduleShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_save_current_filter":
            shortcut = combination or self.window_browser_save_current_filter
            self.window_browser_save_current_filterShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_select_all":
            shortcut = combination or self.window_browser_select_all
            self.window_browser_select_allShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_select_notes":
            shortcut = combination or self.window_browser_select_notes
            self.window_browser_select_notesShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_sidebar_search":
            shortcut = combination or self.window_browser_sidebar_search
            self.window_browser_sidebar_searchShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_sidebar_select":
            shortcut = combination or self.window_browser_sidebar_select
            self.window_browser_sidebar_selectShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_suspend":
            shortcut = combination or self.window_browser_suspend
            self.window_browser_suspendShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_toggle_mark":
            shortcut = combination or self.window_browser_toggle_mark
            self.window_browser_toggle_markShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "window_browser_undo":
            shortcut = combination or self.window_browser_undo
            self.window_browser_undoShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_conflict_warning":
            shortcut = combination or self.Ω_enable_conflict_warning
            self.Ω_enable_conflict_warningShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_editor":
            shortcut = combination or self.Ω_enable_editor
            self.Ω_enable_editorShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_m_toolbox":
            shortcut = combination or self.Ω_enable_m_toolbox
            self.Ω_enable_m_toolboxShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_main":
            shortcut = combination or self.Ω_enable_main
            self.Ω_enable_mainShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_reviewer":
            shortcut = combination or self.Ω_enable_reviewer
            self.Ω_enable_reviewerShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Ω_enable_window_browser":
            shortcut = combination or self.Ω_enable_window_browser
            self.Ω_enable_window_browserShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color1_shortcut":
            shortcut = combination or self.color1_shortcut
            self.color1Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color2_shortcut":
            shortcut = combination or self.color2_shortcut
            self.color2Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color3_shortcut":
            shortcut = combination or self.color3_shortcut
            self.color3Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color4_shortcut":
            shortcut = combination or self.color4_shortcut
            self.color4Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color5_shortcut":
            shortcut = combination or self.color5_shortcut
            self.color5Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "color6_shortcut":
            shortcut = combination or self.color6_shortcut
            self.color6Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        ###################33333333333333333333333333333333333333333333333333333333333333333333333333333333333
        elif button_variable == "Button_Skip_Button":
            shortcut = combination or self.Button_Skip_Button
            self.Skip_ButtonShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Button_Info_Button":
            shortcut = combination or self.Button_Info_Button
            self.Info_ButtonShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Button_Undo_Button":
            shortcut = combination or self.Button_Undo_Button
            self.Undo_ButtonShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
            #########
        elif button_variable == "Button_Defer_Button":
            shortcut = combination or self.Button_Defer_Button
            self.Defer_ButtonShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
            ############
        elif button_variable == "qforec1":
            shortcut = combination or self.qforec1
            self.Q_forec1Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "qforec2":
            shortcut = combination or self.qforec2
            self.Q_forec2Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "qforec3":
            shortcut = combination or self.qforec3
            self.Q_forec3Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "qforec4":
            shortcut = combination or self.qforec4
            self.Q_forec4Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "qforec5":
            shortcut = combination or self.qforec5
            self.Q_forec5Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "qforec6":
            shortcut = combination or self.qforec6
            self.Q_forec6Shortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Qbold":
            shortcut = combination or self.Qbold
            self.QboldShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Qindent":
            shortcut = combination or self.Qindent
            self.QindentShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QjustifyCenter":
            shortcut = combination or self.QjustifyCenter
            self.QjustifyCenterShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QjustifyFull":
            shortcut = combination or self.QjustifyFull
            self.QjustifyFullShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QjustifyLeft":
            shortcut = combination or self.QjustifyLeft
            self.QjustifyLeftShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QjustifyRight":
            shortcut = combination or self.QjustifyRight
            self.QjustifyRightShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QinsertOrderedList":
            shortcut = combination or self.QinsertOrderedList
            self.QinsertOrderedListShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Qoutdent":
            shortcut = combination or self.Qoutdent
            self.QoutdentShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QremoveFormat":
            shortcut = combination or self.QremoveFormat
            self.QremoveFormatShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QstrikeThrough":
            shortcut = combination or self.QstrikeThrough
            self.QstrikeThroughShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Qsubscript":
            shortcut = combination or self.Qsubscript
            self.QsubscriptShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "Qsuperscript":
            shortcut = combination or self.Qsuperscript
            self.QsuperscriptShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "QinsertUnorderedList":
            shortcut = combination or self.QinsertUnorderedList
            self.QinsertUnorderedListShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "create_deck":
            shortcut = combination or self.create_deck
            self.create_deckShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "hide_ans":
            shortcut = combination or self.hide_ans
            self.hide_ansShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "resched_addon":
            shortcut = combination or self.resched_addon
            self.resched_addonShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "show_skipped":
            shortcut = combination or self.show_skipped
            self.show_skippedShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_rename":
            shortcut = combination or self.deck_rename
            self.deck_renameShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_options":
            shortcut = combination or self.deck_options
            self.deck_optionsShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_export":
            shortcut = combination or self.deck_export
            self.deck_exportShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_delete":
            shortcut = combination or self.deck_delete
            self.deck_deleteShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_create_sub_deck":
            shortcut = combination or self.deck_create_sub_deck
            self.deck_create_sub_deckShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_move":
            shortcut = combination or self.deck_move
            self.deck_moveShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_overview":
            shortcut = combination or self.deck_overview
            self.deck_overviewShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_unbury":
            shortcut = combination or self.deck_unbury
            self.deck_unburyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_filter":
            shortcut = combination or self.deck_filter
            self.deck_filterShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_custom":
            shortcut = combination or self.deck_custom
            self.deck_customShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_rebuild_f_deck":
            shortcut = combination or self.deck_rebuild_f_deck
            self.deck_rebuild_f_deckShortcut_button.setText(
                "לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "deck_empty":
            shortcut = combination or self.deck_empty
            self.deck_emptyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "browser_refresh":
            shortcut = combination or self.browser_refresh
            self.browser_refreshShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "review_fontsize":
            shortcut = combination or self.review_fontsize
            self.review_fontsizeShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "review_fontfamily":
            shortcut = combination or self.review_fontfamily
            self.review_fontfamilyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_fontsize":
            shortcut = combination or self.editor_fontsize
            self.editor_fontsizeShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        elif button_variable == "editor_fontfamily":
            shortcut = combination or self.editor_fontfamily
            self.editor_fontfamilyShortcut_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        #elif button_variable == "remove_cloze":
        #    shortcut = combination or self.remove_cloze
        #    self.remove_cloze_button.setText("לחץ כאן לשינוי מקש קיצור (קיצור נוכחי: {})".format(shortcut))
        else:
            return

        if combination:
            if button_variable == "info_shortcut":
                self.info_shortcut = combination
            elif button_variable == "skip_shortcut":
                self.skip_shortcut = combination
            elif button_variable == "undo_shortcut":
                self.undo_shortcut = combination
            elif button_variable == " editor_add_card_close_window":
                self.editor_add_card_close_window = combination
            elif button_variable == "editor_add_media":
                self.editor_add_media = combination
            elif button_variable == "editor_bold":
                self.editor_bold = combination
            elif button_variable == "editor_card_layout":
                self.editor_card_layout = combination
            elif button_variable == "editor_change_col":
                self.editor_change_col = combination
            elif button_variable == "editor_change_deck":
                self.editor_change_deck = combination
            elif button_variable == "editor_change_note_type":
                self.editor_change_note_type = combination
            elif button_variable == "editor_cloze":
                self.editor_cloze = combination
            elif button_variable == "clozer":
                self.clozer = combination
            elif button_variable == "clozus":
                self.clozus = combination
            elif button_variable == "clozenoincrement":
                self.clozenoincrement = combination
            elif button_variable == "editor_confirm_add_card":
                self.editor_confirm_add_card = combination
            elif button_variable == "editor_focus_tags":
                self.editor_focus_tags = combination
            elif button_variable == "editor_foreground":
                self.editor_foreground = combination
            elif button_variable == "editor_italic":
                self.editor_italic = combination
            elif button_variable == "editor_record_sound":
                self.editor_record_sound = combination
            elif button_variable == "editor_remove_format":
                self.editor_remove_format = combination
            elif button_variable == "editor_subscript":
                self.editor_subscript = combination
            elif button_variable == "editor_superscript":
                self.editor_superscript = combination
            elif button_variable == "editor_toggle_sticky_all":
                self.editor_toggle_sticky_all = combination
            elif button_variable == "editor_toggle_sticky_current":
                self.editor_toggle_sticky_current = combination
            elif button_variable == "editor_underline":
                self.editor_underline = combination
            elif button_variable == "_add":
                self._add = combination
            elif button_variable == "_browse":
                self._browse = combination
            elif button_variable == "_deckbrowser":
                self._deckbrowser = combination
            elif button_variable == "_stats":
                self._stats = combination
            elif button_variable == "_study":
                self._study = combination
            elif button_variable == "_sync":
                self._sync = combination
            elif button_variable == "toolbox__duplicates":
                self.toolbox__duplicates = combination
            elif button_variable == "toolbox_addons":
                self.toolbox_addons = combination
            elif button_variable == "toolbox_create_filtered_deck":
                self.toolbox_create_filtered_deck = combination
            elif button_variable == "toolbox_export":
                self.toolbox_export = combination
            elif button_variable == "toolbox_import":
                self.toolbox_import = combination
            elif button_variable == "toolbox_preferences":
                self.toolbox_preferences = combination
            elif button_variable == "toolbox_quit":
                self.toolbox_quit = combination
            #         elif button_variable == "toolbox_see_documentation":
            #             self.toolbox_see_documentation = combination
            elif button_variable == "toolbox_study":
                self.toolbox_study = combination
            elif button_variable == "toolbox_switch_profile":
                self.toolbox_switch_profile = combination
            elif button_variable == "toolbox_undo":
                self.toolbox_undo = combination
            elif button_variable == "reviewer_bury_card":
                self.reviewer_bury_card = combination
            elif button_variable == "reviewer_bury_note":
                self.reviewer_bury_note = combination
            elif button_variable == "reviewer_card_info":
                self.reviewer_card_info = combination
            elif button_variable == "reviewer_choice_1":
                self.reviewer_choice_1 = combination
            elif button_variable == "reviewer_choice_2":
                self.reviewer_choice_2 = combination
            elif button_variable == "reviewer_choice_3":
                self.reviewer_choice_3 = combination
            elif button_variable == "reviewer_choice_4":
                self.reviewer_choice_4 = combination
            elif button_variable == "reviewer_delete_note":
                self.reviewer_delete_note = combination
            elif button_variable == "reviewer_edit_current":
                self.reviewer_edit_current = combination
            elif button_variable == "reviewer_flip_card_1":
                self.reviewer_flip_card_1 = combination
            elif button_variable == "reviewer_flip_card_2":
                self.reviewer_flip_card_2 = combination
            elif button_variable == "reviewer_flip_card_3":
                self.reviewer_flip_card_3 = combination
            elif button_variable == "reviewer_mark_card":
                self.reviewer_mark_card = combination
            elif button_variable == "reviewer_more_options":
                self.reviewer_more_options = combination
            elif button_variable == "reviewer_options_menu":
                self.reviewer_options_menu = combination
            elif button_variable == "reviewer_pause_audio":
                self.reviewer_pause_audio = combination
            elif button_variable == "reviewer_play_recorded_voice":
                self.reviewer_play_recorded_voice = combination
            elif button_variable == "reviewer_previous_card_info":
                self.reviewer_previous_card_info = combination
            elif button_variable == "reviewer_record_voice":
                self.reviewer_record_voice = combination
            elif button_variable == "reviewer_replay_audio_1":
                self.reviewer_replay_audio_1 = combination
            elif button_variable == "reviewer_replay_audio_2":
                self.reviewer_replay_audio_2 = combination
            elif button_variable == "reviewer_seek_backward":
                self.reviewer_seek_backward = combination
            elif button_variable == "reviewer_seek_forward":
                self.reviewer_seek_forward = combination
            elif button_variable == "reviewer_set_due_date":
                self.reviewer_set_due_date = combination
            elif button_variable == "reviewer_set_flag_0":
                self.reviewer_set_flag_0 = combination
            elif button_variable == "reviewer_set_flag_2":
                self.reviewer_set_flag_2 = combination
            elif button_variable == "reviewer_set_flag_1":
                self.reviewer_set_flag_1 = combination
            elif button_variable == "reviewer_set_flag_4":
                self.reviewer_set_flag_4 = combination
            elif button_variable == "reviewer_set_flag_3":
                self.reviewer_set_flag_3 = combination
            elif button_variable == "reviewer_suspend_card":
                self.reviewer_suspend_card = combination
            elif button_variable == "reviewer_suspend_note":
                self.reviewer_suspend_note = combination
            elif button_variable == "window_browser_add_note":
                self.window_browser_add_note = combination
            elif button_variable == "window_browser_add_tag":
                self.window_browser_add_tag = combination
            elif button_variable == "window_browser_change_deck":
                self.window_browser_change_deck = combination
            elif button_variable == "window_browser_change_note_type":
                self.window_browser_change_note_type = combination
            elif button_variable == "window_browser_clear_unused_tags":
                self.window_browser_clear_unused_tags = combination
            elif button_variable == "window_browser_close":
                self.window_browser_close = combination
            elif button_variable == "window_browser_delete":
                self.window_browser_delete = combination
            elif button_variable == "window_browser_filter":
                self.window_browser_filter = combination
            elif button_variable == "window_browser_find":
                self.window_browser_find = combination
            elif button_variable == "window_browser_find_and_replace":
                self.window_browser_find_and_replace = combination
            elif button_variable == "window_browser_find_duplicates":
                self.window_browser_find_duplicates = combination
            elif button_variable == "window_browser_first_card":
                self.window_browser_first_card = combination
            elif button_variable == "window_browser_flag_blue":
                self.window_browser_flag_blue = combination
            elif button_variable == "window_browser_flag_green":
                self.window_browser_flag_green = combination
            elif button_variable == "window_browser_flag_orange":
                self.window_browser_flag_orange = combination
            elif button_variable == "window_browser_flag_red":
                self.window_browser_flag_red = combination
            elif button_variable == "window_browser_goto_card_list":
                self.window_browser_goto_card_list = combination
            elif button_variable == "window_browser_goto_next_note":
                self.window_browser_goto_next_note = combination
            elif button_variable == "window_browser_goto_note":
                self.window_browser_goto_note = combination
            elif button_variable == "window_browser_goto_previous_note":
                self.window_browser_goto_previous_note = combination
            elif button_variable == "window_browser_goto_sidebar":
                self.window_browser_goto_sidebar = combination
            #       elif button_variable == "window_browser_guide":
            #           self.window_browser_guide = combination
            elif button_variable == "window_browser_info":
                self.window_browser_info = combination
            elif button_variable == "window_browser_invert_selection":
                self.window_browser_invert_selection = combination
            elif button_variable == "window_browser_last_card":
                self.window_browser_last_card = combination
            elif button_variable == "window_browser_manage_note_types":
                self.window_browser_manage_note_types = combination
            elif button_variable == "window_browser_preview":
                self.window_browser_preview = combination
            elif button_variable == "window_browser_remove_current_filter":
                self.window_browser_remove_current_filter = combination
            elif button_variable == "window_browser_remove_tag":
                self.window_browser_remove_tag = combination
            elif button_variable == "window_browser_reposition":
                self.window_browser_reposition = combination
            elif button_variable == "window_browser_reschedule":
                self.window_browser_reschedule = combination
            elif button_variable == "window_browser_save_current_filter":
                self.window_browser_save_current_filter = combination
            elif button_variable == "window_browser_select_all":
                self.window_browser_select_all = combination
            elif button_variable == "window_browser_select_notes":
                self.window_browser_select_notes = combination
            elif button_variable == "window_browser_sidebar_search":
                self.window_browser_sidebar_search = combination
            elif button_variable == "window_browser_sidebar_select":
                self.window_browser_sidebar_select = combination
            elif button_variable == "window_browser_suspend":
                self.window_browser_suspend = combination
            elif button_variable == "window_browser_toggle_mark":
                self.window_browser_toggle_mark = combination
            elif button_variable == "window_browser_undo":
                self.window_browser_undo = combination
            elif button_variable == "Ω_enable_conflict_warning":
                self.Ω_enable_conflict_warning = combination
            elif button_variable == "Ω_enable_editor":
                self.Ω_enable_editor = combination
            elif button_variable == "Ω_enable_m_toolbox":
                self.Ω_enable_m_toolbox = combination
            elif button_variable == "Ω_enable_main":
                self.Ω_enable_main = combination
            elif button_variable == "Ω_enable_reviewer":
                self.Ω_enable_reviewer = combination
            elif button_variable == "Ω_enable_window_browser":
                self.Ω_enable_window_browser = combination
            elif button_variable == "color1_shortcut":
                self.color1_shortcut = combination
            elif button_variable == "color2_shortcut":
                self.color2_shortcut = combination
            elif button_variable == "color3_shortcut":
                self.color3_shortcut = combination
            elif button_variable == "color4_shortcut":
                self.color4_shortcut = combination
            elif button_variable == "color5_shortcut":
                self.color5_shortcut = combination
            elif button_variable == "color6_shortcut":
                self.color6_shortcut = combination
                ###################33333333333333333333333
            elif button_variable == "Button_Skip_Button":
                self.Button_Skip_Button = combination
            elif button_variable == "Button_Info_Button":
                self.Button_Info_Button = combination
            elif button_variable == "Button_Undo_Button":
                self.Button_Undo_Button = combination
                ############################################
            elif button_variable == "Button_Defer_Button":
                self.Button_Defer_Button = combination
                ################################
            elif button_variable == "qforec1":
                self.qforec1 = combination
            elif button_variable == "qforec2":
                self.qforec2 = combination
            elif button_variable == "qforec3":
                self.qforec3 = combination
            elif button_variable == "qforec4":
                self.qforec4 = combination
            elif button_variable == "qforec5":
                self.qforec5 = combination
            elif button_variable == "qforec6":
                self.qforec6 = combination
            elif button_variable == "Qccolor1":
                self.Qccolor1 = combination
            elif button_variable == "Qccolor2":
                self.Qccolor2 = combination
            elif button_variable == "Qccolor3":
                self.Qccolor3 = combination
            elif button_variable == "Qccolor4":
                self.Qccolor4 = combination
            elif button_variable == "Qccolor5":
                self.Qccolor5 = combination
            elif button_variable == "Qccolor6":
                self.Qccolor6 = combination
            elif button_variable == "Qbold":
                self.Qbold = combination
            elif button_variable == "Qindent":
                self.Qindent = combination
            elif button_variable == "QjustifyCenter":
                self.QjustifyCenter = combination
            elif button_variable == "QjustifyFull":
                self.QjustifyFull = combination
            elif button_variable == "QjustifyLeft":
                self.QjustifyLeft = combination
            elif button_variable == "QjustifyRight":
                self.QjustifyRight = combination
            elif button_variable == "QinsertOrderedList":
                self.QinsertOrderedList = combination
            elif button_variable == "Qoutdent":
                self.Qoutdent = combination
            elif button_variable == "QremoveFormat":
                self.QremoveFormat = combination
            elif button_variable == "QstrikeThrough":
                self.QstrikeThrough = combination
            elif button_variable == "Qsubscript":
                self.Qsubscript = combination
            elif button_variable == "Qsuperscript":
                self.Qsuperscript = combination
            elif button_variable == "QinsertUnorderedList":
                self.QinsertUnorderedList = combination
            elif button_variable == "create_deck":
                self.create_deck = combination
            elif button_variable == "hide_ans":
                self.hide_ans = combination
            elif button_variable == "resched_addon":
                self.resched_addon = combination
            elif button_variable == "show_skipped":
                self.show_skipped = combination
            elif button_variable == "deck_rename":
                self.deck_rename = combination
            elif button_variable == "deck_options":
                self.deck_options = combination
            elif button_variable == "deck_export":
                self.deck_export = combination
            elif button_variable == "deck_delete":
                self.deck_delete = combination
            elif button_variable == "deck_create_sub_deck":
                self.deck_create_sub_deck = combination
            elif button_variable == "deck_move":
                self.deck_move = combination
            elif button_variable == "deck_overview":
                self.deck_overview = combination
            elif button_variable == "deck_unbury":
                self.deck_unbury = combination
            elif button_variable == "deck_filter":
                self.deck_filter = combination
            elif button_variable == "deck_custom":
                self.deck_custom = combination
            elif button_variable == "deck_rebuild_f_deck":
                self.deck_rebuild_f_deck = combination
            elif button_variable == "deck_empty":
                self.deck_empty = combination
            elif button_variable == "remove_cloze":
                self.remove_cloze = combination
            elif button_variable == "browser_refresh":
                self.browser_refresh = combination
            elif button_variable == "review_fontsize":
                self.review_fontsize = combination
            elif button_variable == "review_fontfamily":
                self.review_fontfamily = combination
            elif button_variable == "editor_fontsize":
                self.editor_fontsize = combination
            elif button_variable == "editor_fontfamily":
                self.editor_fontfamily = combination
            else:
                return

    def showGetShortcut(self, button_variable):
        getShortcut = GetShortcut(self, button_variable)
        getShortcut.exec()


def open_settings():
    settings = SettingsMenu()
    settings.exec()


def setupMenu():
    settings = QAction('הגדרת מקשי קיצור', mw)
    addon_path = dirname(__file__)
    images = join(addon_path, 'images')
    mw.form.menuCol.addAction(settings)
    mw.form.menuCol.addSeparator()
    settings.triggered.connect(open_settings)
    settings.setShortcut(QKeySequence('Shift+A'))
    filename = str(pathlib.Path(__file__).parent.resolve())
    icon = QIcon(images + "/icon.png")
    settings.setIcon(icon)


setupMenu()
mw.addonManager.setConfigAction(__name__, open_settings)

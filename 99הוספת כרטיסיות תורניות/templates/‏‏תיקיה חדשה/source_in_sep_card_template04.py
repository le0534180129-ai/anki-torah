

from __future__ import (absolute_import, division,
                        print_function, unicode_literals)

from anki.consts import MODEL_STD

from aqt import mw

card1_front = """ 
<div style='font-family: livorna; font-size: 20px; font-weight: bold;text-align:center  '>
שאלה
</div>
<table style= " width: 100%; " border="0" 
 cellpadding="10" cellspacing="10">
  <tbody >
    <tr>
      <td class = "colors" style="; border-radius: 5px; ">
	  <span style=" font-weight: bold;  ">{{edit:מסכת ודף}}</span>
{{edit:שאלה}}
<div style='font-family: livorna ; font-size: 20px; color: blue;'>{{edit:hint:רמז}}</div>

</td>

    </tr>
  </tbody>
</table> """

card1_back = """
{{FrontSide}}
<hr id=answer>
<div style='font-family: livorna ;  font-family: livorna; font-size: 20px; font-weight: bold;text-align:center '>
תשובה
</div>
  </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">{{edit:תשובה}}</td>
    </tr>
  </tbody>
</table> 
"""

card2_front = """ 
<div style='font-family: livorna; font-size: 20px; font-weight: bold;text-align:center  '>
היכן כתוב:
</div>
<table style= " width: 100%; " border="0" 
 cellpadding="10" cellspacing="10">
  <tbody >
    <tr>
      <td class = "colors" style="; border-radius: 5px; ">
	  <span style=" font-weight: bold;  ">{{edit:שאלה}}</span>
{{edit:תשובה}}
<div style='font-family: livorna ; font-size: 20px; color: blue;'>{{edit:hint:רמז}}</div>

</td>

    </tr>
  </tbody>
</table>  """

card2_back = """
{{FrontSide}}
<hr id=answer>
<div style='font-family: livorna ;  font-family: livorna; font-size: 20px; font-weight: bold;text-align:center '>
תשובה
</div>
  </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">{{edit:מסכת ודף}}</td>
    </tr>
  </tbody>
</table> 
"""

card_css  = """ 
.card {
 font-family: livorna;
 font-size: 18pt;
 text-align: center;
  background-color:lightgray;
text-align: justify;
direction: rtl; 
unicode-bidi: embed;
}
.colors{
 color: black;
 background-color:lightyellow;
}
.nightMode .colors{
 color: white;
 background-color:gray;
}
"""

source_in_sep_card_model = "04 שאלה רגילה עם מבחן על המקור בכרטיס נפרד (שני כרטיסים – אחד לשאלה ואחד למקור)"
source_in_sep_card_cards = {"card1":
     {
     "card_name": "מבחן שאלה ותשובה",
     "card_front": card1_front,
     "card_back": card1_back,
     "card_css": card_css
    },"card2":
     {
     "card_name": "כרטיס2",
     "card_front": card2_front,
     "card_back": card2_back,
     "card_css": card_css
    }
}
source_in_sep_card_fields = {
    "שאלה": "שאלה",
    "תשובה": "תשובה",
    "מסכת ודף": "מסכת ודף",
    "רמז": "רמז"
}
O16gbn_type = {
    "type": 0,
}

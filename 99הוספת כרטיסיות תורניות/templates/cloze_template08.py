

from __future__ import (absolute_import, division,
                        print_function, unicode_literals)

from anki.consts import MODEL_STD

from aqt import mw

card1_front = """

<table style= " width: 100%; " border="0" 
 cellpadding="10" cellspacing="10">
  <tbody >
    <tr>
      <td class = "colors" style="; border-radius: 5px; ">
      <span style=" font-weight: bold;  ">{{edit:מקור}}</span>
{{edit:cloze:טקסט}}

<div style='font-family: livorna ; font-size: 20px; color: blue;'>{{edit:hint:רמז}}</div>

</td>

    </tr>
  </tbody>
</table>
"""

card1_back = """
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
       <span style=" font-weight: bold;">{{edit:מקור}}</span>
        {{edit:cloze:טקסט}}
        <div style='font-family: livorna ; font-size: 20px; color: blue;'>{{edit:hint:רמז}}</div>
        {{edit:הוספות}}</td>
    </tr>
  </tbody>
</table>


"""


card1_css = """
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
.cloze {
 font-weight: bold;
 color: blue;
}
.nightMode .cloze {
 color: lightblue;
}

"""

cloze_model = "08 השלם את החסר – חלק מהתוכן מוסתר (מספר הכרטיסים תלוי במספר ההסתרות – יש אפשרות להסתרה אחת או יותר באותה שאלה או להסתרות בכרטיסים נפרדים)"
cloze_cards = {"card1":
     {
     "card_name": "השלם את החסר",
     "card_front": card1_front,
     "card_back": card1_back,
     "card_css": card1_css
    }
}
cloze_fields = {
    "טקסט": "טקסט",
    "הוספות": "הוספות",
    "מקור": "מקור",
    "רמז": "רמז"
}
cloze_type = {
    "type": 1,
}


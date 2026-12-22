
from __future__ import (absolute_import, division,
                        print_function, unicode_literals)

from anki.consts import MODEL_STD

from aqt import mw

card1_front = """ 
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
מה הם נושאי הדף ב:{{edit:מסכת ודף}}
<div style='font-family: Arial; font-size: 20px;'>{{edit:hint:רמז}}</div>
</td>
    </tr>

  </tbody>
</table>


</div>



"""

card1_back = """
{{FrontSide}}
<hr id=answer>
<div style='font-family: livorna ;  font-family: livorna; font-size: 20px; font-weight: bold;text-align:center '>
תשובה
</div>
<div style='font-family: david; font-size: 20px; font-weight: bold; '>

עמוד א
</div>
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">{{edit:נושאי הדף בעמוד א'}}</td>
    </tr>

  </tbody>
</table>

<div style='font-family: david; font-size: 20px; font-weight: bold; '>

עמוד ב
</div>
  </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
      <td class = "colors" style="; border-radius: 5px; ">{{edit:נושאי הדף בעמוד ב'}}</td>
    </tr>

  </tbody>
</table>

"""

card2_front = """ 
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
באיזה מסכת ודף מופיעים הנושאים הבאים?{{edit:נושאי הדף בעמוד א'}}
<div style='font-family: Arial; font-size: 20px;'>{{edit:hint:רמז}}</div>
</td>
    </tr>

  </tbody>
</table>


</div>
"""

card2_back = """
{{FrontSide}}
<hr id=answer>
<div style='font-family: livorna ;  font-family: livorna; font-size: 20px; font-weight: bold;text-align:center '>
תשובה
</div>
</div>
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
{{edit:מסכת ודף}}</td>
    </tr>

  </tbody>
</table>"""
card3_front = """ 
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
באיזה מסכת ודף מופיעים הנושאים הבאים?{{edit:נושאי הדף בעמוד ב'}}
<div style='font-family: Arial; font-size: 20px;'>{{edit:hint:רמז}}</div>
</td>
    </tr>

  </tbody>
</table>

</div>
"""

card3_back = """
{{FrontSide}}
<hr id=answer>
<div style='font-family: livorna ;  font-family: livorna; font-size: 20px; font-weight: bold;text-align:center '>
תשובה
</div>
</div>
 </tbody>
<table style=" width: 100%;" border="0"
 cellpadding="10" cellspacing="10">
  <tbody>
    <tr>
     <td class = "colors" style="; border-radius: 5px; ">
{{edit:מסכת ודף}}</td>
    </tr>

  </tbody>
</table>"""

card_css = """ 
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

gm_subject_and_source_model = "07 מבחן על נושאים ומקורות בגמ' (שלושה כרטיסים- היכן כתוב לעמוד א, היכן כתוב לעמוד ב' ומה כתוב בדף מסוים)"
gm_subject_and_source_cards = {"card1":
     {
     "card_name": "כרטיס1",
     "card_front": card1_front,
     "card_back": card1_back,
     "card_css": card_css
    },"card2":
     {
     "card_name": "כרטיס2",
     "card_front": card2_front,
     "card_back": card2_back,
     "card_css": card_css
    },"card3":
     {
     "card_name": "כרטיס3",
     "card_front": card3_front,
     "card_back": card3_back,
     "card_css": card_css
    }
}
gm_subject_and_source_fields = {
    "שאלה": "מסכת ודף",
    "תשובה": "נושאי הדף בעמוד א'",
    "מקור": "נושאי הדף בעמוד ב'",
    "רמז": "רמז"
}
gm_subject_and_source_type = {
    "type": 0,
}


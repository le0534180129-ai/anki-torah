// 2021 - Matthias Metelka @kleinerpirat

var Hider = {
  hide: (config) => {
    setTimeout(() => {
      const editor = require("anki/NoteEditor");
      editor.lifecycle.onMount(async () => {
        config.ids.forEach((id) => {
          let element = document.getElementById(id);
          if (element) element.setAttribute("hidden", "");
        });
        config.classes.forEach((className) => {
          for (let element of document.getElementsByClassName(className))
            element.setAttribute("hidden", "");
        });
        config.selectors.forEach((selector) => {
          for (let element of document.querySelectorAll(selector))
            element.setAttribute("hidden", "");
        });
      });
      // הסתרת כפתור המתמטיקה
      let options = document.getElementById("options");
      options.setAttribute("hidden", "");
      let cards = document.querySelector(
        "#notetype > div > div > div:nth-child(2) > button"
      );
      cards.setAttribute("hidden", "");
      let element = document.getElementById("template");
      let buttons = element.getElementsByClassName(
        "button-group-item svelte-1wfg5gy"
      );
      get_last = buttons[2];
      get_last.setAttribute("hidden", "");
      // עיגול לימין של הכפתור מיקרופון
      mic = buttons[1];
      mic.setAttribute(
        "style",
        "--border-left-radius: 0; --border-right-radius: 5px;"
      );
    
      // // עיגול לימין של הכפתור שדות
      let notetypeelement = document.querySelector(
        "#notetype > div > div > div:nth-child(3) > button"
      );
      if (!notetypeelement) {
        fields = document.querySelector(
          "#notetype > div > div > div:nth-child(1) > button"
        );
        fields.setAttribute(
          "style",
          "--border-left-radius: 5px; --border-right-radius: 5px;"
        );
      }

    }, 100);
  },
  
  hide_buttons: () => {
    setTimeout(() => {
      // הסתרת כפתור הקוד
      let codebtns = document.querySelectorAll(
        "span.field-state.justify-content-end.svelte-3wk0fa > span.plain-text-badge.svelte-v0lbrj.visible"
      );

      for (let index = 0; index < codebtns.length; index++) {
        const element = codebtns[index];
        element.setAttribute("hidden", "");
      }
      // const boxes = document.querySelectorAll(".plain-text-badge");
      //  for (const element of boxes) {
      // boxes[0].setAttribute("hidden", "");
      //  }
      // // הסתרת כפתור HTML
      let html_switch = document.querySelectorAll(
        ".field-state.svelte-3wk0fa>*:first-child"
      );
      for (let element of html_switch) {
        element.setAttribute("hidden", "");
      }
    }, 100);
  },
};

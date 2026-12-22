function removeEmptyTagsRecursively($el) {
  if ($el.children().length) {
    $el.children().each(function (i, val) {
      removeEmptyTagsRecursively($(val));
    });

    $el.children(":empty").remove();
  }
}

function split_parent(range, parent_size) {
  var content = range.extractContents();
  // console.log(range);
  var span = document.createElement("SPAN");
  span.setAttribute("style", "font-size:" + parent_size + " !important;");
  span.appendChild(content);
  // try {
  //   // span.outerHTML = span.innerHTML;
  //   console.error(span.innerHTML.length);
  //   console.log(span.innerHTML);
  // } catch (error) {
  //   console.error(error)
  //   console.error(span.firstChild.innerHTML.length);
  //   console.log(span.firstChild.innerHTML);
  // }
  if (span.firstChild.innerHTML.length === 0) {
    console.log(0);
  } else {
    range.insertNode(span);
    $(span.firstChild).unwrap();
  }
  range.collapse(true);
}

function check_parent(element) {
  var parent_element = element.parentElement;
  if (parent_element === null) {
    return;
  } else if (parent_element.getAttribute("class") == "svelte-18uwveo") {
    parent_element = element.getRootNode();
  }
  if (parent_element.children[0] == "") {
    alert("dsfgh");
    span.style.setProperty("font-size", "unset", "important");
    return;
  }
  // לכאורה מכוסה בבדיקה הקודמת
  var element_text = element.innerText;
  var parent_element_text = parent_element.innerText;
  var parent_size = "";
  // הסרת המאפיין גודל כתב כאשר האב והצאצא זהים ורק גודל הכתב שונה
  // if (parent_element.style.fontSize != "") {
  try {
    parent_size = parent_element.style.fontSize;
    if (parent_element_text != element_text) {
      const range1 = new Range();
      range1.setStartBefore(parent_element);
      range1.setEndBefore(element);
        console.log(1);
        split_parent(range1, parent_size);
        const range2 = new Range();
        range2.setStartAfter(element);
        range2.setEndAfter(parent_element);
        console.log(2);
      split_parent(range2, parent_size);
      $(element).unwrap();
    }
  } catch (error) {
    console.error(error)
    return
  }
  // removeEmptyTagsRecursively(
  //   $(parent_element.getRootNode()).find("anki-editable")
  // );
  // } else if (parent_element_text === element_text) {
  //   parent_element.style.fontSize = "";
  // }
  try {
    parent_element.outerHTML = parent_element.innerHTML;
  } catch (error) {
    console.error(error);
  }
}

function fontsi(selection, style, arg) {
  var sel, range;
  if (!selection) return;
  if (style === "font-size") arg += "pt";
  try {
    var range = selection.getRangeAt(0);
  } catch (e) {
    return;
  }
  var content = range.extractContents();
  var span = document.createElement("SPAN");
  // span.setAttribute("style", " style: " + arg + "!important;");
  span.appendChild(content);
  var htmlContent = span.innerHTML;
  //htmlContent = htmlContent.replace(/<\/?span[^>]*>/g, "");
  if (style === "font-family") {
    htmlContent = htmlContent.replace(/font-family:[^;]+/g, "");
  } else if (style === "font-size") {
    htmlContent = htmlContent.replace(/font-size:[^;]+/g, "");
    htmlContent = htmlContent.replace('<span style=";">', "");
    htmlContent = htmlContent.replace("; ;", ";");
  }
  htmlContent = htmlContent
    .replace(/<font/g, "<span")
    .replace(/<\/font>/g, "</span>");
  htmlContent = htmlContent.replace('<span style=";">', "");
  if (span.innerHTML.toString() == "") htmlContent = htmlContent + " ";

  var cursorPosition = htmlContent.length;
  span.innerHTML = htmlContent;
  range.insertNode(span);
  if (
    style == "font-size" &&
    span.parentElement.getAttribute("class") != "svelte-18uwveo"
  ) {
    var parent_element_style = span.parentElement.style.cssText.replace(
      /font-size:[^;]+/g,
      ""
    );
    span.style.cssText += parent_element_style;
  }
  span.style.setProperty(style, arg, "important");

  sel = selection;
  range = sel.getRangeAt(0);
  range.collapse(true);
  var lastChildElement = span.childNodes.length - 1;
  if (cursorPosition == 1) {
    range.setStart(span.childNodes[0], 1);
  } else {
    range.setEndAfter(span);
  }
  sel.removeAllRanges();
  sel.addRange(range);

  if (style == "font-size") {
     check_parent(span);
  } else {
    console.log("parent");
  }
  // var spans = span.parentElement.getElementsByTagName("span");
  // for (let index = 0; index < spans.length; index++) {
  //   const element = spans[index];
  //   if (element.children[0] == "") {
  //     element.outerHTML = element.innerHTML;
  //   }
  // }
}

// buttons upadte

function gText(e) {
  try {
    var sel =
      document.activeElement.shadowRoot.getSelection().baseNode.parentElement;
    // if (typeof(sel) == Element){
    var sz = getComputedStyle(sel).getPropertyValue("font-size");
    currentsize = Math.round(sz.slice(0, -2) * 72) / 96;
    if (currentsize != "") {
      document.getElementById("size").textContent = currentsize;
    } else {
      document.getElementById("size").textContent = "גודל כתב";
    }
    var fnt = getComputedStyle(sel).getPropertyValue("font-family");
    if (fnt != "") {
      fnbtn = document.getElementById("font");
      fnbtn.textContent = fnt.slice(1, -1) + " אבגד ";
      fnbtn.style.fontFamily = fnt;
    } else {
      document.getElementById("font").textContent = "גופן";
    }
    // }
  } catch (e) {
    a = "";
  }
}

document.onmouseup = gText;
document.onmousedown = gText;
document.onkeyup = gText;

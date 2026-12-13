// The copy button on each code block: copies the commands, without the comments.
(function () {
  document.querySelectorAll(".code").forEach(function (block) {
    var button = block.querySelector(".copy");
    var pre = block.querySelector("pre");
    if (!button || !pre || !navigator.clipboard) {
      if (button) button.hidden = true;
      return;
    }
    button.addEventListener("click", function () {
      var text = Array.prototype.map
        .call(pre.querySelectorAll("code"), function (line) {
          var clone = line.cloneNode(true);
          clone.querySelectorAll(".c").forEach(function (c) { c.remove(); });
          return clone.textContent.replace(/\s+$/, "");
        })
        .filter(function (line) { return line.length > 0; })
        .join("\n");
      navigator.clipboard.writeText(text).then(function () {
        button.textContent = "Copied";
        setTimeout(function () { button.textContent = "Copy"; }, 1500);
      });
    });
  });
})();

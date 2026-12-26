/* "Get it" copies one line for your AI. From a phone, the same button sends the page to your computer, because a skill is
   added there. The front page and every skill's own page use this. Nothing is sent anywhere else. */
(function () {
  "use strict";
  var phone = matchMedia("(hover: none) and (pointer: coarse)").matches;
  var home = function () { return (document.getElementById("rar-nav").dataset.root || ""); };
  // Until Easy Mode works without WSL (its proof on a clean Windows machine), nobody has to find that out after pasting.
  var start = function () { return ' <a href="' + home() + 'install.html">None of these yet? Start here.</a>' + (/Windows/.test(navigator.userAgent) ? " On Windows this needs WSL, which is Linux inside Windows. <a href=\"https://learn.microsoft.com/windows/wsl/install\">Get WSL</a>." : ""); };
  function esc(s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; }
  if (phone) document.querySelectorAll("button.get[data-copy]").forEach(function (b) { b.removeAttribute("data-copy"); b.dataset.send = ""; b.textContent = "Send this to my computer"; });
  document.addEventListener("click", async function (e) {
    var send = e.target.closest("[data-send]"), copy = e.target.closest("[data-copy]"), button = send || copy, ok = true;
    if (!button) return;
    var done = button.closest(".found").querySelector(".done"), text = copy ? copy.dataset.copy : new URL(send.dataset.send || location.href, location.href).href;
    try { if (send && navigator.share) return await navigator.share({ title: document.title, url: text }); await navigator.clipboard.writeText(text); }
    catch (error) { if (error.name === "AbortError") return; ok = false; }
    done.innerHTML = esc(!ok ? "Your browser did not let me copy. Copy these words yourself:" : send ? "Link copied. Open it on your computer." : button.dataset.after) + (copy && "start" in button.dataset ? start() : "") + '<br><span class="words">' + esc(text) + "</span>";
    done.scrollIntoView({ block: "nearest" });
  });
  // A file opens in the page. A link to a .py would only drop it into the downloads folder.
  document.querySelectorAll("details.file").forEach(function (d) {
    d.addEventListener("toggle", function () {
      var pre = d.querySelector("pre[data-file]");
      if (!d.open || !pre) return;
      fetch(home() + pre.dataset.file).then(function (r) { if (!r.ok) throw r.status; return r.text(); }).then(function (t) { pre.textContent = t; pre.removeAttribute("data-file"); }).catch(function () {});
    });
  });
})();

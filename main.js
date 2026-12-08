// Mobile menu and enquiry forms. The site has no server: forms open
// WhatsApp or the visitor's email app with the message already written.
(function () {
  var PHONE = "27822993224";
  var EMAIL = "info@phologasecurity.co.za";

  var menu = document.querySelector(".menu");
  var nav = document.querySelector(".nav");
  function closeMenu() {
    nav.classList.remove("open");
    menu.setAttribute("aria-expanded", "false");
  }
  menu.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    menu.setAttribute("aria-expanded", String(open));
  });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) closeMenu(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  // Pre-select a service or course from a link such as contact.html?service=VIP+protection
  var params = new URLSearchParams(location.search);
  ["service", "grade"].forEach(function (key) {
    var value = params.get(key);
    var select = document.querySelector('select[data-param="' + key + '"]');
    if (value && select) select.value = value;
  });

  document.querySelectorAll("form[data-subject]").forEach(function (form) {
    var status = form.querySelector(".status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var via = e.submitter ? e.submitter.value : "whatsapp";
      var missing = [];
      var lines = [form.dataset.subject];
      form.querySelectorAll("input,select,textarea").forEach(function (el) {
        var value = el.value.trim();
        var bad = el.required && !value;
        el.setAttribute("aria-invalid", String(bad));
        if (bad) missing.push(el);
        if (value) lines.push(el.name + ": " + value);
      });
      if (missing.length) {
        status.className = "status error";
        status.textContent = "Please fill in: " + missing.map(function (el) { return el.name.toLowerCase(); }).join(", ") + ".";
        missing[0].focus();
        return;
      }
      var text = encodeURIComponent(lines.join("\n"));
      var url = via === "email"
        ? "mailto:" + EMAIL + "?subject=" + encodeURIComponent(form.dataset.subject) + "&body=" + text
        : "https://wa.me/" + PHONE + "?text=" + text;
      status.className = "status";
      status.textContent = via === "email"
        ? "Your email app should open with the message ready. Press send there."
        : "WhatsApp should open with the message ready. Press send there.";
      if (via === "email") location.href = url;
      else window.open(url, "_blank", "noopener");
    });
  });
})();

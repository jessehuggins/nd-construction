/* Estimate request form. Field names match the PunchBillPro public contract. */
(function () {
  "use strict";
  var cfg = window.ND_LEAD_FORM || {};
  var forms = document.querySelectorAll("form.estimate-form");
  if (!forms.length) return;

  function $(form, name) { return form.querySelector('[name="' + name + '"]'); }
  function val(form, name) {
    var el = $(form, name);
    return el ? String(el.value || "").trim() : "";
  }
  function setStatus(form, msg, kind) {
    var el = form.querySelector(".form-status");
    if (!el) return;
    el.hidden = !msg;
    el.textContent = msg || "";
    el.className = "form-status" + (kind ? " is-" + kind : "");
  }
  function hideFallback(form) {
    var box = form.querySelector(".form-fallback");
    if (box) box.hidden = true;
  }
  function mailtoHref(form) {
    var lines = [
      "Name: " + val(form, "name"),
      "Phone: " + val(form, "phone"),
      "Email: " + val(form, "email"),
      "Address: " + val(form, "address"),
      "ZIP: " + val(form, "zip"),
      "Service: " + val(form, "service_type"),
      "Timeline: " + val(form, "timeline"),
      "Budget: " + val(form, "budget"),
      "",
      val(form, "description")
    ];
    return "mailto:ndconstructionaz@gmail.com?subject=" +
      encodeURIComponent("Estimate request from " + (val(form, "name") || "website")) +
      "&body=" + encodeURIComponent(lines.join("\n"));
  }
  function smsHref(form) {
    var body = "Estimate request from " + val(form, "name") + ". " + val(form, "description");
    return "sms:+14805805168?&body=" + encodeURIComponent(body.slice(0, 300));
  }
  function showFallback(form, reason) {
    var box = form.querySelector(".form-fallback");
    setStatus(form, reason || "The estimate request was not confirmed.", "err");
    if (!box) return;
    box.hidden = false;
    var mail = box.querySelector("[data-fallback-mail]");
    var text = box.querySelector("[data-fallback-text]");
    if (mail) mail.setAttribute("href", mailtoHref(form));
    if (text) text.setAttribute("href", smsHref(form));
  }
  function digits(s) { return String(s || "").replace(/\D/g, ""); }
  function compressImage(file) {
    return new Promise(function (resolve) {
      if (!file || !/^image\//.test(file.type) || file.size < 350000) return resolve(file);
      var url = URL.createObjectURL(file);
      var img = new Image();
      img.onload = function () {
        var max = 1600, w = img.width, h = img.height;
        if (w > max || h > max) {
          var scale = Math.min(max / w, max / h);
          w = Math.round(w * scale); h = Math.round(h * scale);
        }
        var canvas = document.createElement("canvas");
        canvas.width = w; canvas.height = h;
        canvas.getContext("2d").drawImage(img, 0, 0, w, h);
        canvas.toBlob(function (blob) {
          URL.revokeObjectURL(url);
          if (!blob) return resolve(file);
          resolve(new File([blob], (file.name || "photo").replace(/\.\w+$/, "") + ".jpg", { type: "image/jpeg" }));
        }, "image/jpeg", 0.82);
      };
      img.onerror = function () { URL.revokeObjectURL(url); resolve(file); };
      img.src = url;
    });
  }
  function fillTracking(form) {
    var lead = window.ND_LEAD || {};
    ["lead_source", "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"].forEach(function (k) {
      var input = $(form, k);
      if (input) input.value = lead[k] || (k === "lead_source" ? "direct" : "");
    });
    var page = $(form, "page_url");
    if (page) page.value = location.href;
    var next = $(form, "_next");
    if (next) {
      var root = form.getAttribute("data-root") || "";
      next.value = new URL(root + (cfg.thanksPath || "request-estimate/thanks/"), location.href).href;
    }
    var urlField = $(form, "_url");
    if (urlField) urlField.value = location.href;
  }
  function validate(form) {
    var name = val(form, "name");
    var phone = val(form, "phone");
    var email = val(form, "email");
    var address = val(form, "address");
    var zip = val(form, "zip");
    var service = val(form, "service_type");
    var description = val(form, "description");
    if (!name) return "Please enter your name.";
    if (digits(phone).length < 10) return "Please enter a phone number with at least 10 digits.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return "Please enter a valid email address.";
    if (!address && !zip) return "Please enter a project address or ZIP code.";
    if (zip && !/^\d{5}(-\d{4})?$/.test(zip)) return "Please enter a 5-digit ZIP code.";
    if (!service) return "Please choose a service type.";
    if (description.length < 12) return "Please describe the project in a bit more detail.";
    return "";
  }
  async function filesFrom(form) {
    var input = form.querySelector('input[name="photos[]"]');
    var files = input && input.files ? Array.prototype.slice.call(input.files) : [];
    var max = cfg.maxPhotos || 8;
    if (files.length > max) throw new Error("Please attach no more than " + max + " photos.");
    var out = [];
    for (var i = 0; i < files.length; i++) out.push(await compressImage(files[i]));
    var total = out.reduce(function (n, f) { return n + f.size; }, 0);
    if (total > (cfg.maxTotalBytes || 9 * 1024 * 1024)) {
      throw new Error("Photos are too large together. Please attach fewer or smaller images, or text them to (480) 580-5168.");
    }
    return out;
  }
  function ajaxEndpoint() {
    var action = cfg.formsubmitAction || "";
    if (action.indexOf("/ajax/") !== -1) return action;
    return action.replace("https://gforms.org/", "https://gforms.org/ajax/");
  }
  function buildData(form, files, mode) {
    var fd = new FormData();
    ["name", "phone", "email", "address", "zip", "service_type", "description", "timeline", "budget",
      "lead_source", "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "page_url",
      "company_website"].forEach(function (k) {
      var el = $(form, k);
      if (el) fd.append(k, el.value || "");
    });
    files.forEach(function (file) { fd.append("photos[]", file, file.name); });
    if (mode === "email") {
      fd.append("_subject", "Estimate request from ndconstructionaz.com");
      fd.append("_template", "table");
      fd.append("_captcha", "false");
      fd.append("_honey", val(form, "company_website"));
      fd.append("_url", location.href);
    } else if (mode === "punchbillpro") {
      fd.append("form_key", cfg.formKey || "");
    }
    return fd;
  }
  function fetchWithTimeout(url, options, ms) {
    var ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
    var timer = null;
    var opts = options || {};
    if (ctrl) opts.signal = ctrl.signal;
    var timeout = new Promise(function (_, reject) {
      timer = setTimeout(function () {
        if (ctrl) ctrl.abort();
        reject(new Error("The request timed out before the form service confirmed it."));
      }, ms || 15000);
    });
    return Promise.race([fetch(url, opts), timeout]).finally(function () {
      if (timer) clearTimeout(timer);
    });
  }
  function confirmed(data) {
    return data && (data.success === true || data.success === "true");
  }
  async function postEmail(form, files) {
    var res = await fetchWithTimeout(ajaxEndpoint(), {
      method: "POST",
      body: buildData(form, files, "email"),
      headers: { Accept: "application/json" }
    }, cfg.submitTimeoutMs || 15000);
    var data = {};
    try { data = await res.json(); } catch (e) { data = {}; }
    if (!confirmed(data)) {
      var msg = data.message || "The form service did not confirm the estimate request.";
      if (/activat/i.test(msg)) {
        msg = "The form is waiting on a one-time activation click in the ND Construction inbox. This request was kept by the form service, but it is not in the inbox yet.";
      }
      throw new Error(msg);
    }
    return data;
  }
  async function postPunchbill(form, files) {
    if (!cfg.punchbillproEndpoint) throw new Error("PunchBillPro endpoint is not configured.");
    var res = await fetchWithTimeout(cfg.punchbillproEndpoint, {
      method: "POST",
      body: buildData(form, files, "punchbillpro")
    }, cfg.submitTimeoutMs || 15000);
    var data = {};
    try { data = await res.json(); } catch (e) { data = {}; }
    if (res.status !== 201) throw new Error(data.error || "PunchBillPro did not accept the request.");
    try { await postEmail(form, files); } catch (e) { /* email copy is fallback; lead already created */ }
    return data;
  }

  forms.forEach(function (form) {
    form.setAttribute("action", cfg.formsubmitAction || form.getAttribute("action"));
    form.setAttribute("method", "POST");
    form.setAttribute("enctype", "multipart/form-data");
    var started = Date.now();
    var wanted = new URLSearchParams(location.search).get("service");
    var serviceEl = $(form, "service_type");
    if (wanted && serviceEl) {
      var match = Array.prototype.some.call(serviceEl.options, function (o) { return o.value === wanted; });
      if (match) serviceEl.value = wanted;
    }
    fillTracking(form);
    var photoInput = form.querySelector('input[name="photos[]"]');
    var photoList = form.querySelector(".photo-list");
    if (photoInput && photoList) {
      photoInput.addEventListener("change", function () {
        var files = Array.prototype.slice.call(photoInput.files || []);
        photoList.textContent = files.length ? files.map(function (f) { return f.name; }).join(", ") : "No photos selected.";
      });
    }
    form.addEventListener("submit", async function (e) {
      e.preventDefault();
      fillTracking(form);
      hideFallback(form);
      var honey = $(form, "company_website");
      if (honey && honey.value) { setStatus(form, "", ""); return; }
      if (Date.now() - started < (cfg.minFillMs || 2500)) {
        setStatus(form, "Please take a moment to review the form, then send it again.", "err");
        return;
      }
      var err = validate(form);
      if (err) { setStatus(form, err, "err"); return; }
      var btn = form.querySelector('[type="submit"]');
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = "Sending…"; }
      setStatus(form, "Sending your request…", "");
      try {
        var files = await filesFrom(form);
        if (cfg.mode === "punchbillpro") await postPunchbill(form, files);
        else await postEmail(form, files);
        if (window.ND_MARK_CONVERSION) window.ND_MARK_CONVERSION({ mode: cfg.mode || "email", photos: files.length, confirmed: true });
        var thanks = $(form, "_next");
        location.href = thanks && thanks.value ? thanks.value : "request-estimate/thanks/";
      } catch (ex) {
        var raw = ex && ex.message ? ex.message : "";
        if (ex && (ex.name === "AbortError" || /abort/i.test(raw))) raw = "The request timed out before the form service confirmed it.";
        showFallback(form, (raw || "The estimate request was not confirmed.") + " Your details are still on this page.");
        if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || "Send estimate request"; }
      }
    });
  });
})();

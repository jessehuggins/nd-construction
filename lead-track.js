/* First-party lead-source capture. No cookies, no third-party analytics. */
(function () {
  "use strict";
  var KEY = "nd_lead_source_v1";
  function params() {
    var q = new URLSearchParams(location.search);
    return {
      utm_source: q.get("utm_source") || "",
      utm_medium: q.get("utm_medium") || "",
      utm_campaign: q.get("utm_campaign") || "",
      utm_term: q.get("utm_term") || "",
      utm_content: q.get("utm_content") || ""
    };
  }
  function inferSource(utm, ref) {
    if (utm.utm_source) return utm.utm_source;
    if (!ref) return "direct";
    try {
      var host = new URL(ref).hostname.replace(/^www\./, "");
      if (host === location.hostname) return "internal";
      if (/google\./.test(host)) return "google";
      if (/bing\./.test(host)) return "bing";
      if (/yelp\./.test(host)) return "yelp";
      if (/facebook\.|fb\./.test(host)) return "facebook";
      if (/instagram\./.test(host)) return "instagram";
      if (/nextdoor\./.test(host)) return "nextdoor";
      return host;
    } catch (e) {
      return "referral";
    }
  }
  function load() {
    try { return JSON.parse(sessionStorage.getItem(KEY) || "null"); } catch (e) { return null; }
  }
  function save(data) {
    try { sessionStorage.setItem(KEY, JSON.stringify(data)); } catch (e) {}
  }
  var existing = load();
  var utm = params();
  var incoming = utm.utm_source || utm.utm_medium || utm.utm_campaign;
  if (!existing || incoming) {
    var data = {
      lead_source: inferSource(utm, document.referrer),
      utm_source: utm.utm_source,
      utm_medium: utm.utm_medium,
      utm_campaign: utm.utm_campaign,
      utm_term: utm.utm_term,
      utm_content: utm.utm_content,
      landing_page: (existing && existing.landing_page) || location.href,
      referrer: document.referrer || "",
      captured_at: new Date().toISOString()
    };
    save(data);
    existing = data;
  }
  window.ND_LEAD = existing;
  window.ND_MARK_CONVERSION = function (detail) {
    var payload = {
      type: "estimate_form_submit",
      at: new Date().toISOString(),
      page_url: location.href,
      lead_source: (window.ND_LEAD && window.ND_LEAD.lead_source) || "direct",
      detail: detail || {}
    };
    try { sessionStorage.setItem("nd_conversion_v1", JSON.stringify(payload)); } catch (e) {}
    window.ND_LAST_CONVERSION = payload;
  };
})();

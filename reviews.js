/* Render verified reviews from reviews.json. No third-party widgets. */
(function () {
  "use strict";
  var mounts = document.querySelectorAll("[data-reviews]");
  if (!mounts.length) return;

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function stars(n) {
    var out = "";
    for (var i = 0; i < 5; i++) out += i < n ? "★" : "☆";
    return out;
  }
  function attribution(item) {
    var bits = [item.reviewer];
    if (item.city) bits.push(item.city);
    bits.push(item.dateDisplay);
    bits.push("on Yelp");
    return bits.join(", ");
  }
  function card(item) {
    return '<figure class="review-card">' +
      '<div class="review-stars" aria-label="' + item.stars + ' stars">' + stars(item.stars) + "</div>" +
      "<blockquote><p>" + esc(item.quote) + "</p></blockquote>" +
      "<figcaption><a href=\"" + esc(item.sourceUrl) + "\" rel=\"noopener\">" + esc(attribution(item)) + "</a></figcaption>" +
      "</figure>";
  }

  var src = mounts[0].getAttribute("data-src") || "reviews.json";
  fetch(src, { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (data) {
    mounts.forEach(function (mount) {
      var page = mount.getAttribute("data-reviews") || "home";
      var limit = parseInt(mount.getAttribute("data-limit") || "0", 10);
      var items = (data.items || []).filter(function (it) {
        return it.stars === 5 && (!it.featuredOn || it.featuredOn.indexOf(page) !== -1);
      });
      if (limit) items = items.slice(0, limit);
      var yelp = data.yelp || {};
      var summary = "";
      if (yelp.ratingReadLiveFromYelp && yelp.rating && yelp.reviewCount) {
        summary = '<p class="review-summary"><strong>' + esc(String(yelp.rating)) + " stars</strong> from " +
          esc(String(yelp.reviewCount)) + ' Yelp reviews. <a href="' + esc(yelp.url) + '" rel="noopener">Read all reviews on Yelp</a></p>';
      }
      var list = items.length
        ? '<div class="review-grid">' + items.map(card).join("") + "</div>"
        : '<p class="pending-note">Verified five-star reviews will appear here after they are confirmed from the source page.</p>';
      var pending = data.pendingOwnerReview
        ? '<aside class="owner-pending" hidden data-owner-pending="reviews"><p><strong>Owner note:</strong> ' +
          esc(data.pendingOwnerReview.reason) + "</p></aside>"
        : "";
      mount.innerHTML = summary + list +
        '<p class="btn-row" style="margin-top:24px"><a class="btn btn-outline" href="' + esc(yelp.url || "https://www.yelp.com/biz/nd-construction-mesa") +
        '" rel="noopener">Read all reviews on Yelp</a></p>' + pending;
    });
  }).catch(function () {
    mounts.forEach(function (mount) {
      mount.innerHTML = '<p>Read verified reviews on <a href="https://www.yelp.com/biz/nd-construction-mesa" rel="noopener">Yelp</a>.</p>';
    });
  });
})();

/* Décor minéral progressif — parallaxe des strates, reflets de cristal au pointeur, géode interactive.
   Zéro dépendance, zéro traceur, respecte prefers-reduced-motion. */
(function () {
  "use strict";

  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;
  var geodeBtn = document.querySelector(".geode-btn");
  var geodeToast = document.querySelector(".geode-toast");
  var toastTimer = null;

  function showToast(msg) {
    if (!geodeToast || !msg) return;
    geodeToast.textContent = msg;
    geodeToast.classList.add("is-shown");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      geodeToast.classList.remove("is-shown");
    }, 3400);
  }

  if (geodeBtn) {
    geodeBtn.addEventListener("click", function () {
      var open = geodeBtn.classList.toggle("est-ouverte");
      geodeBtn.setAttribute("aria-pressed", open ? "true" : "false");
      if (open) {
        geodeBtn.classList.remove("eclat-burst");
        void geodeBtn.offsetWidth;
        geodeBtn.classList.add("eclat-burst");
        showToast(geodeBtn.getAttribute("data-toast-open"));
      } else {
        showToast(geodeBtn.getAttribute("data-toast-close"));
      }
    });
  }

  if (reduce) return;

  /* Parallaxe légère au défilement + ouverture douce de la géode en bas de page */
  var scrollTick = false;
  var autoOpened = false;

  function updateScroll() {
    scrollTick = false;
    var y = window.scrollY || window.pageYOffset || 0;
    var maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    var ratio = Math.min(1, Math.max(0, y / maxScroll));
    root.style.setProperty("--scroll-y", y.toFixed(1) + "px");
    root.style.setProperty("--scroll-p", ratio.toFixed(4));

    if (geodeBtn && !autoOpened && ratio > 0.86) {
      autoOpened = true;
      geodeBtn.classList.add("est-ouverte");
      geodeBtn.setAttribute("aria-pressed", "true");
    }
  }

  window.addEventListener("scroll", function () {
    if (!scrollTick) {
      scrollTick = true;
      requestAnimationFrame(updateScroll);
    }
  }, { passive: true });
  updateScroll();

  /* Reflet cristallin suivant le pointeur sur les pierres et cartes */
  var hasFinePointer = window.matchMedia && window.matchMedia("(pointer: fine)").matches;
  if (!hasFinePointer) return;

  var pointerTick = false;
  var lastX = 0.5;
  var lastY = 0.5;

  window.addEventListener("pointermove", function (ev) {
    lastX = ev.clientX / Math.max(1, window.innerWidth);
    lastY = ev.clientY / Math.max(1, window.innerHeight);
    if (!pointerTick) {
      pointerTick = true;
      requestAnimationFrame(function () {
        pointerTick = false;
        root.style.setProperty("--px", ((lastX - 0.5) * 2).toFixed(3));
        root.style.setProperty("--py", ((lastY - 0.5) * 2).toFixed(3));
      });
    }
  }, { passive: true });

  var surfaces = document.querySelectorAll(".fiche, .gisement a, .bilan, .jalon-materiel, .principes > li, .route > li");
  for (var i = 0; i < surfaces.length; i++) {
    surfaces[i].addEventListener("pointermove", function (ev) {
      var rect = this.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      var mx = ((ev.clientX - rect.left) / rect.width) * 100;
      var my = ((ev.clientY - rect.top) / rect.height) * 100;
      this.style.setProperty("--mx", mx.toFixed(1) + "%");
      this.style.setProperty("--my", my.toFixed(1) + "%");
    }, { passive: true });
  }
})();

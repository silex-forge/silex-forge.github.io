// Rejoue l'étincelle quand on frappe le silex. Facultatif : sans JavaScript,
// l'étincelle jaillit une fois au chargement (classe « frappe » dans le HTML).
(function () {
  var bouton = document.querySelector(".silex-frappe");
  if (!bouton) return;
  bouton.addEventListener("click", function () {
    bouton.classList.remove("frappe");
    void bouton.offsetWidth; // relance les animations CSS
    bouton.classList.add("frappe");
  });
})();

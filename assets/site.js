// Infobulles des graphiques, mise en évidence des liens du schéma, fermeture du menu.
(() => {
  const bulle = document.createElement("div");
  bulle.className = "bulle";
  bulle.hidden = true;
  document.body.append(bulle);

  const montrer = (texte, x, y) => {
    bulle.textContent = texte;
    bulle.hidden = false;
    const { width, height } = bulle.getBoundingClientRect();
    bulle.style.left = Math.max(8, Math.min(x + 14, innerWidth - width - 8)) + "px";
    bulle.style.top = (y - height - 14 < 8 ? y + 18 : y - height - 14) + "px";
  };
  document.querySelectorAll("[data-tip]").forEach((el) => {
    el.addEventListener("pointermove", (e) => montrer(el.dataset.tip, e.clientX, e.clientY));
    el.addEventListener("pointerleave", () => { bulle.hidden = true; });
  });
  addEventListener("scroll", () => { bulle.hidden = true; }, { passive: true });

  document.querySelectorAll(".schema").forEach((fig) => {
    const eteindre = () => {
      fig.classList.remove("actif");
      fig.querySelectorAll(".vif").forEach((e) => e.classList.remove("vif"));
    };
    fig.querySelectorAll(".noeud").forEach((n) => {
      const allumer = () => {
        eteindre();
        const ids = new Set([n.dataset.id]);
        fig.querySelectorAll(".arc[data-de]").forEach((a) => {
          if (a.dataset.de === n.dataset.id || a.dataset.vers === n.dataset.id) {
            a.classList.add("vif");
            ids.add(a.dataset.de).add(a.dataset.vers);
          }
        });
        fig.querySelectorAll(".noeud").forEach((m) => m.classList.toggle("vif", ids.has(m.dataset.id)));
        fig.classList.add("actif");
      };
      n.addEventListener("pointerenter", allumer);
      n.addEventListener("focus", allumer);
      n.addEventListener("pointerleave", eteindre);
      n.addEventListener("blur", eteindre);
    });
  });

  const menu = document.querySelector(".themes details");
  document.addEventListener("click", (e) => { if (!menu.contains(e.target)) menu.open = false; });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
  });
})();

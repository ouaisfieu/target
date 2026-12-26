// Infobulles des graphiques, mise en évidence des liens du schéma, filtres du registre, recherche, fermeture du menu.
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

  // Registre des incidents : filtres par État, type et attribution, conservés dans l'adresse.
  const filtres = document.querySelector(".filtres");
  if (filtres) {
    const choix = { etat: document.getElementById("f-etat"), type: document.getElementById("f-type"), attribution: document.getElementById("f-attribution") };
    const lignes = [...document.querySelectorAll(".registre tbody tr")];
    const compte = document.getElementById("f-bilan");
    const filtrer = () => {
      const actifs = Object.entries(choix).filter(([, s]) => s.value);
      let n = 0;
      lignes.forEach((l) => {
        l.hidden = actifs.some(([k, s]) => l.dataset[k] !== s.value);
        n += !l.hidden;
      });
      compte.textContent = `${n} incident${n > 1 ? "s" : ""} sur ${lignes.length}`;
      const q = new URLSearchParams(actifs.map(([k, s]) => [k, s.value])).toString();
      history.replaceState(null, "", location.pathname + (q ? `?${q}` : "") + location.hash);
    };
    const demande = new URLSearchParams(location.search);
    Object.entries(choix).forEach(([k, s]) => {
      if ([...s.options].some((o) => o.value === demande.get(k))) s.value = demande.get(k);
      s.addEventListener("change", filtrer);
    });
    filtres.hidden = false;
    filtrer();
  }

  // Recherche interne : tous les mots doivent être présents, sans tenir compte des accents.
  const champ = document.getElementById("q");
  if (champ) {
    const plat = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\u2019']/g, " ").replace(/\u00a0/g, " ").toLowerCase();
    const bilan = document.getElementById("bilan");
    const liste = document.getElementById("resultats");
    let donnees;
    const charger = () => donnees ||= fetch("donnees/recherche.json").then((r) => {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then((d) => d.map((e) => ({ ...e, nt: plat(e.t), ns: plat(e.s), nx: plat(e.x) })));

    // Affiche un extrait autour du premier mot trouvé. « plat » conserve la longueur du texte composé.
    const extrait = (e, mots) => {
      const p = document.createElement("p");
      const texte = e.x.normalize("NFC");
      const n = plat(texte);
      const i = Math.max(0, Math.min(...mots.map((m) => n.indexOf(m)).filter((x) => x >= 0), Infinity));
      const debut = Number.isFinite(i) && i > 70 ? texte.lastIndexOf(" ", i - 60) + 1 : 0;
      const fin = Math.min(texte.length, debut + 230);
      if (debut) p.append("… ");
      let k = debut;
      while (k < fin) {
        const suivants = mots.map((m) => [n.indexOf(m, k), m.length]).filter(([x]) => x >= 0 && x < fin).sort((a, b) => a[0] - b[0] || b[1] - a[1]);
        if (!suivants.length) break;
        const [x, l] = suivants[0];
        const marque = document.createElement("mark");
        marque.textContent = texte.slice(x, x + l);
        p.append(texte.slice(k, x), marque);
        k = x + l;
      }
      if (k < fin) p.append(texte.slice(k, fin));
      if (fin < texte.length) p.append(" …");
      return p;
    };

    const chercher = async () => {
      const q = champ.value.trim();
      const mots = plat(q).split(/\s+/).filter((m) => m.length > 1).map((m) => m.length > 3 ? m.replace(/[sx]$/, "") : m);
      history.replaceState(null, "", q ? `?q=${encodeURIComponent(q)}` : location.pathname);
      if (!mots.length) { liste.replaceChildren(); bilan.textContent = ""; return; }
      let d;
      try { d = await charger(); } catch { donnees = null; bilan.textContent = "L'index n'a pas pu être chargé. Rechargez la page."; return; }
      if (champ.value.trim() !== q) return;
      const compter = (t, m) => t.split(m).length - 1;
      const trouves = d.map((e) => {
        let score = 0;
        for (const m of mots) {
          const s = 12 * compter(e.nt, m) + 8 * compter(e.ns, m) + Math.min(6, compter(e.nx, m));
          if (!s) return null;
          score += s;
        }
        return { e, score: e.p === "sources.html" ? score / 4 : score };
      }).filter(Boolean).sort((a, b) => b.score - a.score);
      bilan.textContent = trouves.length ? `${trouves.length} résultat${trouves.length > 1 ? "s" : ""} pour « ${q} »${trouves.length > 40 ? ", les 40 premiers sont affichés" : ""}` : `Aucun résultat pour « ${q} ». Essayez un mot plus court ou un synonyme.`;
      liste.replaceChildren(...trouves.slice(0, 40).map(({ e }) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = e.p + (e.a ? `#${e.a}` : "");
        a.textContent = e.s || e.t;
        const ou = document.createElement("span");
        ou.textContent = e.s ? e.t : "Présentation de la page";
        li.append(a, ou, extrait(e, mots));
        return li;
      }));
    };
    let attente;
    champ.addEventListener("input", () => { clearTimeout(attente); attente = setTimeout(chercher, 150); });
    champ.form.addEventListener("submit", (e) => { e.preventDefault(); chercher(); });
    champ.value = new URLSearchParams(location.search).get("q") || "";
    champ.focus();
    chercher();
  }

  const menu = document.querySelector(".themes details");
  document.addEventListener("click", (e) => { if (!menu.contains(e.target)) menu.open = false; });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
  });
})();

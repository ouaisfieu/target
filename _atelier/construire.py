#!/usr/bin/env python3
"""Construit le site statique à la racine du dépôt.

Usage : python3 _atelier/construire.py
Aucune dépendance hors bibliothèque standard.
"""
import csv
import html
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(ICI))

import graphiques
import pages_a
import pages_b
from pages_c import ACCUEIL, CRITIQUE, LIENS, NOEUDS, SYSTEME
from sources import S

SITE = "Vulnérabilités belges"
MAJ = "26 décembre 2026"
THEMES = pages_a.PAGES + pages_b.PAGES
SOLIDITE = {
    "solide": ("Solide", "Publié par l'organisme qui mesure, ou relayé sans contestation connue."),
    "discute": ("Discuté", "Des méthodes rivales donnent un autre résultat, ou la mesure demande une réserve."),
    "fragile": ("Fragile", "Estimation non officielle, ou montant que personne ne publie."),
}
STATUT = {
    "etabli": ("Constaté", "Les sources décrivent un effet déjà observé."),
    "projete": ("Projeté", "Une institution l'estime pour l'avenir."),
    "hypothese": ("Hypothèse", "Le lien est plausible, aucune source ne le démontre."),
}
NATURE = {
    "officiel": "Institution belge",
    "international": "Institution internationale",
    "presse": "Presse",
    "interesse": "Partie prenante",
    "academique": "Recherche et analyse juridique",
    "citoyen": "Initiative citoyenne ou privée",
}
NOM = {p["slug"]: p["nav"] for p in THEMES}
utilisees = {}


def typo(t):
    """Espaces insécables et apostrophes typographiques, hors balises."""
    morceaux = re.split(r"(<[^>]+>)", t)
    for i in range(0, len(morceaux), 2):
        m = morceaux[i].replace("'", "’")
        m = re.sub(r" ([;!?%»])", "\u00a0\\1", m)
        m = re.sub(r" :", "\u00a0:", m)
        m = m.replace("« ", "«\u00a0")
        m = re.sub(r"(\d) (?=\d{3}(?!\d))", "\\1\u00a0", m)
        m = re.sub(r"(\d) (milliards?|millions?|points?|euros|MW|tonnes|personnes|places|ans|mois)\b", "\\1\u00a0\\2", m)
        morceaux[i] = m
    return "".join(morceaux)


class Notes:
    """Numérote les citations d'une page et produit la liste des notes."""

    def __init__(self, page):
        self.page, self.ordre, self.appels = page, [], {}

    def citer(self, ids):
        liens = []
        for ident in ids.split():
            if ident not in S:
                raise SystemExit(f"Source inconnue « {ident} » dans {self.page}")
            if ident not in self.ordre:
                self.ordre.append(ident)
            n = self.ordre.index(ident) + 1
            k = self.appels[ident] = self.appels.get(ident, 0) + 1
            utilisees.setdefault(ident, set()).add(self.page)
            titre = html.escape(f"{S[ident][1]}, {S[ident][2]}", quote=True)
            liens.append(f'<a href="#n{n}" id="r{n}-{k}" title="{titre}">{n}</a>')
        return '<sup class="appel">' + '<span class="v">, </span>'.join(liens) + "</sup>"

    def appliquer(self, t):
        return re.sub(r"\s*\[\[(.*?)\]\]", lambda m: self.citer(m[1]), t)

    def liste(self):
        if not self.ordre:
            return ""
        li = []
        for n, ident in enumerate(self.ordre, 1):
            retours = " ".join(
                f'<a class="retour" href="#r{n}-{k}" aria-label="Retour à l\'appel {k} de la note {n}">↑</a>'
                for k in range(1, self.appels[ident] + 1))
            li.append(f'<li id="n{n}">{reference(ident)} {retours}</li>')
        return ('<section class="notes" aria-labelledby="notes"><h2 id="notes">Notes et sources</h2><ol>'
                + "".join(li) + "</ol></section>")


def reference(ident):
    titre, editeur, date, url, nature, lecture = S[ident]
    t = html.escape(titre)
    if url:
        t = f'<a href="{html.escape(url, quote=True)}" rel="external">{t}</a>'
    r = "" if lecture == "lu" else " Citée par une synthèse de départ, page non rouverte."
    return typo(f'{t}. {html.escape(editeur)}, {html.escape(date)}. <span class="nature">{NATURE[nature]}.{r}</span>')


def pastille(cle, table):
    return f'<span class="etat {cle}">{table[cle][0]}</span>'


def legende(table):
    return '<dl class="legende">' + "".join(
        f"<div><dt>{pastille(k, table)}</dt><dd>{typo(v[1])}</dd></div>" for k, v in table.items()) + "</dl>"


def menu(actif):
    def lien(slug, nom):
        a = ' aria-current="page"' if slug == actif else ""
        return f'<li><a href="{slug}.html"{a}>{nom}</a></li>'
    themes = "".join(lien(p["slug"], p["nav"]) for p in THEMES)
    ouvert = " class=\"actif\"" if actif in NOM else ""
    return f"""<header class="entete"><a class="evitement" href="#contenu">Aller au contenu</a>
<div class="barre"><a class="marque" href="index.html">{SITE}</a>
<nav aria-label="Principale"><ul>
<li class="themes"><details><summary{ouvert}>Domaines</summary><ul>{themes}</ul></details></li>
{lien("systeme", "Interactions")}{lien("critique", "Autocritique")}{lien("sources", "Sources")}
</ul></nav></div></header>"""


def page(slug, titre, description, corps, notes=None):
    corps = typo(notes.appliquer(corps)) if notes else corps
    corps = re.sub(r"<h2>(.*?)</h2>", ancre, corps)
    if notes:
        corps += notes.liste()
    entier = SITE if slug == "index" else f"{re.sub('<.*?>', '', titre)} · {SITE}"
    (RACINE / f"{slug}.html").write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{entier}</title>
<meta name="description" content="{html.escape(re.sub(r'<.*?>', '', description), quote=True)}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="assets/icone.svg" type="image/svg+xml">
<link rel="preload" href="assets/polices/literata-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script src="assets/site.js" defer></script>
</head>
<body>
{menu(slug)}
<main id="contenu" class="p-{slug if slug in ('index', 'systeme', 'sources') else 'texte'}">
{corps}
</main>
<footer class="pied"><p>Mis à jour le {MAJ}. Rédigé avec l'aide d'une intelligence artificielle, à vérifier avant toute citation : <a href="critique.html">limites et méthode</a>.</p>
<p><a href="donnees/affirmations.csv" download>Données (CSV)</a> · <a href="https://github.com/ouaisfieu/target">Code et corrections</a></p></footer>
</body>
</html>
""", encoding="utf-8")


def ancre(m):
    ident = re.sub(r"[^a-z0-9]+", "-", re.sub("<.*?>", "", m[1]).lower()
                   .translate(str.maketrans("àâäéèêëîïôöùûüç", "aaaeeeeiioouuuc"))).strip("-")[:60]
    return f'<h2 id="{ident}">{m[1]}</h2>'


def tableau_reperes(p):
    lignes = "".join(
        f'<tr><th scope="row">{a}</th><td>{b}</td><td>{pastille(c, SOLIDITE)}</td></tr>' for a, b, c in p["reperes"])
    return ('<div class="defile"><table class="reperes"><caption>Repères chiffrés</caption><thead><tr>'
            '<th scope="col">Indicateur</th><th scope="col">Valeur</th><th scope="col">Solidité</th>'
            f"</tr></thead><tbody>{lignes}</tbody></table></div>")


def liens_du_theme(slug):
    li = []
    for de, vers, texte, statut, src in LIENS:
        if slug in (de, vers):
            li.append(f'<li>{pastille(statut, STATUT)} <a href="{de}.html">{NOM[de]}</a> agit sur '
                      f'<a href="{vers}.html">{NOM[vers]}</a>. {texte} [[{src}]]</li>')
    return '<ul class="liens">' + "".join(li) + "</ul>"


def construire_theme(i, p):
    n = Notes(p["slug"])
    av, ap = THEMES[i - 1] if i else None, THEMES[i + 1] if i + 1 < len(THEMES) else None
    corps = re.sub(r"\{\{graphique:(\w+)\}\}", lambda m: graphiques.GRAPHIQUES[m[1]](), p["corps"])
    suite = "".join(f'<a href="{q["slug"]}.html"><span>{mot}</span> {q["nav"]}</a>'
                    for mot, q in (("Précédent :", av), ("Suivant :", ap)) if q)
    page(p["slug"], p["titre"], p["resume"], f"""
<h1>{p['titre']}</h1>
<p class="chapo">{p['resume']}</p>
{tableau_reperes(p)}
{corps}
<h2>Liens avec les autres domaines</h2>
{liens_du_theme(p['slug'])}
<h2>Ce qui nuance ce tableau</h2>
{p['nuance']}
<h2>Ce que les sources ne disent pas</h2>
{p['inconnu']}
<h2>Ce qui se discute</h2>
{p['debat']}
<nav class="suite" aria-label="Domaines voisins">{suite}</nav>
""", n)


def bloc_domaines():
    return '<ul class="domaines">' + "".join(
        f'<li><h3><a href="{p["slug"]}.html">{p["nav"]}</a></h3><p>{p["carte"]}</p></li>' for p in THEMES) + "</ul>"


def bloc_liens():
    ordre = list(STATUT)
    lignes = "".join(
        f'<tr><td>{pastille(st, STATUT)}</td><th scope="row"><a href="{de}.html">{NOM[de]}</a> vers '
        f'<a href="{vers}.html">{NOM[vers]}</a></th><td>{texte} [[{src}]]</td></tr>'
        for de, vers, texte, st, src in sorted(LIENS, key=lambda x: ordre.index(x[3])))
    return (legende(STATUT) + '<div class="defile"><table class="douze"><thead><tr><th scope="col">Statut</th>'
            '<th scope="col">Lien</th><th scope="col">Ce que l\'on sait</th></tr></thead>'
            f"<tbody>{lignes}</tbody></table></div>")


def composition(ids):
    total = len(ids)
    lignes = []
    for k, nom in NATURE.items():
        c = sum(S[i][4] == k for i in ids)
        lignes.append((nom, c))
    lignes.sort(key=lambda x: -x[1])
    repris = sum(S[i][5] != "lu" for i in ids)
    return (f"<p>Le site cite {total} références. {total - repris} ont été ouvertes pendant la recherche, "
            f"{repris} sont reprises des synthèses de départ sans avoir pu être rouvertes.</p>"
            + graphiques.barres(lignes, "Nombre de références par type de source", "", "Type de source", "Références"))


def main():
    tous = [x for p in THEMES for x in re.findall(r"\[\[(.*?)\]\]", str(p))]
    tous += re.findall(r"\[\[(.*?)\]\]", ACCUEIL + SYSTEME + CRITIQUE) + [x[4] for x in LIENS]
    tous += [x for g in graphiques.GRAPHIQUES.values() for x in re.findall(r"\[\[(.*?)\]\]", g())]
    cites = {i for x in tous for i in x.split()}
    if set(S) - cites:
        print("Sources non citées :", ", ".join(sorted(set(S) - cites)))

    compte = {k: sum(x[3] == k for x in LIENS) for k in STATUT}
    assert len(LIENS) == 12 and compte == {"etabli": 6, "projete": 3, "hypothese": 3}, compte

    schema = graphiques.schema(NOEUDS, LIENS, STATUT, NOM)
    for i, p in enumerate(THEMES):
        construire_theme(i, p)
    page("index", SITE, "Neuf fragilités de la Belgique, leurs liens et la solidité des preuves.",
         ACCUEIL.replace("{{schema}}", schema).replace("{{domaines}}", bloc_domaines())
         .replace("{{legende}}", legende(SOLIDITE)), Notes("index"))
    page("systeme", "Comment les fragilités se répondent", "Douze liens entre fragilités, avec le statut de chaque preuve.",
         SYSTEME.replace("{{schema}}", schema).replace("{{liens}}", bloc_liens()), Notes("systeme"))
    page("critique", "Autocritique", "Erreurs corrigées, biais des sources et limites de la méthode.",
         CRITIQUE.replace("{{composition}}", composition(cites)), Notes("critique"))

    corps = ["<h1>Sources</h1>", typo(f'<p class="chapo">Les {len(cites)} références citées sur le site, classées par type. '
             "Le type indique qui parle, pas qui a raison.</p>")]
    noms = {**NOM, "index": "Accueil", "systeme": "Interactions", "critique": "Autocritique"}
    for k, nom in NATURE.items():
        ids = sorted((i for i in cites if S[i][4] == k), key=lambda i: S[i][1].lower())
        corps.append(f"<h2>{nom} ({len(ids)})</h2><ul class=\"biblio\">")
        for i in ids:
            ou = ", ".join(f'<a href="{s}.html">{noms[s]}</a>' for s in noms if s in utilisees[i])
            corps.append(f'<li>{reference(i)} <span class="ou">Utilisée dans : {ou}.</span></li>')
        corps.append("</ul>")
    page("sources", "Sources", "Bibliographie complète du site.", "".join(corps))

    (RACINE / "donnees").mkdir(exist_ok=True)
    with open(RACINE / "donnees/affirmations.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["domaine", "type", "affirmation", "valeur", "solidite_ou_statut", "source", "editeur", "date_source", "url"])

        def nu(t):
            return html.unescape(re.sub(r"\s*\[\[.*?\]\]|<.*?>", "", t))
        for p in THEMES:
            for a, b, c in p["reperes"]:
                for i in re.search(r"\[\[(.*?)\]\]", b)[1].split():
                    w.writerow([p["nav"], "chiffre", nu(a), nu(b), SOLIDITE[c][0], *S[i][:3], S[i][3]])
        for de, vers, texte, st, src in LIENS:
            for i in src.split():
                w.writerow([f"{NOM[de]} vers {NOM[vers]}", "lien", texte, "", STATUT[st][0], *S[i][:3], S[i][3]])
    (RACINE / ".nojekyll").touch()
    print(f"{len(THEMES) + 4} pages, {len(cites)} sources")


if __name__ == "__main__":
    main()

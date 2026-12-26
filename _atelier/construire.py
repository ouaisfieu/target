#!/usr/bin/env python3
"""Construit le site statique à la racine du dépôt.

Usage : python3 _atelier/construire.py
Aucune dépendance hors bibliothèque standard.
"""
import csv
import html
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(ICI))

import graphiques
import pages_a
import pages_b
import pages_d
import pages_f
import pages_g
from incidents import ETATS, INCIDENTS, TYPES
from pages_c import ACCUEIL, CRITIQUE, LIENS, NOEUDS, SYSTEME
from pages_e import CORRESPONDANCE, METHODE, RECHERCHE, SCENARIOS
from sources import S

SITE = "Vulnérabilités belges"
MAJ = "26 décembre 2026"
MAJ_ISO = "2026-12-26"
URL = "https://ouaisfieu.github.io/target/"
GROUPES = [
    ("État", ["gouvernance", "finances", "justice", "criminalite"]),
    ("Économie", ["economie", "emploi", "epargne", "euroclear"]),
    ("Société", ["social", "sante", "ecole"]),
    ("Territoire", ["energie", "infrastructures", "climat", "pollutions"]),
    ("Sécurité", ["securite", "numerique"]),
]
PAR_SLUG = {p["slug"]: p for p in pages_a.PAGES + pages_b.PAGES + pages_d.PAGES}
THEMES = [PAR_SLUG[s] for _, slugs in GROUPES for s in slugs]
ORDRE_DOSSIER = ["guerre-hybride", "registre", "drones", "mer-du-nord", "espionnage", "information", "contradictions", "services-vitaux",
                 "riposte", "comparaison", "bilan"]
DOSSIER = sorted(pages_f.PAGES + pages_g.PAGES, key=lambda p: ORDRE_DOSSIER.index(p["slug"]))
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
ATTRIBUTION = {
    "solide": ("Établie", "L'acte est public, reconnu par son auteur ou jugé."),
    "attribue": ("Attribuée", "Une autorité désigne officiellement un État, un service ou un groupe qui lui est lié, sans jugement qui le confirme."),
    "discute": ("Soupçonnée", "Une enquête ou des indices visent un État, sans désignation officielle."),
    "fragile": ("Non prouvée", "Rien de public ne permet de conclure, ou une autre piste existe."),
}
VERDICT = {
    "solide": ("Solide", "La fonction est remplie, avec des preuves publiques."),
    "progres": ("En progrès", "Un cadre récent existe, son exécution reste à démontrer."),
    "discute": ("Insuffisant", "La fonction est remplie en partie, avec un manque reconnu ou mesuré."),
    "fragile": ("Défaillant", "La fonction a échoué, ou ses moyens ont été réduits en connaissance de cause."),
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
NOM_DOSSIER = {p["slug"]: p["nav"] for p in DOSSIER}
NOMBRES = {2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix", 11: "onze",
           12: "douze", 13: "treize", 14: "quatorze", 15: "quinze", 16: "seize", 19: "dix-neuf", 20: "vingt", 21: "vingt et un",
           22: "vingt-deux"}
JEU_DE_DONNEES = "\n<script type=\"application/ld+json\">" + json.dumps({
    "@context": "https://schema.org", "@type": "Dataset", "name": "Registre des incidents hybrides en Belgique, 2013-2026",
    "description": "Incidents attribués à un État étranger ou soupçonnés de l'être, avec leur degré d'attribution, leur suite connue et leurs sources.",
    "url": URL + "registre.html", "inLanguage": "fr", "dateModified": MAJ_ISO, "temporalCoverage": "2013/2026", "spatialCoverage": "Belgique",
    "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": URL + "donnees/incidents.csv"}}, ensure_ascii=False) + "</script>"
utilisees = {}
index_recherche = []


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
    r = "" if lecture == "lu" else " <span class='repris'>Reprise d'une synthèse de départ, page non rouverte.</span>"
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
    themes = "".join(f'<li><span>{nom}</span><ul>{"".join(lien(s, NOM[s]) for s in slugs)}</ul></li>' for nom, slugs in GROUPES)
    themes += f'<li><span>Dossier : guerre hybride</span><ul>{"".join(lien(s, n) for s, n in NOM_DOSSIER.items())}</ul></li>'
    ouvert = " class=\"actif\"" if actif in NOM or actif in NOM_DOSSIER else ""
    return f"""<header class="entete"><a class="evitement" href="#contenu">Aller au contenu</a>
<div class="barre"><a class="marque" href="index.html">{SITE}</a>
<nav aria-label="Principale"><ul>
<li class="themes"><details><summary{ouvert}>Domaines</summary><ul>{themes}</ul></details></li>
{lien("systeme", "Interactions")}{lien("scenarios", "Scénarios")}{lien("critique", "Autocritique")}{lien("methode", "Méthode")}{lien("sources", "Sources")}{lien("recherche", "Rechercher")}
</ul></nav></div></header>"""


def etiqueter(m):
    """Reporte l'en-tête de colonne sur chaque cellule, pour l'affichage empilé sur téléphone."""
    noms = re.findall(r'<th scope="col">(.*?)</th>', m[0])

    def ligne(l):
        k = iter(noms[1:])
        return re.sub("<td>", lambda _: f'<td data-col="{html.escape(typo(next(k)), quote=True)}">', l[0])
    return re.sub(r"<tr[^>]*><th scope=\"row\">.*?</tr>", ligne, m[0], flags=re.S)


def page(slug, titre, description, corps, notes=None):
    corps = re.sub(r'<table class="(?:large3|registre|verdicts)".*?</table>', etiqueter, corps, flags=re.S)
    corps = typo(notes.appliquer(corps)) if notes else corps
    corps = re.sub(r"<h2>(.*?)</h2>", ancre, corps)
    if notes:
        corps += notes.liste()
    indexer(slug, titre, corps)
    adresse = URL + ("" if slug == "index" else f"{slug}.html")
    apercu = html.escape(typo(re.sub(r"<.*?>", "", description)), quote=True)
    entier = SITE if slug == "index" else f"{re.sub('<.*?>', '', titre)} · {SITE}"
    (RACINE / f"{slug}.html").write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{entier}</title>
<meta name="description" content="{apercu}">
<link rel="canonical" href="{adresse}">
<meta property="og:type" content="{'website' if slug == 'index' else 'article'}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="fr_BE">
<meta property="og:title" content="{html.escape(typo(re.sub('<.*?>', '', titre)), quote=True)}">
<meta property="og:description" content="{apercu}">
<meta property="og:url" content="{adresse}">
<meta property="og:image" content="{URL}assets/apercu.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{SITE} : ce qui fragilise la Belgique, et ce qu'on en sait vraiment">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="assets/icone.svg" type="image/svg+xml">
<link rel="preload" href="assets/polices/literata-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">{JEU_DE_DONNEES if slug == "registre" else ""}
<script src="assets/site.js" defer></script>
</head>
<body>
{menu(slug)}
<main id="contenu" class="p-{slug if slug in ('index', 'systeme', 'sources', 'scenarios', 'correspondance', 'registre') else 'texte'}">
{corps}
</main>
<footer class="pied"><p>Mis à jour le {MAJ}. Rédigé avec l'aide d'une intelligence artificielle, à vérifier avant toute citation : <a href="critique.html">limites et méthode</a>, <a href="correspondance.html">éléments écartés</a>.</p>
<p><a href="methode.html">Méthode et citation</a> · <a href="donnees/affirmations.csv" download>Données (CSV)</a> · <a href="donnees/incidents.csv" download>Incidents (CSV)</a> · <a href="https://github.com/ouaisfieu/target">Code et corrections</a></p></footer>
</body>
</html>
""", encoding="utf-8")


def indexer(slug, titre, corps):
    """Découpe la page en sections pour la recherche interne."""
    if slug in ("sources", "recherche"):
        return
    corps = re.sub(r'<table class="registre">.*?</table>', " ", corps, flags=re.S)
    corps = re.sub(r'<(sup|svg|nav|figcaption|details|form)\b.*?</\1>|<section class="notes".*', " ", corps, flags=re.S)
    morceaux = re.split(r'<h2 id="(.*?)">(.*?)</h2>', corps)
    sections = [("", "", morceaux[0])] + list(zip(morceaux[1::3], morceaux[2::3], morceaux[3::3]))
    for ident, titre_section, texte in sections:
        texte = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", texte))).strip()
        texte = re.sub(r" ([,.)])", r"\1", texte)
        if texte:
            index_recherche.append({"p": f"{slug}.html", "t": html.unescape(typo(re.sub("<.*?>", "", titre))),
                                    "a": ident, "s": html.unescape(re.sub("<.*?>", "", titre_section)), "x": texte})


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


def liens_du_dossier(p):
    return '<ul class="liens">' + "".join(
        f'<li>{pastille(statut, STATUT)} <a href="{vers}.html">{NOM[vers]}</a>. {texte} [[{src}]]</li>'
        for vers, texte, statut, src in p["liens"]) + "</ul>"


def construire_theme(i, p, serie):
    p = {k: compter_incidents(v) if isinstance(v, str) else v for k, v in p.items()}
    n = Notes(p["slug"])
    av, ap = serie[i - 1] if i else None, serie[i + 1] if i + 1 < len(serie) else None
    corps = re.sub(r"\{\{graphique:(\w+)\}\}", lambda m: graphiques.GRAPHIQUES[m[1]](), p["corps"])
    corps = re.sub(r"\{\{a:(\w+)\}\}", lambda m: pastille(m[1], ATTRIBUTION) + "<br>", corps)
    corps = re.sub(r"\{\{v:(\w+)\}\}", lambda m: pastille(m[1], VERDICT), corps)
    corps = corps.replace("{{legende-attribution}}", legende(ATTRIBUTION)).replace("{{legende-verdict}}", legende(VERDICT))
    corps = corps.replace("{{registre}}", tableau_registre())
    suite = "".join(f'<a href="{q["slug"]}.html"><span>{mot}</span> {q["nav"]}</a>'
                    for mot, q in (("Précédent :", av), ("Suivant :", ap)) if q)
    fin = [("Liens avec les autres domaines", liens_du_dossier(p) if p.get("liens") else "" if "liens" in p else liens_du_theme(p["slug"])),
           ("Ce qui nuance ce tableau", p["nuance"]), ("Ce que les sources ne disent pas", p["inconnu"]), ("Ce qui se discute", p["debat"])]
    page(p["slug"], p["titre"], p["resume"], f"""
<h1>{p['titre']}</h1>
<p class="chapo">{p['resume']}</p>
{tableau_reperes(p) if p['reperes'] else ''}
{corps}
{''.join(f'<h2>{t}</h2>{x}' for t, x in fin if x)}
<nav class="suite" aria-label="Domaines voisins">{suite}</nav>
""", n)


def compter_incidents(t):
    """Remplace {{i:total}}, {{i:solide}}, {{i:solide+violence}}… par le nombre d'incidents correspondants."""
    def nombre(m):
        cles = [] if m[1] == "total" else m[1].split("+")
        n = sum(all(c in (x["type"], x["attribution"], x["etat"]) for c in cles) for x in INCIDENTS)
        return NOMBRES.get(n, str(n))
    t = re.sub(r"\{\{i:([\w+]+)\}\}", nombre, t)
    return re.sub(r"(?<=\. )(?:%s)(?= )" % "|".join(NOMBRES.values()), lambda m: m[0].capitalize(), t)


def tableau_registre():
    """Le registre des incidents, du plus récent au plus ancien, avec ses filtres."""
    def choix(ident, nom, table):
        options = "".join(f'<option value="{k}">{v[0] if isinstance(v, tuple) else v}</option>' for k, v in table.items())
        return f'<label>{nom} <select id="{ident}"><option value="">Tous</option>{options}</select></label>'
    lignes = "".join(
        f'<tr id="{x["id"]}" data-type="{x["type"]}" data-attribution="{x["attribution"]}" data-etat="{x["etat"]}">'
        f'<th scope="row"><a href="#{x["id"]}">{x["date"]}</a><span class="genre">{TYPES[x["type"]]}</span></th>'
        f'<td>{x["fait"]}</td><td>{pastille(x["attribution"], ATTRIBUTION)}<span class="genre">{ETATS[x["etat"]]}</span>{x["base"]}</td><td>{x["suite"]}</td></tr>'
        for x in sorted(INCIDENTS, key=lambda x: x["tri"], reverse=True))
    return (f'<form class="filtres" hidden>{choix("f-etat", "État", ETATS)}{choix("f-type", "Type", TYPES)}{choix("f-attribution", "Attribution", ATTRIBUTION)}'
            f'<output id="f-bilan" aria-live="polite"></output></form>'
            '<div class="defile"><table class="registre"><thead><tr><th scope="col">Date</th><th scope="col">Ce qui s\'est passé</th>'
            '<th scope="col">Attribution à un État étranger</th><th scope="col">Suite connue</th></tr></thead>'
            f"<tbody>{lignes}</tbody></table></div>")


def bloc_domaines():
    def carte(p):
        return f'<li><h4><a href="{p["slug"]}.html">{p["nav"]}</a></h4><p>{p["carte"]}</p></li>'
    return "".join(f'<div class="groupe"><h3>{nom}</h3><ul class="domaines">{"".join(carte(PAR_SLUG[s]) for s in slugs)}</ul></div>'
                   for nom, slugs in GROUPES)


def bloc_dossier():
    return '<ul class="domaines">' + "".join(
        f'<li><h3 class="titre-carte"><a href="{p["slug"]}.html">{p["nav"]}</a></h3><p>{compter_incidents(p["carte"])}</p></li>' for p in DOSSIER) + "</ul>"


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
    lecture = ("Toutes ont été ouvertes pendant la recherche, au moins pour la partie citée." if not repris else
               f"{total - repris} ont été ouvertes pendant la recherche, {repris} sont reprises des synthèses "
               "de départ sans avoir pu être rouvertes.")
    return (f"<p>Le site cite {total} références. {lecture}</p>"
            + graphiques.barres(lignes, "Nombre de références par type de source", "", "Type de source", "Références"))


def main():
    tous = [x for p in THEMES + DOSSIER for x in re.findall(r"\[\[(.*?)\]\]", str(p))]
    tous += re.findall(r"\[\[(.*?)\]\]", ACCUEIL + SYSTEME + CRITIQUE + SCENARIOS + CORRESPONDANCE) + [x[4] for x in LIENS]
    tous += [x[3] for p in DOSSIER for x in p["liens"]]
    tous += re.findall(r"\[\[(.*?)\]\]", str(INCIDENTS))
    tous += [x for g in graphiques.GRAPHIQUES.values() for x in re.findall(r"\[\[(.*?)\]\]", g())]
    cites = {i for x in tous for i in x.split()}
    if set(S) - cites:
        print("Sources non citées :", ", ".join(sorted(set(S) - cites)))

    compte = {k: sum(x[3] == k for x in LIENS) for k in STATUT}
    seuls = set(NOM) - {s for x in LIENS for s in x[:2]}
    if seuls:
        raise SystemExit(f"Domaines sans aucun lien : {seuls}")

    def compter(t):
        for cle, n in {"nliens": len(LIENS), **{f"n{k}": v for k, v in compte.items()}}.items():
            t = t.replace("{{%s}}" % cle, NOMBRES.get(n, str(n)))
        return re.sub(r"(?<=\. )[a-z]+(?= reposent)", lambda m: m[0].capitalize(), t)

    schema = graphiques.schema(NOEUDS, LIENS, STATUT, NOM)
    for serie in (THEMES, DOSSIER):
        for i, p in enumerate(serie):
            construire_theme(i, p, serie)
    page("index", SITE, "Dix-sept fragilités de la Belgique, leurs liens et la solidité des preuves.",
         compter(ACCUEIL).replace("{{schema}}", schema).replace("{{domaines}}", bloc_domaines()).replace("{{dossier}}", bloc_dossier())
         .replace("{{legende}}", legende(SOLIDITE)), Notes("index"))
    page("systeme", "Comment les fragilités se répondent", "Les liens entre fragilités, avec le statut de chaque preuve.",
         compter(SYSTEME).replace("{{schema}}", schema).replace("{{liens}}", bloc_liens()), Notes("systeme"))
    page("scenarios", "Scénarios et leviers", "Trois trajectoires d'ici 2035, les échéances à surveiller et les leviers disponibles.",
         SCENARIOS, Notes("scenarios"))
    page("correspondance", "Correspondance", "Ce que deviennent les chapitres des documents de départ, et ce qui a été écarté.",
         CORRESPONDANCE, Notes("correspondance"))
    page("critique", "Autocritique", "Erreurs corrigées, biais des sources et limites de la méthode.",
         CRITIQUE.replace("{{composition}}", composition(cites)), Notes("critique"))

    page("methode", "Méthode, glossaire et citation", "Échelles, critères, versions, glossaire et façon de citer le site.",
         METHODE.replace("{{legende}}", legende(SOLIDITE)).replace("{{legende-statut}}", legende(STATUT)).replace("{{maj}}", MAJ)
         .replace("{{legende-attribution}}", legende(ATTRIBUTION)).replace("{{legende-verdict}}", legende(VERDICT)), Notes("methode"))
    page("recherche", "Rechercher", "Recherche dans toutes les pages et les sources du site.", RECHERCHE)

    corps = ["<h1>Sources</h1>", typo(f'<p class="chapo">Les {len(cites)} références citées sur le site, classées par type. '
             "Le type indique qui parle, pas qui a raison.</p>")]
    noms = {**NOM, **NOM_DOSSIER, "index": "Accueil", "systeme": "Interactions", "scenarios": "Scénarios", "correspondance": "Correspondance", "critique": "Autocritique"}
    for k, nom in NATURE.items():
        ids = sorted((i for i in cites if S[i][4] == k), key=lambda i: S[i][1].lower())
        corps.append(f"<h2>{nom} ({len(ids)})</h2><ul class=\"biblio\">")
        for i in ids:
            ou = ", ".join(f'<a href="{s}.html">{noms[s]}</a>' for s in noms if s in utilisees[i])
            corps.append(f'<li id="s-{i}">{reference(i)} <span class="ou">Utilisée dans : {ou}.</span></li>')
        corps.append("</ul>")
    page("sources", "Sources", "Bibliographie complète du site.", "".join(corps))

    (RACINE / "donnees").mkdir(exist_ok=True)
    with open(RACINE / "donnees/affirmations.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["domaine", "type", "affirmation", "valeur", "solidite_ou_statut", "source", "editeur", "date_source", "url"])

        def nu(t):
            return html.unescape(re.sub(r"\s*\[\[.*?\]\]|<.*?>", "", t))
        for p in THEMES + DOSSIER:
            for a, b, c in p["reperes"]:
                for i in re.search(r"\[\[(.*?)\]\]", b)[1].split():
                    w.writerow([p["nav"], "chiffre", nu(a), nu(b), SOLIDITE[c][0], *S[i][:3], S[i][3]])
        for de, vers, texte, st, src in LIENS:
            for i in src.split():
                w.writerow([f"{NOM[de]} vers {NOM[vers]}", "lien", texte, "", STATUT[st][0], *S[i][:3], S[i][3]])
    with open(RACINE / "donnees/incidents.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["identifiant", "date_de_tri", "date", "type", "fait", "attribution", "etat_designe_ou_soupconne", "base_de_l_attribution", "suite_connue", "sources", "adresses"])
        for x in sorted(INCIDENTS, key=lambda x: x["tri"]):
            ids = list(dict.fromkeys(i for c in ("fait", "base", "suite") for g in re.findall(r"\[\[(.*?)\]\]", x[c]) for i in g.split()))
            w.writerow([x["id"], x["tri"], x["date"], TYPES[x["type"]], nu(x["fait"]), ATTRIBUTION[x["attribution"]][0], ETATS[x["etat"]], nu(x["base"]), nu(x["suite"]),
                        " | ".join(f"{S[i][1]}, {S[i][2]}" for i in ids), " ".join(S[i][3] for i in ids)])
            index_recherche.append({"p": "registre.html", "t": "Registre des incidents", "a": x["id"], "s": typo(f'{x["date"]} : {nu(x["fait"]).split(". ")[0].rstrip(".")}'),
                                    "x": typo(" ".join([TYPES[x["type"]] + ".", ETATS[x["etat"]] + "."] + [nu(x[c]) for c in ("fait", "base", "suite")]))})
    for i in sorted(cites):
        titre, editeur, date, *_ = S[i]
        index_recherche.append({"p": "sources.html", "t": "Sources", "a": f"s-{i}", "s": typo(titre), "x": f"{editeur}, {date}."})
    with open(RACINE / "donnees/recherche.json", "w", encoding="utf-8") as f:
        json.dump(index_recherche, f, ensure_ascii=False, separators=(",", ":"))
    pages = [""] + [f"{s}.html" for s in [*NOM, *NOM_DOSSIER, "systeme", "scenarios", "correspondance", "critique", "methode", "sources"]]
    (RACINE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{URL}{p}</loc><lastmod>{MAJ_ISO}</lastmod></url>\n" for p in pages) + "</urlset>\n", encoding="utf-8")
    (RACINE / ".nojekyll").touch()
    print(f"{len(THEMES) + len(DOSSIER) + 8} pages, {len(cites)} sources")


if __name__ == "__main__":
    main()

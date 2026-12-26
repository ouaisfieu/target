"""Graphiques SVG et HTML produits à la construction. Les données sont lisibles aussi en tableau."""
import html
import math
from collections import Counter

from incidents import ETATS, INCIDENTS

NB = "\u00a0"


def fr(v):
    if isinstance(v, float):
        return f"{v:.2f}".rstrip("0").rstrip(".").replace(".", ",") if v < 1 else f"{v:.1f}".replace(".", ",")
    return f"{v:,}".replace(",", NB)


def table_donnees(entetes, lignes):
    h = "".join(f'<th scope="col">{x}</th>' for x in entetes)
    b = "".join("<tr>" + f'<th scope="row">{l[0]}</th>' + "".join(f"<td>{x}</td>" for x in l[1:]) + "</tr>" for l in lignes)
    return f'<details class="donnees"><summary>Voir les données</summary><div class="defile"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div></details>'


def barres(lignes, titre, note, e1, e2, unite="", maxi=None):
    maxi = maxi or max(v for _, v in lignes)
    corps = "".join(
        f'<div class="b"><dt>{html.escape(n, quote=False)}</dt><dd><span class="piste"><span class="trait" style="width:{100 * v / maxi:.1f}%"></span></span>'
        f"<span class=\"val\">{fr(v)}{unite}</span></dd></div>" for n, v in lignes)
    note = f'<p class="note">{note}</p>' if note else ""
    return f'<figure class="graphe"><figcaption>{titre}</figcaption><dl class="barres">{corps}</dl>{note}</figure>'


def courbes(series, xs, ymin, ymax, pas, titre, note, unite, ref=None, larg=440, haut=270, md=88, noms_x=None):
    """series : [(nom, classe, {x: valeur}, décalage vertical de l'étiquette)]"""
    mg, mh, mb = 34, 14, 28
    X = lambda x: mg + (x - xs[0]) / (xs[-1] - xs[0]) * (larg - mg - md)
    Y = lambda y: mh + (ymax - y) / (ymax - ymin) * (haut - mh - mb)
    o = []
    y = ymin
    while y <= ymax + 1e-9:
        o.append(f'<line class="grille" x1="{mg}" x2="{larg - md}" y1="{Y(y):.1f}" y2="{Y(y):.1f}"/>'
                 f'<text x="{mg - 7}" y="{Y(y) + 4:.1f}" text-anchor="end">{y:g}</text>')
        y += pas
    for x in xs:
        o.append(f'<text x="{X(x):.1f}" y="{haut - 8}" text-anchor="middle">{(noms_x or {}).get(x, x)}</text>')
    if ref:
        o.append(f'<line class="ref" x1="{mg}" x2="{larg - md}" y1="{Y(ref[0]):.1f}" y2="{Y(ref[0]):.1f}"/>'
                 f'<text x="{larg - md + 8}" y="{Y(ref[0]) + 4:.1f}">{ref[1]}</text>')
    for nom, cl, pts, dec in series:
        d = " ".join(f"{'M' if i == 0 else 'L'}{X(x):.1f} {Y(v):.1f}" for i, (x, v) in enumerate(pts.items()))
        o.append(f'<path class="ligne {cl}" d="{d}"/>')
        for x, v in pts.items():
            tip = f"{nom}, {(noms_x or {}).get(x, x)} : {fr(v)}{unite}"
            o.append(f'<g class="pt" data-tip="{html.escape(tip, quote=True)}"><circle class="cible" cx="{X(x):.1f}" cy="{Y(v):.1f}" r="13"/>'
                     f'<circle class="rond {cl}" cx="{X(x):.1f}" cy="{Y(v):.1f}" r="4.5"/></g>')
        fx, fv = list(pts.items())[-1]
        o.append(f'<text class="fin" x="{X(fx) + 9:.1f}" y="{Y(fv) + 4 + dec:.1f}">{fr(fv)}</text>')
    leg = "".join(f'<li><span class="cle {c}"></span>{n}</li>' for n, c, _, _ in series)
    lignes = [[(noms_x or {}).get(x, x)] + [fr(p[x]) if x in p else "–" for _, _, p, _ in series] for x in xs]
    lignes = [l for l in lignes if any(v != "–" for v in l[1:])]
    return (f'<figure class="graphe"><figcaption>{titre}</figcaption><ul class="cles">{leg}</ul>'
            f'<svg viewBox="0 0 {larg} {haut}" role="img" aria-label="{html.escape(titre, quote=True)}">{"".join(o)}</svg>'
            f'<p class="note">{note}</p>{table_donnees(["Année"] + [s[0] for s in series], lignes)}</figure>')


def deficit():
    return courbes([
        ("Banque nationale (décembre 2026)", "s1", {2025: 5.2, 2026: 4.7, 2027: 5.1, 2028: 5.8, 2029: 6.4}, 0),
        ("Commission (novembre 2026)", "s2", {2025: 5.2, 2026: 5.2, 2027: 5.5, 2028: 5.7}, 2),
        ("Bureau du Plan (février 2026)", "s3", {2025: 5.3, 2026: 4.9, 2027: 5.1, 2029: 5.7, 2031: 6.3}, 0),
    ], [2025, 2026, 2027, 2028, 2029, 2030, 2031], 2, 7, 1,
        "Déficit public belge prévu, en % du PIB",
        "L'axe commence à 2 %. Le Bureau du Plan ne figure ici que pour les années relevées dans ses publications. [[bnb-proj ce-prev bfp-budget]]",
        " %", ref=(3, "limite 3 %"), md=74)


def pisa():
    return courbes([
        ("Flandre", "s1", {2018: 503, 2025: 467}, -8),
        ("Fédération Wallonie-Bruxelles", "s2", {2018: 481, 2025: 466}, 11),
    ], [2018, 2025], 440, 520, 20, "Score PISA en lecture, 2018 et 2025",
        "L'axe commence à 440 points. Les scores de 2018 sont calculés à partir des baisses publiées. Le résultat de 2022 n'est pas représenté. [[pisa-ulg]]",
        " points", haut=240, md=60)


def arope():
    return barres([("Bruxelles", 37.3), ("Wallonie", 21.8), ("Flandre", 12.9)],
                  "Risque de pauvreté ou d'exclusion par Région en 2024, en % de la population",
                  "Enquête SILC 2024, sur les revenus de 2023. [[bx1-arope]]", "Région", "%", f"{NB}%", 45)


def emploi():
    return barres([("Diplômés du supérieur", 85.4), ("Diplôme moyen", 67.0), ("Peu diplômés", 46.4)],
                  "Taux d'emploi des 20-64 ans selon le diplôme, en %",
                  "Deuxième trimestre 2026, enquête sur les forces de travail. [[statbel-t2]]", "Diplôme", "%", f"{NB}%", 100)


def prix_record():
    return barres([("Belgique, 24 juin 2026", 1038), ("Belgique, veille", 658), ("France, 24 juin 2026", 281)],
                  "Prix de gros de l'électricité pendant le pic du soir, en euros par mégawattheure",
                  "Prix d'un quart d'heure, arrondis. Le record du 24 juin a été atteint à 20 h 45. Celui de la veille était lui-même le précédent record belge. [[kpler]]",
                  "", "")


def canicule():
    return barres([("Première vague, 18 juin au 3 juillet", 2035), ("Autres vagues de l'été", 900)],
                  "Décès supplémentaires pendant l'été 2026",
                  "Écart entre les décès observés et attendus. Le second chiffre est la différence avec le total de 2 935. [[chaleur-en]]", "", "")


def prisons():
    return barres([("Gand", 162), ("Anvers", 154), ("Lantin", 149), ("Moyenne du pays", 123)],
                  "Détenus pour 100 places, mars 2026",
                  "À 100, une prison est pleine. Calcul à partir des détenus et des places de chaque établissement. [[vasilescu]]", "", "")


def euroclear():
    return barres([("Avoirs russes sanctionnés", 202), ("Fonds propres d'Euroclear", 9.2)],
                  "Avoirs russes et fonds propres chez Euroclear, en milliards d'euros",
                  "Fin juin 2026. Les avoirs ont pour contrepartie une dette envers leur propriétaire russe. L'écart mesure une exposition, pas une perte probable. [[euroclear]]", "", "")


def cocaine():
    return barres([("2014", 8.1), ("2018", 50.6), ("2019", 61.8), ("2023", 121.1), ("2024", 44.3), ("2025", 55.0)],
                  "Cocaïne saisie au port d'Anvers, en tonnes",
                  "Seules les années citées par la source figurent ici : l'échelle du temps n'est pas régulière. Pour 2023, une autre source donne 116 tonnes. [[douanes cocaine]]", "", "")


def cyber():
    return barres([("2024", 372), ("2025", 556), ("2026, neuf premiers mois", 588)],
                  "Incidents informatiques signalés au niveau national",
                  "La hausse mêle davantage d'attaques et davantage de déclarations. [[cyber-bt]]", "", "")


def defense():
    return barres([("2025, selon Eurostat", 1.4), ("2025, selon l'OTAN", 2.0), ("Objectif de l'OTAN pour 2035", 3.5)],
                  "Dépenses de défense, en % du PIB",
                  "L'Europe compte le matériel à la livraison, l'OTAN au paiement. [[ouvalargent otan-bt]]", "", "", f"{NB}%")


def patrimoine():
    return barres([("Les 10 % les plus riches", 54.4), ("Les 40 % suivants", 37.9), ("La moitié la moins riche", 7.7)],
                  "Part du patrimoine net des ménages, en %",
                  "Premier trimestre 2026. La part du milieu est obtenue par différence. [[bnb-distrib]]", "", "", f"{NB}%")


def effort():
    return barres([("Mars", 4.9), ("Juillet", 7.7), ("Objectif du gouvernement", 10.0)],
                  "Effort budgétaire jugé nécessaire pour 2029, en milliards d'euros",
                  "Estimations successives de 2026. L'objectif de 10 milliards a été fixé en juillet et n'a pas été réparti. [[rtbf-crise]]", "", "")


def investissement():
    return barres([("2016-2019", 15.3), ("Depuis 2023", 0.8)],
                  "Part de la Belgique dans les investissements européens annoncés en chimie et pharmacie, en %",
                  "Compilation d'annonces par la fédération du secteur. [[essenscia-inv]]", "", "", f"{NB}%")


def invalidite():
    return barres([("Troubles mentaux", 39), ("Os, muscles et articulations", 31), ("Autres causes", 30)],
                  "Causes d'invalidité des salariés et chômeurs fin 2025, en %",
                  "Calcul à partir de 209 245 et 169 238 cas sur 537 728. Les indépendants ne sont pas compris. [[invalides]]", "", "", f"{NB}%")


def entretien():
    return barres([("2025", 57), ("Dès 2027", 88)],
                  "Budget annuel wallon pour les ponts et ouvrages d'art, en millions d'euros",
                  "Montants annoncés, pas encore dépensés pour 2027. [[ponts]]", "", "")


def norme_pfas():
    return barres([("Agence flamande, 2020", 20.0), ("Autorité européenne, une semaine après", 0.63)],
                  "Dose jugée acceptable, en nanogrammes par kilo et par jour",
                  "La valeur flamande porte sur le PFOS seul, l'européenne sur quatre PFAS réunis. [[daardaar]]", "", "")


def signalements():
    return barres([("Signalements reçus", 558), ("Dont zones militaires, selon la Défense", 250), ("Jugés très probables par l'armée", 42),
                   ("Preuves matérielles publiées", 0)],
                  "Du signalement à la preuve, septembre 2025 à janvier 2026",
                  "Le total est une estimation, avec des doublons. L'Intérieur compte 130 signalements sur des zones militaires, et non 250. [[chambre-drones drones-42]]", "", "")


def gnl():
    return barres([("États-Unis", 69.2), ("Russie", 11.5), ("Qatar", 0.3), ("Autres pays", 19.0)],
                  "Origine du gaz liquéfié importé par l'Union européenne, en %",
                  "Troisième trimestre 2026. La part des autres pays est obtenue par différence. [[gnl-energynews]]", "", "", f"{NB}%")


def filtrage():
    return barres([("2023-2024", 68), ("2024-2025", 100), ("2025-2026", 191)],
                  "Investissements étrangers notifiés à la Belgique",
                  "Années de juillet à juin. Aucun refus sur ces trois périodes, le premier date de juillet 2026. [[ide-cc ide-pwc]]", "", "")


def confiance():
    return barres([("Internet", 12), ("Réseaux sociaux", 11), ("Télévision", 8), ("Radio", 7), ("Presse écrite", 5)],
                  "Recul de la confiance des Belges en un an, en points",
                  "Enquête d'octobre 2025 auprès de 1 013 personnes. La radio reste le média le plus cru, à 72 %. [[eurobarometre]]", "", "")


def portefeuille():
    return barres([("Numérisation et communications", 1615), ("Espace", 617), ("Drones", 504), ("Cyber et cryptographie", 490),
                   ("Renseignement", 291), ("Influence et information", 11)],
                  "Investissements militaires prévus de 2026 à 2034, en millions d'euros",
                  "Un seul volet des achats de la Défense, sans les avions, navires et blindés. [[ici]]", "", "")


def protection():
    return barres([("Volontaires, avant 2019", 600), ("Volontaires, 2026", 123), ("Professionnels, avant 2019", 420), ("Professionnels, prévus en 2027", 197)],
                  "Effectifs de la Protection civile",
                  "Chiffres donnés par le ministre de l'Intérieur à la Chambre. [[protection-civile]]", "", "")


def registre_etats():
    n = Counter(x["etat"] for x in INCIDENTS)
    ordre = sorted((k for k in ETATS if k != "aucun"), key=lambda k: (k in ("autre", "tu"), -n[k])) + ["aucun"]
    return barres([(ETATS[k], n[k]) for k in ordre], "Incidents du registre selon l'État désigné ou soupçonné",
                  "Être soupçonné n'est pas être coupable. « Autres États » réunit le Qatar, le Maroc et la Mauritanie, pour une même affaire, et la RD Congo pour l'autre.", "", "")


def condamnations():
    return barres([("Estonie", 19), ("Allemagne", 8), ("Macédoine du Nord", 8), ("Lituanie", 7), ("Lettonie", 6), ("Grèce", 3), ("Suède", 3), ("Belgique", 2)],
                  "Personnes condamnées pour espionnage, de 2008 à 2024",
                  "Douze autres pays, dont la France, les Pays-Bas et le Royaume-Uni, en comptent également une ou deux. Treize pays n'en ont aucune. [[foi]]", "", "")


def prepares():
    return barres([("Slovénie", 65), ("Belgique", 37), ("Union européenne", 37), ("Pays-Bas", 31)],
                  "Habitants qui se sentent bien préparés à une catastrophe, 2024",
                  "Sondage européen. La Slovénie obtient le score le plus élevé. [[prepares-ue]]", "", "", " %", 100)


GRAPHIQUES = {f.__name__: f for f in (
    deficit, pisa, arope, emploi, prix_record, canicule, prisons, euroclear, cocaine, cyber, defense, patrimoine, effort,
    investissement, invalidite, entretien, norme_pfas,
    signalements, gnl, filtrage, confiance, portefeuille, protection,
    registre_etats, condamnations, prepares)}


def _trace(noeuds, liens, noms, L, H, corps, mx, my, cl):
    pos = {i: (mx + x * (L - 2 * mx), my + y * (H - 2 * my)) for i, _, x, y in noeuds}
    dim = {i: (len(n) * corps * .53 + corps * 1.3, corps * 2.1) for i, n, _, _ in noeuds}
    # aucune étiquette ne sort du cadre
    pos = {i: (min(max(x, dim[i][0] / 2 + 2), L - dim[i][0] / 2 - 2), y) for i, (x, y) in pos.items()}

    def bord(a, b, marge, ecart=0):
        """Point où le trait de a vers b, décalé de « ecart » vers la droite, sort de l'étiquette a."""
        (x1, y1), (x2, y2) = pos[a], pos[b]
        dx, dy = x2 - x1, y2 - y1
        l = math.hypot(dx, dy)
        ox, oy = -dy / l * ecart, dx / l * ecart
        w, h = dim[a][0] / 2, dim[a][1] / 2
        k = min((math.copysign(w, dx) - ox) / dx if dx else 9e9, (math.copysign(h, dy) - oy) / dy if dy else 9e9)
        return x1 + ox + dx * k + dx / l * marge, y1 + oy + dy * k + dy / l * marge
    o = [f'<defs><marker id="f{cl}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6.5" markerHeight="6.5" orient="auto">'
         '<path d="M0 0L8 4L0 8z"/></marker></defs>']
    paires = {(l[0], l[1]) for l in liens}
    for de, vers, texte, st, _ in liens:
        e = 7 if (vers, de) in paires else 0  # deux flèches opposées : on les écarte
        a, b = bord(de, vers, 2, e), bord(vers, de, 4, -e)
        o.append(f'<g class="arc {st}" data-de="{de}" data-vers="{vers}" data-tip="{html.escape(texte, quote=True)}">'
                 f'<path class="cible" d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"/>'
                 f'<path class="trace" marker-end="url(#f{cl})" d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"/></g>')
    for i, n, _, _ in noeuds:
        x, y = pos[i]
        w, h = dim[i]
        c = " centre" if i == "finances" else ""
        o.append(f'<a href="{i}.html" class="noeud{c}" data-id="{i}"><rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4"/>'
                 f'<text x="{x:.1f}" y="{y + corps * .35:.1f}" text-anchor="middle" font-size="{corps}">{n}</text></a>')
    return f'<svg class="{cl}" viewBox="0 0 {L} {H}" role="group" aria-label="Schéma des liens entre domaines">{"".join(o)}</svg>'


def schema(noeuds, liens, statut, noms):
    leg = "".join(f'<li><svg viewBox="0 0 34 10" aria-hidden="true"><g class="arc {k}"><path class="trace" d="M1 5H33"/></g></svg>{v[0]}</li>'
                  for k, v in statut.items())
    large, etroit = [(n[0], *n[1:4]) for n in noeuds], [(n[0], *n[4:7]) for n in noeuds]
    return (f'<figure class="schema">{_trace(large, liens, noms, 920, 600, 16, 70, 24, "large")}'
            f'{_trace(etroit, liens, noms, 358, 640, 13.5, 40, 20, "etroit")}'
            f'<figcaption><ul class="cles">{leg}</ul><span>Une flèche se lit « aggrave ». Le choix des liens est le nôtre.</span></figcaption></figure>')

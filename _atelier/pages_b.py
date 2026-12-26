"""Contenu des pages thématiques, seconde partie. Voir pages_a.py pour la syntaxe."""

PAGES = []

PAGES.append(dict(
 slug="energie", nav="Énergie", titre="L'hiver est couvert, la décennie ne l'est pas",
 resume="L'approvisionnement en électricité de l'hiver 2026-2027 est assuré selon Elia. Le problème commence vers 2028, et trois décisions qui y répondent sont en retard ou suspendues : le nucléaire, l'éolien en mer et l'importation de courant.",
 carte="Pas de risque de pénurie d'électricité cet hiver. Un manque de capacité apparaît dès 2028 dans certains scénarios.",
 reperes=[
  ("Hiver 2026-2027", "15 058 MW disponibles pour un besoin de 13 916 MW [[elia-hiver]]", "solide"),
  ("Premier manque de capacité possible", "2028 dans certains scénarios, 2030 dans tous [[elia-etude]]", "solide"),
  ("Énergies fossiles dans le mix énergétique", "67,1 % [[ce-pays]]", "solide"),
  ("Renouvelable dans la consommation finale", "14,3 % en 2024, dernier rang de l'Union [[ce-pays]]", "solide"),
  ("Provisions nucléaires manquantes", "2,9 milliards d'euros, selon l'Ondraf [[nuc-moustique]]", "discute"),
  ("Coût total de l'île Princesse Élisabeth", "de 7 à plus de 9 milliards d'euros, montant officiel confidentiel [[ile]]", "fragile"),
 ],
 corps="""
<h2>Nucléaire : une négociation sans négociateur</h2>
<p>L'État veut reprendre les activités nucléaires d'Engie. Les discussions sont suspendues jusqu'à l'installation d'un nouveau gouvernement, et la lettre d'intention court jusqu'au 30 juin 2027. L'enjeu central est la valeur des provisions pour le démantèlement et les déchets. Engie a mis de côté environ 8,6 à 8,7 milliards d'euros selon les articles [[nuc-libre nuc-moustique]], et l'Ondraf juge qu'il en manque 2,9 [[nuc-moustique]].</p>
<p>Le lien avec la sécurité d'approvisionnement est direct. Elia prévoit un besoin de capacité plus important en 2035, à la fin de la prolongation de Doel 4 et Tihange 3 [[elia-etude]].</p>
<p>Une erreur circule sur ce dossier. L'accompagnement de la prolongation par des consultants a coûté 16,5 millions d'euros [[consultance]]. L'une des synthèses de départ écrit 165 millions, soit dix fois trop.</p>

<h2>Cinq réacteurs arrêtés, deux qui s'absentent l'été</h2>
<p>Cinq des sept réacteurs belges ont fermé entre 2022 et 2025. La Chambre a abrogé en mai 2025 la loi de sortie du nucléaire, mais aucune nouvelle centrale n'est décidée [[bronsgroen]]. Doel 4 et Tihange 3, prolongés jusqu'en 2035, sont à l'arrêt d'avril à octobre pendant trois années de travaux, de 2026 à 2028. Elia juge que cela ne menace pas l'approvisionnement [[elia-crm]].</p>
{{graphique:prix_record}}
<p>L'effet s'est vu le 24 juin 2026. Le prix de gros a atteint 1 038 euros par mégawattheure pour un quart d'heure en soirée, un record. Une vague de chaleur, un vent très faible en Europe et l'absence de 2,3 gigawatts nucléaires se sont combinés [[kpler]]. Un tel pic touche surtout les acheteurs exposés au marché. Il révèle que la marge se resserre aussi en été.</p>
<p>À d'autres heures, le problème est inverse. En 2025, le prix est passé sous zéro pendant 519 heures, faute de pouvoir absorber la production solaire [[elia-data]]. Le système manque moins d'énergie que de souplesse : stockage, réseau et consommation déplaçable.</p>

<h2>Les déchets, une décision toujours reportée</h2>
<p>L'État a retenu en 2022 le principe d'un stockage en profondeur pour les déchets les plus dangereux. Le lieu n'est pas choisi. Les 587 communes sont invitées à dire si elles sont intéressées. L'Ondraf évoque une autorisation vers 2050, sans calendrier ferme [[ondraf]]. La facture dépasse les centrales. L'État s'est engagé à payer l'assainissement de trois anciens sites de recherche et de traitement. Il y avait déjà consacré 1,9 milliard d'euros, et l'estimation des coûts restants atteignait 6,4 milliards [[passifs]].</p>
<p>Dans l'accord avec Engie, l'État reprend la responsabilité des déchets [[bronsgroen]]. L'économiste Eric De Keuleneer approuve le principe d'un rachat, mais veut qu'Engie garde la charge du démantèlement et des déchets [[keuleneer]]. Le montant qu'Engie devrait verser pour le démantèlement restait ouvert à l'automne, entre 8 et 11 milliards d'euros [[bronsgroen]].</p>

<h2>Le prix de l'électricité dépend de l'adresse</h2>
<p>Le tarif de référence pour la recharge d'une voiture à domicile dépasse de 17 % en Wallonie et de 15 % à Bruxelles celui de la Flandre [[creg-recharge]]. Les ménages bruxellois ont aussi moins de choix, avec 6 fournisseurs actifs fin septembre 2025, contre 12 en Wallonie et 22 en Flandre [[creg-scan]]. Les coûts de réseau, les taxes et les obligations sociales varient selon les Régions. Ces dernières protègent aussi des ménages, ce que le nombre de fournisseurs ne montre pas.</p>

<h2>L'île énergétique, un coût que l'on ne connaît pas</h2>
<p>L'île Princesse Élisabeth doit raccorder de nouveaux parcs éoliens en mer. La facture totale n'est pas publiée. Les estimations de presse et d'experts vont d'environ 7 à plus de 9 milliards d'euros. La première phase, à 3,6 milliards, avance [[ile]]. Le premier appel d'offres éolien a été annulé en juillet 2025 [[mog]]. À terre, le courant ne pourra circuler que si de nouvelles lignes à haute tension sont acceptées et construites.</p>
<p>Le projet a rétréci. La partie en courant continu a été retirée en juin 2025 [[ile-hvdc]]. L'île raccorderait deux parcs sur trois à partir de 2031, et la troisième liaison n'a plus de solution [[ile-bei]].</p>

<h2>2026, année record pour les importations</h2>
<p>Près d'un tiers de l'électricité consommée en 2026 venait de l'étranger. Les importations ont augmenté de 37 % sur un an, surtout parce que deux réacteurs étaient à l'arrêt d'avril à novembre [[bx1-import]]. Des travaux semblables sont prévus en 2027 et 2028. La page <a href="mer-du-nord.html">Mer du Nord et gaz</a> examine cette dépendance et la fin du gaz russe.</p>

""",
 nuance="""<p>La sécurité d'approvisionnement à court terme est meilleure que ne le laisse penser le débat public. Pour l'hiver 2027-2028, il reste environ 1 000 MW à contracter, ce que le mécanisme de rémunération de capacité est conçu pour faire [[elia-hiver]].</p>""",
 inconnu="""<p>Elia modélise le besoin, et construit aussi le réseau qui y répond. Ses études sont publiques et discutées, mais elle n'est pas un observateur neutre du dossier de l'île. Les montants nucléaires viennent de parties en négociation.</p>""",
 debat="""<p>Le débat oppose plusieurs combinaisons : prolonger davantage de réacteurs, en construire de nouveaux, accélérer l'éolien en mer, ou compter plus sur les interconnexions. Toutes demandent des décisions valables au-delà d'une législature.</p>""",
))

PAGES.append(dict(
 slug="climat", nav="Climat et eau", titre="La chaleur tue déjà, la préparation suit de loin",
 resume="L'été 2026 a coûté 2 935 décès supplémentaires en Belgique. C'est la vulnérabilité la plus concrète de cette enquête, et aucune des synthèses de départ n'en parlait.",
 carte="2 935 décès de plus que la normale pendant l'été 2026, le plus chaud jamais mesuré dans le pays.",
 reperes=[
  ("Surmortalité, été 2026", "2 935 décès supplémentaires [[chaleur-en]]", "solide"),
  ("Vague de chaleur du 18 juin au 3 juillet 2026", "2 035 décès supplémentaires, soit +49 % [[chaleur-en]]", "solide"),
  ("Coût total des inondations de la Vesdre, 2021", "5,2 milliards d'euros [[bcra]]", "solide"),
  ("Dommages assurés des mêmes inondations", "environ 2,3 milliards d'euros [[assuralia]]", "solide"),
  ("Effet du climat sur le PIB en 2050, sans adaptation", "jusqu'à -5 % [[bcra cerac-eco]]", "discute"),
  ("Part de l'eau disponible utilisée chaque année", "environ 80 % [[eau]]", "discute"),
 ],
 corps="""
<h2>Un été qui valide les alertes</h2>
<p>Sciensano mesure trois vagues de surmortalité entre juin et août 2026 [[chaleur-en sciensano]]. La première a été la plus meurtrière. À cette période, la Belgique affichait la surmortalité relative la plus élevée du réseau européen EuroMOMO, devant la France et les Pays-Bas [[chaleur-libre]].</p>
{{graphique:canicule}}
<p>La comparaison demande de la prudence. Les chercheurs de Sciensano relèvent que le nord de la France, au climat voisin, a connu une situation équivalente. Ils citent des facteurs socio-économiques, l'urbanisation et la qualité des bâtiments [[chaleur-libre]]. La surmortalité mesure un écart à la moyenne, pas des certificats de décès mentionnant la chaleur.</p>
<p>Le Centre d'évaluation des risques climatiques (CERAC) prévoyait en novembre 2025 plus de 1 000 décès par an liés à la chaleur, même avec un réchauffement limité [[bcra]].</p>

<h2>Inondations : deux montants pour un même désastre</h2>
<p>Les inondations de juillet 2021 ont fait 39 morts et environ 74 000 dossiers d'assurance, réglés à 98,3 % selon Assuralia [[assuralia]]. Le montant de 2,3 milliards ne couvre que l'assurance. Le total de 5,2 milliards inclut les autres coûts [[bcra]].</p>
<p>Cinq ans plus tard, la loi n'est pas adaptée. Assuralia réclame un partenariat entre assureurs et autorités [[assuralia]]. Le secteur y a un intérêt financier, puisqu'un tel partenariat répartirait le coût des catastrophes. Le CERAC signale de son côté que des réassureurs pourraient se retirer du marché [[bcra]].</p>

<h2>Quand un risque devient inassurable</h2>
<p>En 2021, les assureurs ont accepté de payer au-delà de leur plafond légal. Les Régions doivent rembourser progressivement 1,05 milliard d'euros. Assuralia prévient que cet accord ne se répétera pas [[assuralia-22]]. Une catastrophe comparable se produirait donc aujourd'hui sans règle claire sur qui paie quoi.</p>
<p>Si les réassureurs se retirent ou augmentent leurs prix, l'effet se propage : la prime monte, des ménages renoncent, la valeur des maisons exposées baisse, et l'État devient l'assureur de fait. Le CERAC décrit ce mécanisme comme un risque pour les finances publiques [[cerac-eco]]. Il s'agit d'une analyse prospective, pas d'une situation observée.</p>

<h2>De l'eau sous tension dans un pays pluvieux</h2>
<p>Le printemps 2025 a été le plus sec en plus de 130 ans [[bcra]].</p>
<p>La Belgique figure parmi les 25 pays au stress hydrique extrême recensés par le World Resources Institute, avec environ 80 % des ressources disponibles utilisées chaque année [[eau]]. L'indicateur inclut l'eau prélevée par l'industrie et souvent restituée. Il ne signifie pas que les robinets vont se tarir, mais que la marge en cas de sécheresse est faible.</p>

<h2>S'adapter : le diagnostic avance plus vite que l'action</h2>
<p>Une étude commandée par l'administration fédérale examine dix risques, dont six en détail. Parmi eux figurent l'assurance des maisons en zone inondable, la chaleur, les infrastructures énergétiques, la santé mentale et la continuité des soins. Elle n'engage pas le gouvernement. Elle doit nourrir un plan fédéral d'adaptation 2027-2031, attendu dans le courant de 2027 [[be-adapt]].</p>
<p>La chaleur illustre le décalage. Le risque était décrit fin 2025 [[bcra]] et s'est réalisé à l'été 2026 [[chaleur-en]]. Nous n'avons pas trouvé de bilan public de ce qui avait été préparé entre les deux.</p>

""",
 nuance="""<p>La Belgique dispose depuis 2025 d'une évaluation nationale qui examine 28 risques climatiques et désigne les plus urgents [[bcra]]. Le diagnostic est fait. Les règlements de l'assurance pour 2021 sont presque clôturés [[assuralia]].</p>""",
 inconnu="""<p>La projection de -5 % du PIB dépend du scénario climatique et suppose l'absence d'adaptation. Elle dit ce qui est en jeu, pas ce qui va arriver. Nous n'avons pas trouvé de ventilation publique de la surmortalité de 2026 par revenu ou par type de logement.</p>""",
 debat="""<p>Faut-il relocaliser les habitants des zones inondables, et qui paierait ? Les fonds régionaux de solidarité prévus depuis 2016 n'étaient toujours pas financés en 2025 [[bcra]]. Le partage entre assurés, assureurs et État reste ouvert.</p>""",
))

PAGES.append(dict(
 slug="social", nav="Pauvreté et logement", titre="Moins de pauvreté en moyenne, des écarts qui restent",
 resume="Le risque de pauvreté a reculé depuis 2019, notamment chez les retraités. Bruxelles, les familles monoparentales et les personnes peu diplômées restent très exposées. Les chiffres publiés décrivent encore la situation d'avant la réforme du chômage.",
 carte="Le risque de pauvreté ou d'exclusion passe de 20,1 % en 2019 à 16,5 % en 2025. À Bruxelles, il touche plus d'une personne sur trois.",
 reperes=[
  ("Risque de pauvreté ou d'exclusion (AROPE)", "16,5 % en 2025, contre 20,1 % en 2019 [[silc silc-belga]]", "solide"),
  ("Même risque, familles monoparentales", "33 % [[silc silc-belga]]", "solide"),
  ("Peu diplômés exposés à ce risque", "41,9 %, sans amélioration [[silc-belga]]", "solide"),
  ("Seuil de pauvreté pour une personne seule", "1 565 euros par mois [[silc]]", "solide"),
  ("Ménages en attente d'un logement social à Bruxelles", "55 572 [[vivalis]]", "discute"),
  ("Personnes sans chez-soi ou mal logées à Bruxelles", "9 777 en novembre 2024, +25 % en deux ans [[vivalis]]", "solide"),
 ],
 corps="""
<h2>Une moyenne rassurante, une géographie qui l'est moins</h2>
{{graphique:arope}}
<p>La baisse nationale depuis 2019 est statistiquement significative. Celle entre 2024 et 2025 ne l'est pas [[silc]]. Les personnes peu diplômées ne voient pas leur situation s'améliorer, avec 41,9 % de personnes exposées [[silc-belga]].</p>
<p>Ces enquêtes portent sur les revenus de l'année précédente. L'effet de la réforme du chômage de 2026 n'y apparaît pas encore.</p>

<h2>Bruxelles : pauvre, chère et riche à la fois</h2>
<p>Bruxelles produit beaucoup de richesse et loge beaucoup de pauvreté. Plus de 55 000 ménages y attendent un logement social. Environ 30 % des habitants vivent dans un logement surpeuplé. Entre les communes les plus riches et les plus pauvres, l'écart d'espérance de vie approche cinq ans [[vivalis]].</p>
<p>La protection sociale y a changé de forme. Le nombre de bénéficiaires du revenu d'intégration a augmenté de 66 % depuis 2013, pour atteindre 47 304 [[vivalis]]. Le nombre de chômeurs indemnisés a reculé de 35 % entre 2013 et 2025 [[socialenergie]]. Ce glissement est donc antérieur à la réforme de 2026, qui l'accélère.</p>
<p>Plus de 50 000 personnes vivraient à Bruxelles sans titre de séjour [[vivalis]]. Elles échappent à la plupart des enquêtes et n'ont accès qu'à une aide limitée.</p>

<h2>Ce que la pauvreté empêche</h2>
<p>Un seuil de revenu dit peu de la vie quotidienne. Une dépense imprévue est hors de portée pour 40,7 % des Bruxellois, 31,6 % des Wallons et 13,6 % des Flamands [[silc]]. En 2023, près de 11 % des ménages wallons et 10 % des bruxellois disaient avoir du mal à chauffer leur logement, contre 2,3 % en Flandre [[privation]]. Ces ménages reçoivent de plein fouet une hausse des prix du gaz.</p>
<p>Le travail protège sans suffire toujours, et le revenu d'intégration reste inférieur au seuil de pauvreté. L'écart entre les deux était d'environ 200 euros par mois pour une personne seule, selon la synthèse A, qui compare des années différentes [[doc-a]].</p>

""",
 nuance="""<p>Les transferts sociaux belges restent efficaces, et le taux de pauvreté monétaire de 10,9 % a nettement baissé depuis 2019 [[silc]]. Les pensionnés sont désormais moins exposés à la pauvreté que l'ensemble de la population, comme le montre la page <a href="sante.html">Pensions et santé</a>.</p>""",
 inconnu="""<p>Les enquêtes auprès des ménages atteignent mal les personnes sans domicile, sans papiers ou en institution. La pauvreté réelle est donc probablement sous-estimée. Le nombre de ménages en attente d'un logement social varie aussi selon la source : la synthèse B retient 62 234 [[doc-b]].</p>""",
 debat="""<p>Le gouvernement défend la limitation du chômage comme une incitation au travail. Les CPAS et les syndicats y voient un transfert de charge. Les premières données donnent des arguments aux deux : des retours à l'emploi existent, et ils restent minoritaires [[chomage-libre]].</p>""",
))

PAGES.append(dict(
 slug="justice", nav="Prisons et État de droit", titre="Un État condamné qui ne s'exécute pas",
 resume="Les prisons débordent, et l'État laisse impayées une grande partie des astreintes prononcées contre lui. Ce second point est le plus préoccupant : il touche à la valeur même d'une décision de justice.",
 carte="Plus de 13 700 détenus pour 11 000 places en juin 2026, et environ 300 millions d'euros d'astreintes impayées.",
 reperes=[
  ("Détenus en juin 2026", "plus de 13 700 pour 11 000 places [[lpost]]", "solide"),
  ("Détenus dormant au sol", "692 en juin 2026, 593 en octobre [[lpost conteneurs]]", "solide"),
  ("Astreintes impayées par l'État", "environ 300 millions d'euros [[astreintes]]", "discute"),
  ("Exécution des arrêts de Strasbourg", "cinq ans en moyenne [[etat-droit]]", "solide"),
  ("Taux d'occupation moyen", "112,7 % en 2024, 122,8 % en mars 2026 [[vasilescu]]", "solide"),
  ("Prisons surpeuplées de plus de moitié", "cinq en mars 2026 [[vasilescu]]", "solide"),
 ],
 corps="""
<h2>Des prisons en « crise humanitaire »</h2>
<p>L'expression vient du Conseil central de surveillance pénitentiaire, organe indépendant rattaché au Parlement. Il relève pour 2025 un taux d'occupation moyen de 117 % et 1 048 personnes internées détenues en prison, alors qu'elles relèvent de soins psychiatriques [[ccsp]].</p>
{{graphique:prisons}}
<p>La situation s'aggrave après une amélioration. Le taux d'occupation était tombé de 121,4 % au début des années 2010 à 112,7 % en 2024. Il est remonté à 122,8 % en mars 2026. Quatorze prisons dépassaient alors leur capacité de plus de 30 % [[vasilescu]].</p>
<p>Le Conseil de l'Europe cite trois causes : plus de peines allant jusqu'à trois ans, plus de mandats d'arrêt et plus de personnes internées [[vasilescu]]. L'exécution des courtes peines, décidée pour lutter contre l'impunité, remplit donc des prisons déjà pleines.</p>
<p>Des conteneurs aménagés devaient offrir 300 places en quelques mois. Le calendrier annoncé en octobre 2026 parle désormais de 2029 [[conteneurs]].</p>

<p>Le Comité européen pour la prévention de la torture a visité des prisons belges en mai 2025. Son président constatait en 2026 que le nombre de personnes dormant sur un matelas au sol avait plus que doublé dans les quatorze mois suivant la visite. Beaucoup disposaient de moins de 4 mètres carrés [[cpt]].</p>

<h2>Douze ans après un premier arrêt</h2>
<p>En 2014, la Cour européenne des droits de l'homme a condamné la Belgique dans l'affaire Vasilescu pour des conditions de détention inhumaines. Le dossier est toujours ouvert. En juin 2026, le secrétariat du Conseil de l'Europe constatait que les mesures prises n'avaient pas produit les résultats attendus. Il manque toujours un recours préventif efficace pour tous les détenus [[vasilescu]].</p>
<p>Une loi d'urgence de juillet 2025 a assoupli certaines libérations. Le nouveau Code pénal, prévu pour septembre 2026, fait de la prison un dernier recours. Sur 720 places annoncées pour les courtes peines, 192 étaient créées [[vasilescu]]. Un texte ne videra pas les cellules si les juges n'ont pas d'autres peines disponibles sur le terrain.</p>

<h2>Des jugements sans effet</h2>
<p>L'Avenir estime à environ 300 millions d'euros les astreintes dues pour les prisons, dont plus de 117 millions pour Lantin [[astreintes]]. Le total est une estimation journalistique, fondée sur des dossiers judiciaires.</p>
<p>En avril 2026, la Cour européenne des droits de l'homme a condamné la Belgique à l'unanimité pour le traitement de quatre demandeurs d'asile laissés sans accueil malgré des décisions de justice [[cedh]]. Dans son rapport 2026, la Commission européenne juge que le respect des décisions des tribunaux nationaux par les autorités reste problématique [[etat-droit]].</p>
<p>Les délais s'allongent devant les juridictions administratives : 370 jours en première instance en 2024, contre 288 en 2022. Une affaire civile ou commerciale prend 246 jours [[etat-droit]].</p>

""",
 nuance="""<p>La Belgique se contrôle en partie elle-même : c'est un organe public indépendant qui documente la surpopulation [[ccsp]]. Les tribunaux belges ont eux-mêmes ordonné à l'État de réduire la surpopulation dans plusieurs prisons [[vasilescu]].</p>""",
 inconnu="""<p>Le total des astreintes n'est pas publié par l'État. Nous n'avons pas trouvé de mesure d'ensemble de l'arriéré judiciaire, seulement des délais moyens. Les chiffres sur les prisons changent d'une date à l'autre et selon la définition des places.</p>""",
 debat="""<p>Construire des places, réduire les courtes peines ou sortir les personnes internées des prisons : ces réponses ne s'excluent pas, mais leur coût et leur délai diffèrent. Pour le Conseil de surveillance, la surpopulation « n'est pas une fatalité, mais résulte de choix ». Il demande une remise en question de la politique pénale, et cite l'exécution des courtes peines comme une cause majeure [[ccsp]].</p>""",
))

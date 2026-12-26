"""Contenu des pages thématiques, seconde partie. Voir pages_a.py pour la syntaxe."""

PAGES = []

PAGES.append(dict(
 slug="energie", nav="Énergie et infrastructures", titre="L'hiver est couvert, la décennie ne l'est pas",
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

<h2>L'île énergétique, un coût que l'on ne connaît pas</h2>
<p>L'île Princesse Élisabeth doit raccorder de nouveaux parcs éoliens en mer. La facture totale n'est pas publiée. Les estimations de presse et d'experts vont d'environ 7 à plus de 9 milliards d'euros. La première phase, à 3,6 milliards, avance [[ile]]. Le premier appel d'offres éolien a été annulé en juillet 2025 [[mog]].</p>

<h2>Ponts : la facture de l'entretien différé</h2>
<p>La Wallonie gère 5 661 ouvrages d'art. Environ 40 présentent des défauts très importants. La Région prévoit plus de 400 millions d'euros sur cinq ans, avec un effort croissant de 57 millions en 2025 à 88 millions par an dès 2027 [[ponts]]. Une enquête de la RTBF affirme que certains ouvrages très dégradés restent ouverts [[ponts]].</p>
<p>Nous n'avons pas trouvé d'inventaire comparable, avec les mêmes catégories, pour les trois Régions.</p>
""",
 nuance="""<p>La sécurité d'approvisionnement à court terme est meilleure que ne le laisse penser le débat public. Pour l'hiver 2027-2028, il reste environ 1 000 MW à contracter, ce que le mécanisme de rémunération de capacité est conçu pour faire [[elia-hiver]].</p>""",
 inconnu="""<p>Elia modélise le besoin, et construit aussi le réseau qui y répond. Ses études sont publiques et discutées, mais elle n'est pas un observateur neutre du dossier de l'île. Les montants nucléaires viennent de parties en négociation.</p>""",
 debat="""<p>Le débat oppose plusieurs combinaisons : prolonger davantage de réacteurs, en construire de nouveaux, accélérer l'éolien en mer, ou compter plus sur les interconnexions. Toutes demandent des décisions valables au-delà d'une législature.</p>""",
))

PAGES.append(dict(
 slug="climat", nav="Climat et eau", titre="La chaleur tue déjà, la préparation suit de loin",
 resume="L'été 2026 a coûté 2 935 décès supplémentaires en Belgique. C'est la vulnérabilité la plus concrète de cette enquête, et aucune des deux synthèses de départ n'en parlait.",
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
<p>La comparaison demande de la prudence. Les chercheurs de Sciensano relèvent que le nord de la France, au climat voisin, a connu une situation équivalente. Ils citent des facteurs socio-économiques, l'urbanisation et la qualité des bâtiments [[chaleur-libre]]. La surmortalité mesure un écart à la moyenne, pas des certificats de décès mentionnant la chaleur.</p>
<p>Le Centre d'évaluation des risques climatiques (CERAC) prévoyait en novembre 2025 plus de 1 000 décès par an liés à la chaleur, même avec un réchauffement limité [[bcra]].</p>

<h2>Inondations : deux montants pour un même désastre</h2>
<p>Les inondations de juillet 2021 ont fait 39 morts et environ 74 000 dossiers d'assurance, réglés à 98,3 % selon Assuralia [[assuralia]]. Le montant de 2,3 milliards ne couvre que l'assurance. Le total de 5,2 milliards inclut les autres coûts [[bcra]].</p>
<p>Cinq ans plus tard, la loi n'est pas adaptée. Assuralia réclame un partenariat entre assureurs et autorités [[assuralia]]. Le secteur y a un intérêt financier, puisqu'un tel partenariat répartirait le coût des catastrophes. Le CERAC signale de son côté que des réassureurs pourraient se retirer du marché [[bcra]].</p>

<h2>De l'eau sous tension dans un pays pluvieux</h2>
<p>La Belgique figure parmi les 25 pays au stress hydrique extrême recensés par le World Resources Institute, avec environ 80 % des ressources disponibles utilisées chaque année [[eau]]. L'indicateur inclut l'eau prélevée par l'industrie et souvent restituée. Il ne signifie pas que les robinets vont se tarir, mais que la marge en cas de sécheresse est faible.</p>

<h2>PFAS : une plainte européenne en cours</h2>
<p>Des organisations menées par ClientEarth ont saisi le Comité européen des droits sociaux en juillet 2026. Elles reprochent à la Belgique de ne pas protéger la santé de sa population face aux PFAS. Une décision sur la recevabilité est attendue en 2027 [[clientearth]]. C'est à ce stade une accusation, pas un constat judiciaire.</p>
""",
 nuance="""<p>La Belgique dispose depuis 2025 d'une évaluation nationale qui examine 28 risques climatiques et désigne les plus urgents [[bcra]]. Le diagnostic est fait. Les règlements de l'assurance pour 2021 sont presque clôturés [[assuralia]].</p>""",
 inconnu="""<p>La projection de -5 % du PIB dépend du scénario climatique et suppose l'absence d'adaptation. Elle dit ce qui est en jeu, pas ce qui va arriver. Nous n'avons pas trouvé de ventilation publique de la surmortalité de 2026 par revenu ou par type de logement.</p>""",
 debat="""<p>Faut-il relocaliser les habitants des zones inondables, et qui paierait ? Les fonds régionaux de solidarité prévus depuis 2016 n'étaient toujours pas financés en 2025 [[bcra]]. Le partage entre assurés, assureurs et État reste ouvert.</p>""",
))

PAGES.append(dict(
 slug="social", nav="Social, santé, école", titre="Moins de pauvreté en moyenne, des écarts qui restent",
 resume="Le risque de pauvreté a reculé depuis 2019, notamment chez les retraités. Bruxelles, les familles monoparentales et les personnes peu diplômées restent très exposées. L'école et les hôpitaux perdent des marges.",
 carte="Le risque de pauvreté ou d'exclusion passe de 20,1 % en 2019 à 16,5 % en 2025. À Bruxelles, il touche plus d'une personne sur trois.",
 reperes=[
  ("Risque de pauvreté ou d'exclusion (AROPE)", "16,5 % en 2025, contre 20,1 % en 2019 [[silc silc-belga]]", "solide"),
  ("Même risque, familles monoparentales", "33 % [[silc silc-belga]]", "solide"),
  ("Risque de pauvreté des pensionnés", "8,5 % en 2024, contre 15,6 % en 2021 [[cev]]", "solide"),
  ("Résultat courant des hôpitaux généraux 2025", "18 millions d'euros, contre 247 l'année précédente [[maha]]", "solide"),
  ("Hausse des invalidités 2024-2025, corrigée de l'âge de la pension", "+1,6 %, contre +4,5 % en brut [[inami]]", "solide"),
  ("Indisponibilités de médicaments notifiées", "2 449 en 2025, soit 21 % de moins qu'en 2024 [[afmps]]", "solide"),
 ],
 corps="""
<h2>Une moyenne rassurante, une géographie qui l'est moins</h2>
{{graphique:arope}}
<p>La baisse nationale depuis 2019 est statistiquement significative. Celle entre 2024 et 2025 ne l'est pas [[silc]]. Les personnes peu diplômées ne voient pas leur situation s'améliorer, avec 41,9 % de personnes exposées [[silc-belga]].</p>
<p>À Bruxelles, plus de 55 000 ménages attendent un logement social. Le dénombrement de novembre 2024 recense 9 777 personnes sans chez-soi ou mal logées, environ un quart de plus en deux ans [[vivalis]].</p>
<p>Les chiffres de 2025, repris de nos synthèses de départ sans avoir pu rouvrir la page de Statbel, vont dans le même sens : 33,6 % à Bruxelles, 20,0 % en Wallonie et 11,4 % en Flandre [[statbel-arope]].</p>
<p>Ces enquêtes portent sur les revenus de l'année précédente. L'effet de la réforme du chômage de 2026 n'y apparaît pas encore.</p>

<h2>Pensions : un progrès menacé à long terme</h2>
<p>Les pensionnés sont aujourd'hui moins exposés à la pauvreté que l'ensemble de la population. Le Comité d'étude sur le vieillissement projette toutefois une baisse de 13 % de la pension moyenne relative aux salaires d'ici 2070 [[cev]].</p>

<h2>Invalidité : la moitié de l'histoire</h2>
<p>Le nombre de personnes en invalidité dépasse le demi-million [[invalides]]. L'INAMI montre qu'une grande partie de la hausse récente vient du report de l'âge légal de la pension : les personnes restent plus longtemps dans le système. Corrigée de cet effet, la hausse sur un an tombe de 4,5 % à 1,6 % [[inami]]. Parler d'explosion sans cette correction est trompeur.</p>

<h2>Hôpitaux : 0,1 % de marge</h2>
<p>L'étude MAHA de Belfius porte le résultat courant des hôpitaux généraux à 18 millions d'euros en 2025, soit 0,1 % du chiffre d'affaires. Ils sont 43 % à être en déficit, et l'absentéisme atteint 10,2 % [[maha]]. Le nombre de postes vacants baisse légèrement.</p>

<h2>École : le recul le plus fort n'est pas où on le dit</h2>
{{graphique:pisa}}
<p>Le débat francophone insiste sur la Fédération Wallonie-Bruxelles. En lecture, son score PISA a perdu 15 points entre 2018 et 2025, contre 36 pour la Flandre. Les deux systèmes sont désormais presque à égalité [[pisa-ulg]]. L'écart entre élèves favorisés et défavorisés est de 92 points en Flandre et de 78 en Fédération Wallonie-Bruxelles [[pisa-ulg]].</p>
<p>La Fédération se situe à la moyenne de l'OCDE en sciences et légèrement au-dessus en lecture et en mathématiques. Par rapport à 2022, elle recule en lecture et en mathématiques, et progresse un peu en sciences [[pisa-csc]].</p>
""",
 nuance="""<p>Les transferts sociaux belges restent efficaces, et le taux de pauvreté monétaire de 10,9 % a nettement baissé depuis 2019 [[silc]]. Les médicaments posent moins de problèmes qu'en 2024 : 150 notifications sur 2 449 étaient critiques en 2025 [[afmps]].</p>""",
 inconnu="""<p>Les enquêtes auprès des ménages atteignent mal les personnes sans domicile, sans papiers ou en institution. La pauvreté réelle est donc probablement sous-estimée. PISA repose en Fédération Wallonie-Bruxelles sur 2 819 élèves de 98 écoles [[pisa-ulg]] : un écart de quelques points n'a pas de sens.</p>""",
 debat="""<p>Le gouvernement défend la limitation du chômage comme une incitation au travail. Les CPAS et les syndicats y voient un transfert de charge. Les premières données donnent des arguments aux deux : des retours à l'emploi existent, et ils restent minoritaires [[chomage-libre]].</p>""",
))

PAGES.append(dict(
 slug="justice", nav="Justice et État de droit", titre="Un État condamné qui ne s'exécute pas",
 resume="Les prisons débordent, et l'État laisse impayées une grande partie des astreintes prononcées contre lui. Ce second point est le plus préoccupant : il touche à la valeur même d'une décision de justice.",
 carte="Plus de 13 700 détenus pour 11 000 places en juin 2026, et environ 300 millions d'euros d'astreintes impayées.",
 reperes=[
  ("Détenus en juin 2026", "plus de 13 700 pour 11 000 places [[lpost]]", "solide"),
  ("Détenus dormant au sol", "692 en juin 2026, 593 en octobre [[lpost conteneurs]]", "solide"),
  ("Astreintes impayées par l'État", "environ 300 millions d'euros [[astreintes]]", "discute"),
  ("Exécution des arrêts de Strasbourg", "cinq ans en moyenne [[etat-droit]]", "solide"),
  ("Fusillades à Bruxelles en 2025", "101, soit +10 % en un an [[safe]]", "solide"),
  ("Cocaïne saisie à Anvers", "environ 55 tonnes en 2025, 44 en 2024, plus de 116 en 2023 [[cocaine]]", "solide"),
 ],
 corps="""
<h2>Des prisons en « crise humanitaire »</h2>
<p>L'expression vient du Conseil central de surveillance pénitentiaire, organe indépendant rattaché au Parlement. Il relève pour 2025 un taux d'occupation moyen de 117 % et 1 048 personnes internées détenues en prison, alors qu'elles relèvent de soins psychiatriques [[ccsp]].</p>
<p>Des conteneurs aménagés devaient offrir 300 places en quelques mois. Le calendrier annoncé en octobre 2026 parle désormais de 2029 [[conteneurs]].</p>

<h2>Des jugements sans effet</h2>
<p>L'Avenir estime à environ 300 millions d'euros les astreintes dues pour les prisons, dont plus de 117 millions pour Lantin [[astreintes]]. Le total est une estimation journalistique, fondée sur des dossiers judiciaires.</p>
<p>En avril 2026, la Cour européenne des droits de l'homme a condamné la Belgique à l'unanimité pour le traitement de quatre demandeurs d'asile laissés sans accueil malgré des décisions de justice [[cedh]]. Dans son rapport 2026, la Commission européenne juge que le respect des décisions des tribunaux nationaux par les autorités reste problématique [[etat-droit]].</p>
<p>Les délais s'allongent devant les juridictions administratives : 370 jours en première instance en 2024, contre 288 en 2022. Une affaire civile ou commerciale prend 246 jours [[etat-droit]].</p>

<h2>Narcotrafic : que valent les tonnes saisies ?</h2>
<p>Les saisies à Anvers se sont effondrées en 2024, avant de remonter légèrement en 2025 [[cocaine]]. Les douanes rappellent qu'une saisie mesure autant l'activité des contrôles et les changements de route que le trafic lui-même [[cocaine]].</p>
<p>À Bruxelles, les fusillades ont augmenté de 80 % entre 2022 et 2025 [[safe]]. Un décompte de BX1 fait état de 80 incidents avec coups de feu en 2026 [[tirs26]]. Cette baisse apparente reste à confirmer, car la définition utilisée n'est pas précisée.</p>
<p>En octobre 2025, une juge d'instruction anversoise a publié une lettre ouverte anonyme évoquant un « narco-État » [[narco]]. C'est un témoignage grave venu de l'intérieur, pas une mesure de la corruption.</p>
""",
 nuance="""<p>La Belgique se contrôle en partie elle-même : c'est un organe public indépendant qui documente la surpopulation [[ccsp]]. L'indice de perception de la corruption situe le pays au 21<sup>e</sup> rang mondial, avec 69 points sur 100. Il en avait 77 dix ans plus tôt [[cpi]].</p>""",
 inconnu="""<p>La corruption liée au narcotrafic n'est pas quantifiée dans les sources publiques consultées. L'indice de Transparency International mesure des perceptions d'experts et de dirigeants, pas des faits. Les chiffres sur les prisons changent d'une date à l'autre et selon la définition des places.</p>""",
 debat="""<p>Construire des places, réduire les courtes peines ou sortir les personnes internées des prisons : ces réponses ne s'excluent pas, mais leur coût et leur délai diffèrent. Pour le Conseil de surveillance, la surpopulation « n'est pas une fatalité, mais résulte de choix ». Il demande une remise en question de la politique pénale, et cite l'exécution des courtes peines comme une cause majeure [[ccsp]].</p>""",
))

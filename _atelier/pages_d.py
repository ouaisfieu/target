"""Contenu des pages thématiques ajoutées pour couvrir les synthèses de départ. Syntaxe : voir pages_a.py."""

PAGES = []

PAGES.append(dict(
 slug="epargne", nav="Épargne et banques", titre="Un pays riche dont l'État est endetté",
 resume="L'épargne des ménages et des banques solides expliquent en grande partie pourquoi la dette publique n'a pas provoqué de crise. Ce coussin est réel, mais il est concentré, en partie volatil, et l'État ne peut pas y puiser directement.",
 carte="1 408 milliards d'euros de patrimoine financier net, dont la moitié la moins riche des ménages détient une très petite part.",
 reperes=[
  ("Patrimoine financier net des ménages, juin 2026", "1 408 milliards d'euros [[bnb-patrimoine]]", "solide"),
  ("Part du patrimoine net total des 10 % les plus riches", "54,4 % [[bnb-distrib]]", "solide"),
  ("Part des 50 % les moins riches", "7,7 % [[bnb-distrib]]", "solide"),
  ("Dette des ménages en 2025", "56,5 % du PIB, contre 49,2 % dans la zone euro [[bnb-patrimoine]]", "solide"),
  ("Crédits hypothécaires, juin 2026", "326,7 milliards d'euros [[bnb-patrimoine]]", "solide"),
  ("Dette consolidée du secteur privé en 2025", "147,6 % du PIB, contre 152,5 % un an plus tôt [[bnb-patrimoine]]", "solide"),
 ],
 corps="""
<h2>De quoi est faite cette épargne</h2>
<p>Au 30 juin 2026, les ménages possédaient 1 787,2 milliards d'euros d'actifs financiers et 379,2 milliards de dettes. Les actions non cotées et participations arrivent en tête, avec 420,6 milliards. Suivent les fonds d'investissement (379 milliards), les assurances (313,7 milliards) et les dépôts d'épargne réglementés (309,4 milliards) [[bnb-patrimoine]].</p>
<p>Cette composition nuance l'image du livret d'épargne belge. Une grande partie de la richesse suit les marchés. Au deuxième trimestre 2026, le patrimoine net a gagné près de 70 milliards, dont 62,4 milliards par le seul effet des prix et des taux de change [[bnb-patrimoine]]. Ce qui monte ainsi peut redescendre.</p>

<h2>Une richesse très concentrée</h2>
<p>Il faut posséder au moins 1,16 million d'euros de patrimoine net pour entrer dans les 10 % les plus riches. Ce groupe détient 54,4 % du total, la moitié la moins riche 7,7 % [[bnb-distrib]]. Les deux chiffres ont légèrement reculé sur un an, selon la synthèse A [[doc-a]].</p>
{{graphique:patrimoine}}
<p>Cette répartition pèse sur le débat budgétaire. Les partis qui refusent des coupes uniformes et ceux qui refusent de nouveaux impôts parlent des mêmes données. Le PTB estime par exemple que le patrimoine du 1 % le plus riche a augmenté de 22 milliards d'euros en un an [[ptb-patrimoine]]. C'est le calcul d'un parti à partir de séries de la Banque centrale européenne, et nous ne l'avons pas reproduit.</p>

<h2>Entreprises désendettées, ménages un peu plus endettés</h2>
<p>Les sociétés non financières ont réduit leur dette à 91,1 % du PIB en 2025 [[bnb-patrimoine]], contre 135,7 % en 2016 selon la synthèse A [[doc-a]]. Les ménages suivent le mouvement inverse. Leur endettement augmente légèrement, alors qu'il recule dans la zone euro, et il dépasse la moyenne européenne depuis 2016 [[bnb-patrimoine]].</p>

<h2>Des banques jugées capables d'encaisser un choc</h2>
<p>La Banque nationale estime que le secteur financier peut absorber des chocs dans un contexte très incertain. Elle observe une baisse des risques sur l'immobilier résidentiel. Dans l'immobilier commercial, elle voit des signes de reprise mais aussi des poches de risque persistantes [[fsr]].</p>
<p>Le FMI juge les risques financiers d'ensemble modérés, mais en évolution. Les banques détiennent peu de dette publique belge. Les assureurs en ont davantage, et seraient plus touchés par une hausse brutale des taux belges [[fmi-corps]]. C'est un point important. Dans la crise de 2010-2012, le danger venait du lien entre États et banques nationales. Aujourd'hui, les banques belges détiennent 12 % de la dette publique [[deficit-be]].</p>
""",
 nuance="""<p>La Belgique reste créancière du reste du monde, avec une position extérieure nette d'environ 60 % du PIB [[akt]]. C'est une différence majeure avec les pays qui ont connu une crise de dette. Un pays créancier n'est pas pour autant à l'abri d'une hausse de ses taux.</p>""",
 inconnu="""<p>Les statistiques de patrimoine reposent sur des enquêtes, des comptes nationaux et des estimations. Les très grandes fortunes y sont mal mesurées. Nous n'avons lu que la page de présentation du rapport de stabilité financière, pas le rapport complet.</p>""",
 debat="""<p>Mobiliser l'épargne privée peut vouloir dire plusieurs choses : émettre davantage de dette auprès des particuliers, orienter l'épargne vers l'investissement, ou taxer les patrimoines élevés. Les ménages ne détiennent directement que 0,5 % de la dette publique [[deficit-be]]. La première option a donc une marge, mais elle ne réduit pas le déficit.</p>""",
))

PAGES.append(dict(
 slug="emploi", nav="Emploi", titre="Plein emploi au nord, sous-emploi ailleurs",
 resume="Le taux d'emploi atteint 73 %, loin de l'objectif de 80 %. L'écart entre Régions est connu. Celui entre niveaux de diplôme est trois fois plus grand.",
 carte="Entre diplômés du supérieur et personnes peu qualifiées, l'écart de taux d'emploi atteint 39 points.",
 reperes=[
  ("Taux d'emploi au 3e trimestre 2026", "73 %, pour un objectif de 80 % en 2029 [[emploi-t3]]", "solide"),
  ("Flandre, Wallonie, Bruxelles", "77,2 %, 68,1 % et 65,2 % [[emploi-t3]]", "solide"),
  ("Emploi selon le diplôme, 2e trimestre 2026", "85,4 % pour le supérieur, 46,4 % pour les peu diplômés [[statbel-t2]]", "solide"),
  ("Immigrés nés hors de l'Union", "58,5 % en emploi en 2025, contre 66 % dans l'Union [[immigres]]", "discute"),
  ("Chômage des 15-24 ans", "22,1 % au 3e trimestre 2026 [[emploi-t3]]", "discute"),
  ("Projection pour 2031", "75,2 % [[bfp-budget]]", "discute"),
 ],
 corps="""
<h2>Trois lignes de fracture</h2>
{{graphique:emploi}}
<p><strong>Le diplôme.</strong> Trente-neuf points séparent les diplômés du supérieur des personnes peu diplômées [[statbel-t2]]. Au troisième trimestre, même les diplômés sont touchés : leur taux de chômage passe de 3,7 % à 4,3 % [[emploi-t3]].</p>
<p><strong>La Région.</strong> Douze points séparent la Flandre de Bruxelles [[emploi-t3]]. Bruxelles concentre à la fois beaucoup d'emplois et beaucoup de chômeurs, car une partie des postes est occupée par des navetteurs.</p>
<p><strong>L'origine.</strong> En 2025, 58,5 % des immigrés venus de pays hors Union avaient un emploi, contre 66 % en moyenne européenne [[immigres]]. L'écart est encore plus fort si l'on compte par nationalité, selon la synthèse B [[doc-b]]. Le diplôme, la langue, la reconnaissance des titres et la discrimination jouent. Les sources consultées ne départagent pas ces causes.</p>

<h2>Des emplois vacants et des chômeurs en même temps</h2>
<p>La santé, la construction, l'informatique et l'ingénierie manquent de personnel. La pénurie et le chômage ne s'annulent pas, car ils ne concernent ni les mêmes métiers ni les mêmes lieux.</p>
<p>Le Bureau du Plan ne voit le taux d'emploi monter qu'à 75,2 % en 2031 [[bfp-budget]]. Une grande partie des économies promises par le gouvernement sortant dépendait pourtant de cette hausse.</p>

<h2>Que deviennent les exclus du chômage ?</h2>
<p>De janvier à juillet 2026, près de 119 000 personnes ont perdu leurs allocations en raison de la limitation dans le temps. Un peu moins de 47 000, soit 39,3 %, ont obtenu un revenu d'intégration auprès d'un CPAS. La part est plus élevée en Wallonie (44,6 %) et à Bruxelles (40,8 %) qu'en Flandre (29,1 %) [[chomage-libre]].</p>
<p>Au premier trimestre, le retour à l'emploi allait de 7,5 % à Bruxelles à 10,5 % en Flandre. En Flandre, environ 20 % des exclus sont passés à l'assurance maladie, contre 7 % ailleurs [[chomage-libre]]. Le PS avance un recours au CPAS plus élevé, de 43 %, soit 59 000 personnes [[chomage-ps]].</p>
<p>Une partie du coût se déplace donc du fédéral vers l'aide sociale, en partie communale. Personne ne publie à ce stade la part des personnes qui ne se retrouvent dans aucune de ces catégories.</p>

<h2>Un écart salarial qui persiste entre femmes et hommes</h2>
<p>L'Institut pour l'égalité des femmes et des hommes mesure un écart de 19 % sur les salaires bruts, et de 6,6 % une fois corrigé de la durée du travail. Dans le secteur privé, l'écart corrigé est de 9,7 %, contre 3,8 % dans le public [[iefh]]. La différence entre les deux mesures vient surtout du temps partiel, qui n'est pas toujours choisi.</p>
""",
 nuance="""<p>Le chômage wallon et bruxellois reste élevé, mais le taux d'emploi wallon a progressé d'un demi-point entre le deuxième et le troisième trimestre 2026 [[statbel-t2 emploi-t3]]. Cette variation est dans la marge d'erreur de l'enquête. Le chômage flamand, à 4,9 %, reste bas [[emploi-t3]].</p>""",
 inconnu="""<p>Le bond du chômage des jeunes, de 18,2 % à 22,1 % en un trimestre, repose sur une enquête par échantillon. Il faut attendre pour savoir s'il traduit la réforme, la conjoncture ou la rentrée. Il n'existe pas encore d'évaluation indépendante de la réforme du chômage.</p>""",
 debat="""<p>Le gouvernement sortant misait sur l'incitation financière : allocations limitées dans le temps, écart d'au moins 500 euros entre travail et inactivité [[accord]]. Les syndicats et une partie des CPAS demandent d'abord de l'accompagnement et de la formation. Le FMI demande des politiques actives d'emploi et constate qu'au-delà des allocations, elles restent à définir [[fmi-corps]].</p>""",
))

PAGES.append(dict(
 slug="sante", nav="Pensions et santé", titre="Vieillir coûte plus cher, soigner manque de bras",
 resume="Les soins de santé tirent désormais les dépenses sociales plus que les pensions. Les hôpitaux n'ont presque plus de marge, les infirmiers manquent, et une partie de la population renonce à se soigner.",
 carte="Les hôpitaux généraux ont dégagé 18 millions d'euros en 2025, soit 0,1 % de leur chiffre d'affaires.",
 reperes=[
  ("Dépenses sociales liées à l'âge", "25,7 % du PIB en 2025, 27,2 % en 2050 [[cev]]", "discute"),
  ("Risque de pauvreté des pensionnés", "8,5 % en 2024, contre 15,6 % en 2021 [[cev]]", "solide"),
  ("Personnes en invalidité", "576 643 en 2025 [[invalides]]", "solide"),
  ("Hausse des invalidités 2024-2025, corrigée de l'âge de la pension", "+1,6 %, contre +4,5 % en brut [[inami]]", "solide"),
  ("Résultat courant des hôpitaux généraux 2025", "18 millions d'euros, contre 247 l'année précédente [[maha]]", "solide"),
  ("Infirmiers manquants", "de 25 000 à 30 000, aucune mesure officielle unique [[infirmiers]]", "fragile"),
  ("Report de soins, Belgique francophone", "41 % des personnes interrogées en 2025 [[solidaris]]", "discute"),
 ],
 corps="""
<h2>Pensions : la réforme freine la facture et le niveau de vie relatif</h2>
<p>Le Comité d'étude sur le vieillissement prévoit que les dépenses sociales passent de 25,7 % du PIB en 2025 à 27,2 % en 2050, puis se stabilisent. Entre 2025 et 2070, la santé ajoute 2,1 points et les pensions 0,7. Les autres postes reculent [[cev]].</p>
<p>La contrepartie est explicite. La pension moyenne relative aux salaires baisserait de 13 % d'ici 2070 [[cev]]. Les pensionnés sont aujourd'hui moins exposés à la pauvreté que la moyenne, et cet acquis dépendra des minimums et des adaptations au bien-être.</p>
<p>Les pensions des trois régimes légaux ont coûté 69,5 milliards d'euros en 2025. Le régime public pèse 21,9 milliards, dont 16,4 sont payés directement par le Trésor fédéral, y compris pour des agents des Régions et des Communautés [[pens-oval]]. C'est un angle mort du débat sur les transferts : une entité peut nommer un fonctionnaire dont une autre paiera la pension.</p>

<h2>Invalidité : la moitié de l'histoire</h2>
<p>Plus de 576 000 personnes sont en invalidité, c'est-à-dire en incapacité depuis plus d'un an [[invalides]]. Une grande partie de la hausse récente vient du report de l'âge légal de la pension : les personnes restent plus longtemps dans le système. Corrigée de cet effet, la hausse sur un an tombe de 4,5 % à 1,6 % [[inami]]. Parler d'explosion sans cette correction est trompeur.</p>
{{graphique:invalidite}}
<p>Les troubles mentaux, dont la dépression et l'épuisement professionnel, sont la première cause [[invalides]]. La réponse politique a surtout porté sur le contrôle. La Cour des comptes n'a pas reçu la justification de l'hypothèse centrale, selon laquelle 3 % des bénéficiaires quitteraient le régime chaque année. L'économie attendue du suivi médical en 2029 a déjà été revue de 868,8 à 670,8 millions d'euros [[cdc-malades]].</p>

<h2>Une facture de soins qui augmente plus vite que l'économie</h2>
<p>Le budget de l'assurance soins de santé atteint 46,8 milliards d'euros en 2026, avec 471 millions d'économies [[inami-budget]]. Le Bureau du Plan projette une hausse des dépenses nettes de 37,7 à 48,6 milliards entre 2025 et 2035, à politique inchangée. Les plus de 65 ans expliquent les deux tiers de cette hausse [[bfp-sante]].</p>
<p>Les médicaments passeraient à eux seuls de 7 à 10,4 milliards, soit 49 % de plus [[bfp-sante]]. En pharmacie, 25 substances coûtent 1,37 milliard d'euros, soit 36 % de la dépense pour 19 % des volumes [[cbip]].</p>

<h2>Hôpitaux et soignants : une capacité sous tension</h2>
<p>L'étude MAHA de Belfius porte le résultat courant des hôpitaux généraux à 18 millions d'euros en 2025, soit 0,1 % du chiffre d'affaires. Ils sont 43 % à être en déficit, et l'absentéisme atteint 10,2 % [[maha]].</p>
<p>La Belgique compte 216 645 infirmiers autorisés à exercer. En 2021, près d'un tiers des personnes habilitées ne travaillaient pas dans les soins. L'estimation de 25 000 à 30 000 infirmiers manquants additionne des postes vacants et des normes d'encadrement jugées plus sûres [[infirmiers]]. Elle mesure donc un écart à un idéal autant qu'un manque immédiat.</p>

<h2>Renoncer à se soigner</h2>
<p>En Wallonie et à Bruxelles, 41 % des personnes interrogées par Solidaris ont reporté au moins un soin en un an pour des raisons financières, contre 32 % en 2015 et 48 % en 2019. Le taux atteint 60 % dans les familles monoparentales et 47 % chez les étudiants [[solidaris]]. L'enquête vient d'une mutualité et porte sur un peu plus de 1 000 personnes.</p>
""",
 nuance="""<p>Les pénuries de médicaments notifiées ont reculé de 21 % en 2025, à 2 449, dont 150 critiques [[afmps]]. Le nombre de postes vacants dans les hôpitaux baisse légèrement [[maha]]. Le report de soins reste sous son niveau de 2019 [[solidaris]].</p>""",
 inconnu="""<p>Le coût du vieillissement varie du simple au triple selon les hypothèses de productivité et le périmètre, comme l'explique la page <a href="finances.html">Finances</a>. Nous n'avons pas trouvé de mesure nationale du report de soins qui inclue la Flandre avec la même méthode. L'effet de la chaleur de 2026 sur les hôpitaux n'est pas documenté.</p>""",
 debat="""<p>L'OCDE demande une réforme des soins et de la prise en charge de longue durée [[ocde26]]. Le débat porte sur la place de l'hôpital, sur le prix des médicaments et sur la prévention. Pour l'invalidité, certains misent sur le contrôle, d'autres sur les conditions de travail. Les données de l'INAMI sur la santé mentale donnent du poids aux seconds, sans invalider les premiers.</p>""",
))

PAGES.append(dict(
 slug="ecole", nav="École", titre="Le recul scolaire le plus fort n'est pas où on le dit",
 resume="La Belgique reste autour de la moyenne de l'OCDE, au prix d'écarts sociaux importants. En lecture, la Flandre a perdu plus de points que la Fédération Wallonie-Bruxelles depuis 2018.",
 carte="En lecture, la Flandre perd 36 points depuis 2018, la Fédération Wallonie-Bruxelles 15. Les deux sont presque à égalité.",
 reperes=[
  ("Lecture, PISA 2025", "467 en Flandre, 466 en Fédération Wallonie-Bruxelles [[pisa-ulg]]", "solide"),
  ("Évolution en lecture depuis 2018", "-36 points en Flandre, -15 en Fédération [[pisa-ulg]]", "solide"),
  ("Écart entre élèves favorisés et défavorisés", "92 points en Flandre, 78 en Fédération [[pisa-ulg]]", "solide"),
  ("Mathématiques et sciences en Fédération", "467 et 482, moyenne OCDE 463 et 482 [[pisa-csc]]", "solide"),
  ("Recul en Fédération depuis 2018", "28 points en mathématiques, 15 en lecture, 3 en sciences [[glatigny]]", "solide"),
 ],
 corps="""
<h2>Ce que montre PISA 2025</h2>
{{graphique:pisa}}
<p>Le débat francophone insiste sur la Fédération Wallonie-Bruxelles. En lecture, son score a perdu 15 points entre 2018 et 2025, contre 36 pour la Flandre. Les deux systèmes sont désormais presque à égalité [[pisa-ulg]]. En sciences, la Flandre garde une avance de 14 points, avec 496 contre 482 [[pisa-cahier]].</p>
<p>La Fédération se situe à la moyenne de l'OCDE en sciences et légèrement au-dessus en lecture et en mathématiques. Par rapport à 2022, elle recule en lecture et en mathématiques, et progresse un peu en sciences [[pisa-csc]].</p>

<h2>Le même résultat, trois récits</h2>
<p>Le MR, parti de la ministre francophone de l'Éducation, parle d'un recul qui justifie ses réformes [[pisa-mr]]. La ministre veut « casser la spirale négative » [[glatigny]]. La revue de l'enseignement catholique francophone y voit au contraire les premiers fruits du Pacte d'excellence, et souligne que l'écart avec la Flandre se réduit [[entrees-libres]].</p>
<p>Ces lectures sont compatibles avec les chiffres. L'écart se réduit surtout parce que la Flandre baisse plus vite. Aucune n'établit l'effet d'une réforme précise : PISA photographie des élèves de 15 ans, dont la scolarité a commencé dix ans plus tôt.</p>

<h2>L'inégalité, plus stable que le niveau</h2>
<p>L'écart entre élèves favorisés et défavorisés équivaut à 92 points en Flandre et à 78 en Fédération [[pisa-ulg]]. Il dépasse de loin l'écart entre Communautés. Une moyenne correcte peut donc cacher un système qui trie fortement ses élèves.</p>
<p>Cette inégalité a une suite sur le marché du travail, où le taux d'emploi varie de 39 points selon le diplôme [[statbel-t2]]. La page <a href="emploi.html">Emploi</a> développe ce point.</p>

<h2>Climat de classe et motivation</h2>
<p>En Fédération Wallonie-Bruxelles, 27,6 % des élèves jugent que l'école a été une perte de temps, contre 23,9 % dans l'OCDE [[pisa-cahier]]. Les enseignants y consacreraient 21 minutes sur 100 à la discipline, contre 9 en Estonie [[pisa-mr]]. Cette seconde donnée vient de l'enquête TALIS, citée par un parti qui a choisi le point de comparaison le plus défavorable.</p>
""",
 nuance="""<p>En sciences, la Fédération Wallonie-Bruxelles obtient exactement la moyenne de l'OCDE, et la Flandre la dépasse nettement [[pisa-cahier]]. Le recul n'est pas propre à la Belgique : les moyennes de l'OCDE baissent aussi.</p>""",
 inconnu="""<p>PISA repose en Fédération Wallonie-Bruxelles sur 2 819 élèves de 98 écoles [[pisa-ulg]]. Un écart de quelques points n'a pas de sens. L'enquête ne mesure ni les métiers techniques, ni la seconde langue nationale, ni la pénurie d'enseignants, que nous n'avons pas pu documenter avec une source commune aux deux Communautés.</p>""",
 debat="""<p>Côté francophone, les réformes portent sur un test diagnostique en quatrième primaire, un seuil de réussite relevé à 60 % et une heure de mathématiques en plus en première secondaire [[glatigny]]. Relever une exigence peut tirer le niveau vers le haut, ou augmenter les redoublements. Les sources lues ne permettent pas de trancher.</p>""",
))

PAGES.append(dict(
 slug="infrastructures", nav="Port, rail et ponts", titre="Un carrefour qui s'use",
 resume="L'économie belge dépend de quelques passages : le port d'Anvers-Bruges, des canaux, des ponts et un réseau ferré saturé près des quais. En 2025, un seul pont effondré a suffi à perturber la navigation entre Anvers, Bruxelles et Charleroi.",
 carte="232 jours d'interruption de navigation en 2025 sur l'axe Anvers-Bruxelles-Charleroi.",
 reperes=[
  ("Trafic du port d'Anvers-Bruges en 2025", "266,5 millions de tonnes, -4,1 % [[port25]]", "discute"),
  ("Même port, neuf premiers mois de 2026", "-0,8 % [[port]]", "solide"),
  ("Trafic du port de Bruxelles en 2025", "-13,6 %, et -21,6 % pour le transit [[port-bxl]]", "solide"),
  ("Interruption de navigation en 2025", "232 jours sur l'axe Anvers-Bruxelles-Charleroi [[port-bxl]]", "solide"),
  ("Ouvrages d'art wallons aux défauts très importants", "environ 40 sur 5 661 [[ponts]]", "solide"),
  ("Budget wallon pour les ouvrages d'art", "plus de 400 millions d'euros sur cinq ans [[ponts]]", "solide"),
 ],
 corps="""
<h2>Anvers-Bruges : une baisse, plusieurs mesures</h2>
<p>Le port annonce 266,5 millions de tonnes en 2025 [[port25]]. Eurostat en compte 234 millions, avec un recul de plus de 4 %, le plus fort des dix grands ports de l'Union. Le port explique l'écart par la façon de peser les conteneurs [[europost]]. La direction est la même, le niveau diffère.</p>
<p>Les vracs, solides et liquides, reculent de plus de 12 %, alors que le tonnage des conteneurs augmente de 0,4 % [[ports-corridors]]. Les 25 jours d'actions sociales de 2025 ont coûté environ 2,4 millions de tonnes, soit un point de trafic [[port25]]. Les grèves n'expliquent donc qu'environ un cinquième de la baisse, selon notre calcul.</p>
<p>L'année 2026 est moins sombre. Le recul se limite à 0,8 % sur neuf mois, et le troisième trimestre est le meilleur depuis fin 2020 pour les conteneurs. Mais ce sont les conteneurs vides qui progressent, de 11,7 %, tandis que les pleins baissent [[port]].</p>

<h2>Le premier et le dernier kilomètre du rail</h2>
<p>Le port veut doubler le transport ferroviaire. Il reconnaît que l'infrastructure proche des quais est limitée et que la livraison des wagons est trop fragmentée. Le doublement et l'électrification de la ligne 11, ainsi qu'un nouveau faisceau de huit voies, sont prévus [[railport]]. En attendant, chaque incident renvoie des marchandises vers des routes déjà encombrées.</p>

<h2>Un pont tombe, un axe s'arrête</h2>
<p>L'effondrement du pont de l'autoroute E42/A15 à Houdeng, ajouté à des travaux, a contribué à 232 jours d'interruption de navigation en 2025. Le trafic de transit du port de Bruxelles a chuté de 21,6 % [[port-bxl]]. Le reste de la baisse vient surtout du ralentissement de la construction.</p>
<p>La voie d'eau évite environ 505 000 trajets de camions par an autour de la capitale [[port-bxl]]. Une panne du canal se transforme donc en trafic routier.</p>

<h2>La facture de l'entretien différé</h2>
<p>La Wallonie gère 5 661 ouvrages d'art. Environ 40 présentent des défauts très importants. Son effort passe de 57 millions d'euros en 2025 à 88 millions par an dès 2027. Une enquête de la RTBF affirme que certains ouvrages très dégradés restent ouverts [[ponts]].</p>
{{graphique:entretien}}
<h2>Des ponts et des quais pour les alliés</h2>
<p>En cas de crise, des renforts de l'OTAN passeraient par les ports belges. La Défense y réserve 250 millions d'euros [[hns-flows]]. Les documents C et D relèvent qu'aucune évaluation publique ne dit si les ouvrages et le rail suivraient [[doc-c doc-d]]. L'état des ponts devient ainsi une question de défense, ce qui peut aider à les financer ou servir à changer l'ordre des priorités civiles.</p>

<h2>Le coût des bouchons</h2>
<p>La Commission européenne estime le coût de la congestion routière à 5,3 milliards d'euros en 2024 [[ce-pays]]. Il s'agit d'une valeur du temps perdu et des nuisances, pas d'une dépense réelle.</p>
""",
 nuance="""<p>Le port reste le deuxième d'Europe [[europost]], avec une part de marché de 29,3 % dans sa zone de concurrence [[port25]]. Les investissements dans les conteneurs et le rail sont engagés. L'état moyen des ponts wallons ne se déduit pas des 40 cas les plus graves, qui représentent moins de 1 % du parc.</p>""",
 inconnu="""<p>Nous n'avons pas trouvé d'inventaire des ponts comparable, avec les mêmes catégories, pour les trois Régions et le rail. La part du fret ferroviaire n'est pas documentée ici par une source récente. Les ports décrivent eux-mêmes leurs résultats, avec leurs propres conventions.</p>""",
 debat="""<p>Entretenir l'existant ou étendre la capacité ? L'extension des terminaux à conteneurs, la modernisation du rail et la réfection des ponts se disputent des moyens limités, à des niveaux de pouvoir différents. L'entretien a moins de visibilité politique que l'inauguration.</p>""",
))

PAGES.append(dict(
 slug="pollutions", nav="Pollutions et risques industriels", titre="Des polluants éternels, une facture disputée",
 resume="Autour de l'usine 3M de Zwijndrecht, la contamination aux PFAS est mesurée dans le sang des riverains. La question ouverte n'est plus son existence, mais qui paie, jusqu'où nettoyer et ce qu'il adviendra d'un site industriel qui pourrait fermer.",
 carte="Environ 1 400 riverains poursuivent 3M en justice. L'usine est à l'arrêt contrôlé depuis décembre 2026.",
 reperes=[
  ("Riverains testés en 2021", "environ 800, dont plus de la moitié au-dessus du seuil pour le PFOS [[daardaar]]", "solide"),
  ("Accord entre 3M et la Flandre", "571 millions d'euros [[daardaar]]", "solide"),
  ("Riverains en procès contre 3M", "environ 1 400, à 20 000 euros de provision chacun [[pfas-proces]]", "solide"),
  ("Emplois restants sur le site", "plus de 200, licenciement collectif annoncé [[pfas-standby]]", "solide"),
  ("Sites Seveso en Wallonie", "107, dont 54 de seuil haut, fin 2020 [[seveso]]", "discute"),
 ],
 corps="""
<h2>Zwijndrecht : ce qui est établi</h2>
<p>En 2021, environ 800 riverains ont été testés. Plus de la moitié dépassaient le seuil pour le PFOS, un des composés de cette famille. Certains dépassaient 700 microgrammes par litre, pour un seuil d'alerte de 20. Une campagne plus large, ouverte en 2023, a invité 70 000 personnes dans un rayon de cinq kilomètres [[daardaar]].</p>
<p>La pollution est donc démontrée dans les corps. Les effets sur la santé de chaque personne le sont beaucoup moins. Une enquête repérait des retards de croissance ou de puberté chez des adolescents [[daardaar]], mais une association dans un groupe ne prouve pas la cause d'une maladie donnée.</p>

<h2>Des normes qui changent d'un facteur trente</h2>
<p>En 2020, l'agence flamande des déchets recommandait un maximum de 20 nanogrammes de PFOS par kilo et par jour. Une semaine plus tard, l'Autorité européenne de sécurité des aliments fixait 0,63 nanogramme pour quatre PFAS réunis, soit environ trente fois moins [[daardaar]]. Un sol jugé acceptable un jour ne l'était plus le suivant.</p>
{{graphique:norme_pfas}}
<p>Ce décalage a eu un coût public. Le Conseil d'État a suspendu en avril 2022 les chantiers de l'Oosterweel, la grande liaison routière d'Anvers, faute de permis pour évacuer les terres contaminées [[daardaar]].</p>

<h2>Qui paie ?</h2>
<p>La Flandre a obtenu de 3M un engagement de 571 millions d'euros [[daardaar]]. Un juge de paix avait déjà accordé en 2023 une provision de 2 000 euros à une famille. Depuis, environ 1 400 riverains ont porté l'affaire en justice, pour près de 28 millions d'euros de provision au total [[pfas-proces]].</p>
<p>En novembre 2026, 3M a annoncé un licenciement collectif. En décembre, l'entreprise a placé ses activités en arrêt contrôlé, dans l'attente d'une dérogation flamande sur ses émissions. Elle affirme que ce n'est pas une fermeture [[pfas-standby]]. Si le site ferme, la dépollution, prévue sur plusieurs années, dépendra d'une entreprise qui n'y produit plus.</p>

<h2>Au-delà d'Anvers</h2>
<p>Des organisations menées par ClientEarth ont saisi le Comité européen des droits sociaux en juillet 2026. Elles reprochent à la Belgique de ne pas protéger sa population face aux PFAS. Une décision sur la recevabilité est attendue en 2027 [[clientearth]]. C'est une accusation, pas un constat judiciaire.</p>
<p>L'usage dépasse une seule usine. Environ 8 330 tonnes de PFAS auraient été utilisées en Belgique en 2022, selon un parti politique qui ne permet pas de remonter facilement à la source [[pfas-tonnes]].</p>

<h2>Les sites Seveso, un risque classique</h2>
<p>Fin 2020, la Wallonie comptait 107 sites où un accident pourrait avoir des conséquences graves, dont 54 de seuil haut. Ils se concentrent sur l'axe Haine, Sambre et Meuse, près des villes [[seveso]]. Le même axe a été touché par les inondations de 2021. Le croisement des deux risques mériterait une étude que nous n'avons pas trouvée.</p>
""",
 nuance="""<p>La production de PFAS à Zwijndrecht est arrêtée depuis 2023-2024 [[pfas-standby]]. La source active est donc coupée, même si la pollution des sols et des eaux demeure. Les sites Seveso sont déclarés et soumis à des inspections communes de l'État fédéral et de la Région [[seveso]].</p>""",
 inconnu="""<p>Aucun décompte national à jour des sites Seveso n'a été trouvé, et la donnée wallonne a six ans. Le coût complet de la dépollution n'est pas connu. Le nombre de zones contaminées varie selon les cartes et les seuils retenus.</p>""",
 debat="""<p>Interdire l'ensemble des PFAS, ou seulement les usages non essentiels ? L'industrie fait valoir l'absence de substituts pour certains produits. Les associations répondent que le coût du nettoyage retombe sur la collectivité. Le principe du pollueur-payeur est admis par tous, son application se joue au tribunal.</p>""",
))

PAGES.append(dict(
 slug="criminalite", nav="Narcotrafic et police", titre="Le port, la rue et ce que l'on compte",
 resume="Anvers est une porte d'entrée majeure de la cocaïne en Europe, et les fusillades bruxelloises ont augmenté de 80 % en trois ans. Mais presque tous les chiffres disponibles mesurent l'activité des services autant que celle des trafiquants.",
 carte="101 fusillades à Bruxelles en 2025. La fusion des six zones de police est votée, attaquée en justice et attendue pour 2028.",
 reperes=[
  ("Cocaïne saisie à Anvers", "environ 55 tonnes en 2025, 44 en 2024, plus de 116 en 2023 [[cocaine]]", "solide"),
  ("Conteneurs à risque scannés en 2025", "72 500, pour un objectif de 350 000 à 400 000 [[douanes]]", "discute"),
  ("Fusillades à Bruxelles en 2025", "101, soit +10 % en un an et +80 % depuis 2022 [[safe]]", "solide"),
  ("Vols avec violence clôturés à Bruxelles", "près de quatre sur cinq sans poursuites, pour motif technique [[safe]]", "solide"),
  ("Fusion des zones de police bruxelloises", "votée le 13 mai 2026, à réaliser avant 2028 [[fusion]]", "solide"),
 ],
 corps="""
<h2>Que valent les tonnes saisies ?</h2>
<p>Les saisies à Anvers se sont effondrées en 2024, avant de remonter en 2025 [[cocaine]]. Les douanes rappellent qu'une saisie mesure autant les contrôles et les changements de route que le trafic lui-même [[cocaine]]. Une baisse peut signifier moins de drogue, ou une drogue mieux cachée.</p>
{{graphique:cocaine}}
<p>La capacité de contrôle donne un repère plus stable. Les douanes ont scanné 72 500 conteneurs à risque en 2025, contre 45 000 en 2023. C'est environ un cinquième de l'objectif [[douanes]]. Même atteint, cet objectif ne couvrirait qu'une petite partie des millions de conteneurs qui passent par le port.</p>

<h2>Bruxelles : la violence visible et le reste</h2>
<p>La police a enregistré 101 fusillades en 2025 [[safe]]. Pour 2026, BX1 fait état de 80 incidents avec coups de feu [[tirs26]]. Cette baisse apparente reste à confirmer, car la définition utilisée n'est pas précisée.</p>
<p>La réponse pénale suit mal. Sur 3 345 affaires de vol avec violence ou menace clôturées par le parquet de Bruxelles en 2025, près de quatre sur cinq l'ont été sans poursuites pour un motif technique, comme un auteur inconnu ou des preuves insuffisantes [[safe]].</p>

<h2>Six zones de police, bientôt une</h2>
<p>La Chambre a voté la fusion le 13 mai 2026. Elle doit être réalisée avant le 1er janvier 2028. Plusieurs communes ont saisi la Cour constitutionnelle, qui a déjà déclaré irrecevables les recours de deux zones. Il manque un élément central : la réforme de la norme de financement ne peut pas être adoptée sans gouvernement de plein exercice [[fusion]].</p>
<p>Le budget de transition est de 65 millions d'euros sur cinq ans selon le Brussels Governance Monitor [[fusion]]. La synthèse A, qui citait un communiqué du MR, retenait 55 millions [[doc-a]].</p>

<h2>Des militaires dans les gares</h2>
<p>Depuis avril 2026, des militaires sont déployés dans des gares et des métros bruxellois. Ils étaient une trentaine au départ et une cinquantaine depuis la prolongation de septembre [[bgm-secu]]. Des criminologues prévoient un simple déplacement du trafic. Un syndicat militaire craint d'affaiblir une armée déjà très sollicitée [[rubicon]]. Nous n'avons pas trouvé d'évaluation de son effet.</p>

<h2>Corruption : beaucoup d'alertes, peu de mesures</h2>
<p>En octobre 2025, une juge d'instruction anversoise a publié une lettre ouverte anonyme évoquant un « narco-État » [[narco]]. C'est un témoignage grave venu de l'intérieur, pas une mesure. L'indice de perception de la corruption situe la Belgique au 21e rang mondial avec 69 points sur 100, contre 77 dix ans plus tôt [[cpi]].</p>

<h2>Le trafic peut-il servir un État hostile ?</h2>
<p>L'hypothèse est sérieuse : des États recrutent des personnes au passé criminel pour des missions ponctuelles [[egmont-drones]]. Un port où l'on achète déjà des complicités faciliterait un sabotage ou un repérage. Mais aucune affaire belge connue ne relie un réseau de la cocaïne à un service étranger, ce que le document C reconnaît [[doc-c]]. Lutter contre la corruption portuaire se justifie sans cet argument.</p>
""",
 nuance="""<p>La hausse des saisies de 2025 ne ramène pas au record de 2023 [[cocaine]]. La définition d'une fusillade est large et n'implique pas toujours un blessé. Rapporter toute la criminalité au trafic de drogue serait aussi une erreur : les vols et les violences ont d'autres causes.</p>""",
 inconnu="""<p>Le volume réel de cocaïne qui traverse le port n'est pas connu. L'infiltration criminelle dans les entreprises portuaires, les douanes ou la justice n'est pas quantifiée dans les sources publiques. Les chiffres bruxellois dépendent du nombre de plaintes et de la présence policière.</p>""",
 debat="""<p>Faut-il scanner plus, juger mieux ou agir sur la consommation ? Les partisans de la fusion policière y voient la fin d'un émiettement. Les bourgmestres opposés craignent une perte de proximité. Les acteurs de la santé rappellent que l'usage de crack progresse et relève aussi du soin [[safe]].</p>""",
))

PAGES.append(dict(
 slug="numerique", nav="Cyber et numérique", titre="Des lois en avance, des administrations en retard",
 resume="La Belgique a transposé tôt la directive européenne sur la cybersécurité, mais la plupart des entités fédérales risquent de manquer l'échéance. Une fragilité plus discrète s'y ajoute : les services publics dépendent de quelques fournisseurs américains.",
 carte="588 incidents signalés en neuf mois de 2026. Plus de sept institutions publiques sur dix utiliseraient chaque jour le cloud de Microsoft.",
 reperes=[
  ("Incidents cyber signalés", "372 en 2024, 556 en 2025, 588 de janvier à septembre 2026 [[cyber-bt]]", "discute"),
  ("Rançongiciels en 2025", "105, en légère baisse [[ccb]]", "solide"),
  ("Entités belges touchées par une fuite de données", "au moins 47 en 2026, au 24 octobre [[fuites]]", "discute"),
  ("Conformité NIS2 des entités fédérales", "échéance d'avril 2027 probablement manquée par la plupart [[nis2]]", "solide"),
  ("Institutions publiques utilisant le cloud Microsoft", "plus de 7 sur 10, selon un groupe de réflexion [[cloud]]", "fragile"),
  ("Organisations déclarant dépendre de technologies étrangères", "74 %, dont 30 % ont une stratégie de sortie [[iweps]]", "discute"),
 ],
 corps="""
<h2>Que mesure la hausse des incidents ?</h2>
<p>Les signalements augmentent nettement. Une part de cette hausse peut venir de l'obligation de notifier, étendue par la loi NIS2, et la source ne permet pas de séparer les deux effets [[cyber-bt]]. Le détail aide : les compromissions de comptes ont doublé en 2025, alors que les rançongiciels ont légèrement reculé [[ccb]].</p>
{{graphique:cyber}}
<p>Les fuites de données donnent un autre signal. L'Echo en a recensé au moins 47 entre janvier et le 24 octobre 2026, dans des communes, des hôpitaux et des entreprises [[fuites]]. Le Centre pour la cybersécurité en comptait 40 pour toute l'année 2025, mais les deux relevés n'ont pas la même méthode. La comparaison est donc fragile.</p>

<p>Les attaques revendiquées par des groupes pro-russes ont un autre but. En janvier 2024, elles ont visé les sites de la Chancellerie, de la Chambre et du Sénat [[doc-c]]. Elles cherchent surtout à être vues, et se distinguent en cela des vols de données.</p>

<h2>Décembre 2026 : un fournisseur tombe, ses clients suivent</h2>
<p>Un recensement privé compte 34 attaques rendues publiques en Belgique en décembre 2026, contre 14 en novembre [[fmcyber]]. Le SPF Finances a annoncé un vol de données touchant environ 600 000 personnes, dont 27 000 avec adresse ou numéro de compte [[spf-fin]].</p>
<p>Le mécanisme compte plus que la liste. Une intrusion chez bpost a atteint des clients de bol, et une autre chez Yotpo a exposé ceux d'IKEA. Sur 156 attaques recensées, 49 sont passées par un fournisseur [[fmcyber]]. Aucune attaque belge de cette liste n'y est attribuée à un État. La société qui tient ce relevé vend des services de sécurité, mais elle publie sa liste.</p>

<h2>NIS2 : la règle est là, les moyens moins</h2>
<p>La Cour des comptes juge la plupart des entités fédérales mal préparées à l'échéance du 18 avril 2027. Toutes n'ont pas de feuille de route formelle, le financement pluriannuel est incertain et les spécialistes manquent [[nis2]].</p>
<p>Les entreprises ont aussi des retards simples à combler. Sur 250 sociétés interrogées en juillet 2025, neuf sur dix avaient un antivirus, mais moins de la moitié utilisait la double authentification [[ccb-enquete]]. Or une grande organisation bien protégée reste exposée par ses fournisseurs.</p>
<p>L'échéance d'avril 2027 est aussi plus souple qu'il n'y paraît. Selon le document D, une entité essentielle en retard pourrait présenter un plan de rattrapage jusqu'en avril 2028 [[doc-d]]. L'information vient de portails spécialisés, et nous ne l'avons pas confirmée auprès de l'autorité.</p>

<h2>Une dépendance que la panne rend visible</h2>
<p>Les 12 et 13 novembre 2026, les services Microsoft 365 ont été interrompus pendant environ 24 heures pour des clients de plusieurs pays. L'IWEPS y voit un signe de la vulnérabilité des entreprises et des États face à des services surtout américains [[iweps]]. L'incident venait d'un défaut technique, pas d'une attaque.</p>
<p>Selon un groupe de réflexion cité par la presse spécialisée, plus de sept institutions publiques belges sur dix utilisent chaque jour le cloud de Microsoft. Le gouvernement flamand a signé début 2025 un contrat de 10 000 licences pour son assistant d'intelligence artificielle [[cloud]].</p>
<p>La question est aussi juridique. Un centre de données situé à Bruxelles mais exploité par une société américaine reste soumis au droit américain. Proximus, retenu en 2026 pour le cloud des institutions européennes, atteint le niveau 2 sur l'échelle européenne de souveraineté, soit le minimum exigé. Son offre repose en partie sur Google Cloud [[cloud]].</p>

<p>La même question se pose pour les télécoms. Vers 2020, le gouvernement a exclu les fournisseurs jugés à risque du cœur des réseaux 5G et limité leur part à 35 % ailleurs [[5g]]. Aucun bilan public du retrait n'a été trouvé, ni par les documents C et D, ni par nous.</p>

<h2>Sous la mer du Nord</h2>
<p>Des câbles de données, des gazoducs et des câbles électriques traversent la zone belge. Depuis avril 2024, un pacte de sécurité lie la Belgique et cinq pays riverains [[mer-nord]]. Nous ne détaillons ni tracés ni points d'atterrissement. La surveillance des navires est traitée à la page <a href="mer-du-nord.html">Mer du Nord et gaz</a>.</p>
""",
 nuance="""<p>Les attaques par déni de service sont restées stables en 2025, avec 63 cas [[ccb]]. Le règlement européen sur les données limite depuis septembre 2025 les frais de changement de fournisseur, et les interdira à partir du 12 janvier 2027 [[iweps]]. La dépendance peut donc diminuer, à condition que des solutions de rechange existent.</p>""",
 inconnu="""<p>Les incidents non signalés sont par définition inconnus. Beaucoup de chiffres sur la cybersécurité viennent d'entreprises qui vendent de la protection. Nous avons écarté leurs projections. L'inventaire des logiciels et contrats dont dépend l'État fédéral n'est pas public.</p>""",
 debat="""<p>Les offres dites souveraines coûteraient de 20 à 30 % de plus, avec moins de fonctions [[cloud]]. Certains plaident pour une préférence européenne dans les marchés publics. D'autres jugent plus réaliste d'exiger des plans de sortie et des copies de secours. Les deux approches demandent d'abord de savoir de quoi l'on dépend.</p>""",
))

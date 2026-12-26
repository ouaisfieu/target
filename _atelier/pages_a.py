"""Contenu des pages thématiques, première partie.

Syntaxe des citations : [[id]] ou [[id1 id2]], identifiants de sources.py.
Niveaux de solidité : solide | discute | fragile
"""

PAGES = []

PAGES.append(dict(
 slug="gouvernance", nav="Gouvernance", titre="Décider à cinq, décider trop tard",
 resume="Le gouvernement fédéral est tombé le 12 décembre 2026 faute d'accord budgétaire. La fragilité ne tient pas à la crise elle-même, fréquente en Belgique, mais au fait qu'elle suspend des décisions que d'autres risques rendent urgentes.",
 carte="Le fédéral est en affaires courantes depuis le 12 décembre 2026. Bruxelles a mis vingt mois à former un gouvernement.",
 reperes=[
  ("Démission du gouvernement De Wever acceptée par le Roi", "12 décembre 2026 [[tle rtbf-crise]]", "solide"),
  ("Effort budgétaire en discussion à l'horizon 2029", "environ 10 milliards d'euros [[rtbf-crise reuters]]", "solide"),
  ("Formation du gouvernement bruxellois après le 9 juin 2024", "environ 20 mois, contre 5 semaines en Wallonie et 4 mois en Flandre [[bgm]]", "solide"),
  ("Transferts versés par la Flandre", "de 4,2 à 8,5 milliards d'euros par an selon la méthode [[bnb-regions sas-truyts]]", "discute"),
 ],
 corps="""
<h2>Une chute racontée comme un accident, préparée depuis l'été</h2>
<p>La chronologie publiée par la RTBF montre une dégradation lente. En juillet 2026, le comité de monitoring relève l'effort nécessaire à au moins 7,7 milliards d'euros pour 2029, contre 4,9 milliards en mars. Le gouvernement se fixe alors 10 milliards et reporte les choix à la rentrée. Le Roi refuse une première démission début novembre. Les négociations finales échouent dans la nuit du 11 au 12 décembre [[rtbf-crise]].</p>
<p>Le désaccord porte sur la répartition de l'effort. Le MR veut limiter les nouvelles recettes. Vooruit demande une contribution plus forte des hauts revenus et le maintien de l'indexation [[tle]]. Les Engagés refusent des coupes dans les soins de santé [[rtbf-crise]]. Il s'agit donc d'un conflit de priorités, pas seulement d'un défaut de méthode.</p>
<p>Le 17 décembre, le Premier ministre démissionnaire a lancé la procédure de révision de la Constitution. L'adoption d'une déclaration de révision dissoudrait les Chambres, mais aucune date d'élection n'est fixée [[rtbf-crise]]. Des constitutionnalistes discutent de cet usage de la procédure et de l'étendue réelle des affaires courantes, notamment pour le dossier nucléaire [[circ]].</p>

<h2>Ce que l'attente bloque concrètement</h2>
<ul>
<li>L'effort budgétaire de 10 milliards n'est pas compris dans les projections de la Banque nationale, faute de décision [[bnb-proj]].</li>
<li>La reprise des activités nucléaires d'Engie par l'État est suspendue. Les parties prolongent leur lettre d'intention jusqu'au 30 juin 2027 [[nuc-moustique]].</li>
<li>Le financement pluriannuel de la cybersécurité fédérale reste flou, selon la Cour des comptes [[nis2]].</li>
</ul>

<h2>Le fédéralisme, facteur de risque ou bouc émissaire ?</h2>
<p>Plusieurs évaluations indépendantes convergent sur un point : la dispersion des compétences ralentit la réponse aux risques transversaux. Le CERAC l'écrit pour le climat [[bcra]]. La Commission européenne la relève pour le budget et note que la Belgique était, jusqu'à récemment, le seul pays de l'Union sans planification budgétaire nationale pluriannuelle [[ce-pays]].</p>
<p>Cela ne prouve pas qu'un État plus centralisé, ou au contraire plus régionalisé, ferait mieux. La Wallonie et la Flandre ont formé leur gouvernement en quelques semaines ou quelques mois dans le même système [[bgm]]. L'argument institutionnel sert aussi des projets politiques opposés, et ce site ne tranche pas entre eux.</p>

<h2>Les transferts entre Régions : un chiffre par méthode</h2>
<p>Les deux synthèses de départ de ce site affirment qu'aucune estimation n'est disponible. Il en existe au moins deux. La Banque nationale évalue la contribution annuelle moyenne de la Flandre à 4,2 milliards d'euros et celle de Bruxelles à environ 3 milliards, sur la période 2010-2021 [[bnb-regions]]. Willem Sas et Tom Truyts arrivent à 8,5 milliards pour la Flandre et 2,9 milliards pour Bruxelles autour de 2023 [[sas-truyts]].</p>
<p>Les périodes et les conventions diffèrent. Citer un seul de ces montants sans sa méthode revient souvent à choisir un camp.</p>
""",
 nuance="""<p>Les crises gouvernementales longues ne sont pas nouvelles : la formation de 2010-2011 a duré 541 jours [[reuters]], et les 239 jours de 2024-2025 n'arrivent qu'au troisième rang fédéral [[crisp]]. Un responsable belge cité par Reuters assure qu'un gouvernement en affaires courantes maintient les positions déjà prises au niveau européen [[reuters]]. Le risque se situe surtout dans l'accumulation des reports.</p>""",
 inconnu="""<p>Nous n'avons pas trouvé de mesure du coût économique propre aux affaires courantes. La confiance des citoyens dans les institutions est mal couverte ici : l'enquête 2026 de l'OCDE existe, mais ses chiffres belges n'étaient pas lisibles avec nos outils.</p>""",
 debat="""<p>Trois pistes reviennent dans le débat : une règle budgétaire contraignante entre entités, des délais imposés pour former un gouvernement, une nouvelle réforme de l'État. Chacune déplace du pouvoir, et suppose donc un accord que la crise actuelle rend difficile.</p>""",
))

PAGES.append(dict(
 slug="finances", nav="Finances", titre="Une dette qui monte sans décision nouvelle",
 resume="Le déficit atteint 5,2 % du PIB en 2025 et la dette 108,1 %. Les institutions s'accordent sur la direction, moins sur l'ampleur : pour la seule année 2026, leurs prévisions vont de 4,7 % à 5,2 % du PIB.",
 carte="Déficit de 5,2 % du PIB en 2025 et dette à 108,1 %. Les prévisions pour 2026 divergent d'un demi-point.",
 reperes=[
  ("Déficit public 2025", "33,4 milliards d'euros, soit 5,2 % du PIB [[icn]]", "solide"),
  ("Dette publique fin 2025", "692,8 milliards d'euros, soit 108,1 % du PIB [[icn]]", "solide"),
  ("Charges d'intérêts 2025", "14,5 milliards d'euros, soit 2,3 % du PIB [[icn]]", "solide"),
  ("Déficit 2026", "4,7 % (BNB) ou 5,2 % (Commission) [[bnb-proj ce-prev]]", "discute"),
  ("Dette détenue hors de Belgique fin 2025", "63 % [[deficit-be]]", "discute"),
  ("Notes de l'État", "AA- (S&amp;P), A+ (Fitch), A1 (Moody's), perspectives stables [[ratings]]", "solide"),
 ],
 corps="""
<h2>D'où vient le déficit</h2>
<p>Fin 2025, la dette belge était la quatrième de l'Union européenne en proportion du PIB [[eurostat-dette]].</p>
<p>L'État fédéral porte 23,8 des 33,4 milliards de déficit, les Communautés et Régions 9 milliards, les pouvoirs locaux moins d'un milliard. La sécurité sociale affiche un léger excédent de 375 millions [[icn]]. Ce dernier chiffre trompe s'il est lu seul, car le fédéral finance une partie de la sécurité sociale par dotation.</p>
<p>La Banque nationale juge les déficits insoutenables à long terme à tous les niveaux de pouvoir, sauf au niveau local. Bruxelles est dans la situation la plus tendue : sa dette atteint environ 370 % de ses recettes disponibles et dépasserait 500 % en 2030 au rythme actuel [[bnb-rapport]]. Le Bureau du Plan qualifie le risque à moyen terme d'« élevé » pour la Wallonie, Bruxelles et la Communauté française, et de « modéré » pour la Flandre [[bfp-regions]].</p>

<h2>Trois prévisions, trois hypothèses</h2>
{{graphique:deficit}}
<p>La Banque nationale (décembre 2026) prévoit une baisse temporaire à 4,7 % en 2026, puis une remontée à 6,4 % en 2029 [[bnb-proj]]. La Commission (novembre) voit 5,2 % en 2026 et 5,7 % en 2028 [[ce-prev]]. Le Bureau du Plan (février) tablait sur 4,9 % en 2026 et 6,3 % en 2031 [[bfp-budget]].</p>
<p>Les trois suivent une logique de politique inchangée : elles n'intègrent que les mesures décidées ou assez détaillées. Ce sont des avertissements, pas des prédictions. La Banque nationale précise qu'avec l'effort de 10 milliards en discussion, le déficit se stabiliserait autour de 5 % en 2029 [[bnb-proj]]. Son gouverneur évoque un ajustement d'environ 25 milliards sur cinq ans pour revenir à 3 % [[libre-gouv]].</p>

<h2>Ce que la chute du gouvernement a changé</h2>
<p>Le premier jour de cotation après la démission, le taux belge à dix ans a dépassé 4 % en séance [[rendement]]. Reuters note que les taux belges montaient alors que d'autres baissaient en Europe [[reuters]]. L'écart avec la France restait de 38 points de base en faveur de la Belgique [[rendement]]. La réaction est donc réelle mais contenue, et nous n'avons pas de recul suffisant pour parler de tendance.</p>
<p>Fitch, S&amp;P et Moody's ont confirmé leurs notes entre octobre et novembre 2026, avant la démission [[ratings]]. S&amp;P et Moody's avaient abaissé la leur en avril [[moodys sp]].</p>

<h2>Le vieillissement : 1,5 ou 4,7 points de PIB ?</h2>
<p>Le Comité d'étude sur le vieillissement chiffre le coût budgétaire à 1,5 point de PIB entre 2025 et 2070, réforme des pensions comprise [[cev]]. La Commission européenne retient 4,7 points d'ici 2070, contre 1,3 pour l'Union, et estime que le projet de réforme en compenserait 1,3 [[ce-pays]]. Les périmètres et les hypothèses de productivité diffèrent. Le Comité lui-même arrive à 3,3 points si la productivité progresse de 0,9 % au lieu de 1,1 % par an [[cev]].</p>
""",
 nuance="""<p>La Commission ne juge pas nécessaire un examen approfondi de la Belgique pour déséquilibres macroéconomiques en 2027 [[alerte]]. Elle maintient aussi la suspension de la procédure pour déficit excessif, en partie grâce aux dérogations liées à la défense [[pde]].</p>
<p>Les ménages détiennent 1 408 milliards d'euros de patrimoine financier net [[bnb-patrimoine]]. Ce coussin est très inégalement réparti : 10 % des ménages possèdent 54,4 % du patrimoine net total, la moitié la moins riche 7,7 % [[bnb-distrib]]. Le présenter comme une réserve de l'État serait une erreur.</p>""",
 inconnu="""<p>La part de dette détenue à l'étranger provient d'Eurostat, repris par un site citoyen que nous n'avons pas pu recouper. Une obligation détenue par un fonds luxembourgeois peut y compter comme étrangère, même si l'épargnant final est belge. Les notes d'agences sont des opinions, produites par des entreprises privées rémunérées pour cela.</p>""",
 debat="""<p>Le FMI recommande de réduire les dépenses courantes et les dépenses fiscales, et de faire participer les Régions et Communautés à l'ajustement [[fmi]]. La Cour des comptes doute du rendement de plusieurs mesures du budget 2026, dont la lutte contre la fraude et les retours à l'emploi, selon une synthèse de presse [[cdc-budget]]. Le dosage entre impôts et économies reste un choix politique.</p>""",
))

PAGES.append(dict(
 slug="euroclear", nav="Euroclear", titre="Euroclear, un risque européen logé à Bruxelles",
 resume="Euroclear Bank détient 202 milliards d'euros d'avoirs russes sanctionnés, près d'un tiers du PIB belge. L'exposition est unique par sa taille. Sa probabilité de se transformer en perte reste, elle, impossible à chiffrer.",
 carte="202 milliards d'euros d'avoirs russes immobilisés dans une seule société bruxelloise, face à 9,2 milliards de fonds propres.",
 reperes=[
  ("Avoirs russes sanctionnés, fin juin 2026", "202 milliards d'euros [[euroclear]]", "solide"),
  ("Part du bilan d'Euroclear Bank", "202 sur 241 milliards, soit 84 % [[euroclear]]", "solide"),
  ("Rapport au PIB belge de 2025", "environ 32 %, calcul propre [[euroclear icn]]", "solide"),
  ("Fonds propres durs d'Euroclear", "environ 9,2 milliards d'euros [[euroclear]]", "solide"),
  ("Condamnation prononcée à Moscou", "plus de 18 000 milliards de roubles [[bankinglaw]]", "solide"),
 ],
 corps="""
<h2>Immobilisés, pas confisqués</h2>
<p>Depuis février 2022, l'Union interdit toute opération sur les réserves de la Banque centrale de Russie. La Russie reste propriétaire des avoirs. Seuls les bénéfices exceptionnels tirés de leur placement sont versés à l'Ukraine, soit environ 8 milliards d'euros après le cinquième versement, le 3 août 2026 [[bankinglaw]].</p>
<p>Le 12 décembre 2025, le règlement européen 2025/2600 a rendu l'interdiction de transfert vers la Russie illimitée dans le temps. L'idée d'un prêt gagé sur ces avoirs a été écartée. Le Conseil européen a préféré, le 18 décembre 2025, un emprunt commun de 90 milliards pour 2026 et 2027 [[bankinglaw]].</p>

<h2>Où se situe le danger</h2>
<ul>
<li><strong>Juridique.</strong> Un tribunal de Moscou a condamné Euroclear en mai 2026 et l'appel a été rejeté en juillet. Euroclear conteste la compétence de ce tribunal [[euroclear]]. La Banque centrale de Russie attaque aussi le règlement européen devant le Tribunal de l'Union [[bankinglaw]].</li>
<li><strong>Financier.</strong> Les frais directs liés aux sanctions atteignent 233 millions d'euros sur les neuf premiers mois de 2026, dont 162 millions de provisions pour des litiges en Russie [[kyiv]].</li>
<li><strong>Politique.</strong> La Belgique héberge le risque d'une décision européenne. Elle a demandé des garanties sur le partage des pertes lors du débat sur le prêt adossé aux avoirs [[bankinglaw]].</li>
</ul>
<p>Le contraste entre 202 milliards d'avoirs et 9,2 milliards de fonds propres explique la demande belge de garanties. Il ne signifie pas qu'une perte de 202 milliards soit plausible : ces avoirs ont pour contrepartie une dette envers leur propriétaire russe, et ne sont pas l'argent d'Euroclear.</p>

<h2>Attention au chiffre de 185 milliards</h2>
<p>L'une des deux synthèses de départ retient 185 milliards, l'autre 202. Le premier montant circulait en 2025. Le second est celui publié par Euroclear pour fin juin 2026 et porte sur l'ensemble des avoirs russes sanctionnés [[euroclear]]. Nous retenons le second.</p>
""",
 nuance="""<p>Fitch a confirmé la note AA d'Euroclear, avec perspective stable, et le ratio de fonds propres durs avoisine 55 % [[euroclear]]. En dehors de la Russie, l'activité progresse, avec plus de 45 000 milliards d'euros de titres en conservation [[euroclear]].</p>""",
 inconnu="""<p>Aucune source consultée ne chiffre la probabilité d'une perte pour l'État belge. Le contenu exact d'éventuelles garanties européennes n'est pas public. Les données financières viennent d'Euroclear, partie au litige.</p>""",
 debat="""<p>La Commission avait proposé de prêter à l'Ukraine les liquidités immobilisées, à rembourser seulement si la Russie paie des réparations. Cette option n'a pas été adoptée [[bankinglaw]]. Le statu quo évite d'avoir à trancher la question de la propriété, mais il laisse le risque juridique concentré sur une seule société.</p>""",
))

PAGES.append(dict(
 slug="securite", nav="Sécurité", titre="Menaces hybrides : entre alerte et brouillard",
 resume="Bruxelles héberge l'OTAN et l'Union européenne, ce qui en fait une cible d'espionnage documentée. Le sabotage, lui, reste surtout une menace annoncée. Le niveau de préparation est le point le plus vérifiable, et il est insuffisant.",
 carte="La plupart des administrations fédérales risquent de manquer l'échéance cyber d'avril 2027, selon la Cour des comptes.",
 reperes=[
  ("Dépenses militaires 2025, norme OTAN", "2,0 % du PIB [[sipri otan-bt]]", "solide"),
  ("Dépenses militaires 2025, comptes européens", "1,4 % du PIB [[ouvalargent]]", "discute"),
  ("Hausse réelle des dépenses en 2025", "environ 59 % [[sipri]]", "solide"),
  ("Incidents cyber signalés", "372 en 2024, 556 en 2025, 588 de janvier à septembre 2026 [[cyber-bt]]", "discute"),
  ("Conformité NIS2 des entités fédérales", "échéance d'avril 2027 probablement manquée par la plupart [[nis2]]", "solide"),
 ],
 corps="""
<h2>Ce que disent les services de renseignement</h2>
<p>La Sûreté de l'État décrit une menace hybride russe en hausse depuis 2022 et le recours à des exécutants occasionnels, pour l'instant sur des tâches mineures. Elle précisait en janvier 2026 que la Belgique avait été épargnée par les sabotages physiques graves [[vsse]].</p>
<p>Sur les drones de l'automne 2025, sa prudence mérite d'être soulignée. Beaucoup de signalements étaient de fausses alertes, et le lien des cas réels avec une campagne russe était encore à l'enquête [[vsse]]. L'une des synthèses de départ présente ce lien comme rapporté par des sources de défense : il est rapporté, il n'est pas établi.</p>
<p>Le 24 décembre 2026, l'OCAM a relevé temporairement le niveau de menace pour certains sites industriels du secteur militaire. Des sources anonymes citées par la presse désignent la Russie, ce que les autorités n'ont pas confirmé [[sgrs]].</p>
<p>La menace terroriste persiste sous une forme plus diffuse. En 2025, environ un tiers des dossiers de projets d'attentat impliquaient des mineurs [[vsse]].</p>

<h2>Cybersécurité : que mesure la hausse ?</h2>
<p>Les signalements augmentent nettement. Une part de cette hausse peut venir de l'obligation de notifier, étendue par la loi NIS2, et la source ne permet pas de séparer les deux effets [[cyber-bt]]. Le détail aide : les compromissions de comptes ont doublé en 2025, alors que les rançongiciels ont légèrement reculé, à 105 cas [[ccb]].</p>
<p>La Cour des comptes juge la plupart des entités fédérales mal préparées. Toutes n'ont pas de feuille de route formelle, le financement pluriannuel est incertain et les spécialistes manquent [[nis2]].</p>

<h2>Défense : deux chiffres exacts pour une même année</h2>
<p>La Belgique est à 2,0 % du PIB selon l'OTAN et à 1,4 % selon les comptes européens. L'écart vient surtout du calendrier : l'Europe compte le matériel à la livraison, l'OTAN au paiement [[ouvalargent]]. Le gouvernement prévoit de rester à 2 % jusqu'en 2029 [[vrt-def]].</p>
<p>L'objectif allié pour 2035 est de 3,5 % en dépenses militaires strictes. Il faudrait environ 1,5 point de PIB supplémentaire [[otan-bt]], soit près de 10 milliards d'euros par an au PIB de 2025 (calcul propre).</p>
""",
 nuance="""<p>L'évaluation nationale des risques présentée en 2024 place les menaces hybrides, la désinformation, l'ingérence et l'espionnage en tête de 118 risques examinés. Elle juge les vagues de chaleur probables mais d'impact comparativement faible [[bnra]]. L'été 2026 invite à relire ce classement : la <a href="climat.html">chaleur</a> a causé près de 3 000 décès supplémentaires [[chaleur-en]]. C'est un jugement d'experts, pas un relevé de dommages.</p>""",
 inconnu="""<p>Par nature, une partie des faits est classifiée. Les services de renseignement ont une expertise réelle et aussi un intérêt à ce que la menace soit prise au sérieux. Nous n'avons volontairement pas repris les noms des entreprises menacées ni la localisation d'infrastructures sensibles, bien qu'ils soient publics.</p>""",
 debat="""<p>Faut-il financer la défense par l'impôt, par la dette ou par des économies ailleurs ? Le débat porte aussi sur la définition des 1,5 % de dépenses « connexes » de l'OTAN, qui peut inclure des ponts, des réseaux ou la cybersécurité.</p>""",
))

PAGES.append(dict(
 slug="economie", nav="Économie et emploi", titre="L'industrie recule, l'emploi se divise",
 resume="La croissance reste faible, la chimie perd des emplois et le chômage des jeunes a bondi à l'automne. Le « handicap salarial », souvent cité comme cause principale, a disparu selon la mesure légale. Son calcul reste contesté de tous côtés.",
 carte="Chômage des jeunes à 22,1 % au troisième trimestre 2026. Douze points d'écart d'emploi entre la Flandre et Bruxelles.",
 reperes=[
  ("Croissance 2026", "0,8 % (BNB) ou 0,7 % (Commission) [[bnb-proj ce-prev]]", "solide"),
  ("Inflation 2026 et 2027", "3,7 % puis 3,8 % [[bnb-proj]]", "solide"),
  ("Taux d'emploi au 3e trimestre 2026", "73 % ; Flandre 77,2 %, Wallonie 68,1 %, Bruxelles 65,2 % [[emploi-t3]]", "solide"),
  ("Chômage des 15-24 ans", "22,1 %, contre 18,2 % au trimestre précédent [[emploi-t3]]", "discute"),
  ("Coin fiscal, célibataire au salaire moyen", "52,5 % du coût du travail, le plus élevé de l'OCDE [[coin]]", "solide"),
  ("Écart salarial depuis 1996, mesure légale", "-1,0 à -1,1 % [[cce]]", "discute"),
 ],
 corps="""
<h2>La chimie, point de bascule</h2>
<p>Le secteur chimique a perdu 2 100 emplois en 2025. Le bénéfice cumulé des entreprises serait passé de 12,4 à 3 milliards d'euros en un an, selon une analyse de GraydonCreditsafe pour De Standaard [[chimie-bt]]. Il emploie encore un peu moins de 43 000 personnes [[chimie-bt]].</p>
<p>Le port d'Anvers-Bruges donne un signal plus partagé. Le trafic a baissé de 4,1 % en 2025, dont environ un point lié aux grèves [[port25]]. Sur neuf mois en 2026, il ne recule plus que de 0,8 %, et le troisième trimestre est le meilleur depuis fin 2020 pour les conteneurs. Mais ce sont les conteneurs vides qui progressent, de 11,7 %, tandis que les pleins baissent [[port]].</p>

<h2>Énergie, index, coûts : une transmission mesurable</h2>
<p>La Banque nationale prévoit une hausse de l'indice-santé de 4,4 % en 2027 et, la même année, une hausse des coûts salariaux horaires de 4,4 % [[bnb-proj]]. L'indexation transmet donc le choc énergétique aux salaires. Elle protège aussi en partie les ménages : malgré elle, leur pouvoir d'achat recule de 1,4 % en 2026 [[bnb-proj]].</p>

<h2>Le handicap salarial, une bataille de formules</h2>
<p>Le Conseil central de l'économie estime que le coût salarial belge aura progressé de 1,0 à 1,1 % de moins que chez les voisins depuis 1996. Les syndicats parlent de près de 5 %. La fédération patronale FEB évoque un handicap d'environ 10 % en niveau en 2024 [[cce]]. L'un mesure une évolution, l'autre un niveau : les deux peuvent être exacts, et servent des conclusions opposées.</p>

<h2>Que deviennent les exclus du chômage ?</h2>
<p>De janvier à juillet 2026, près de 119 000 personnes ont perdu leurs allocations en raison de la limitation dans le temps. Un peu moins de 47 000, soit 39,3 %, ont obtenu un revenu d'intégration auprès d'un CPAS. Au premier trimestre, le retour à l'emploi allait de 7,5 % à Bruxelles à 10,5 % en Flandre [[chomage-libre]].</p>
<p>Une partie du coût se déplace donc du fédéral vers l'aide sociale, en partie communale. Ces chiffres précoces ne disent rien des trajectoires à deux ou trois ans. Le PS avance un taux plus élevé de recours au CPAS, 43 %, soit 59 000 personnes [[chomage-ps]].</p>
""",
 nuance="""<p>Le solde courant est presque à l'équilibre selon la Banque nationale (-0,2 % du PIB) et légèrement négatif selon la Commission (-0,8 %) [[bnb-proj ce-prev]]. Les synthèses de départ parlaient de déficits de 1,3 % à 2,0 %, fondés sur des estimations plus anciennes. La recherche des entreprises atteint 3,36 % du PIB [[ce-pays]].</p>""",
 inconnu="""<p>Le bond du chômage des jeunes repose sur un trimestre et sur une enquête par échantillon. Il faut attendre pour savoir s'il traduit la réforme du chômage, la conjoncture ou la rentrée. Les chiffres sur la chimie viennent d'études sectorielles qui n'ont pas toutes le même périmètre.</p>""",
 debat="""<p>Baisser le coin fiscal fait consensus, son financement non. L'indexation automatique était l'un des points de rupture du gouvernement : Vooruit voulait la maintenir [[tle]]. Elle renchérit le travail à court terme et amortit la perte de pouvoir d'achat. Ces deux effets sont réels, et le débat porte sur leur poids respectif.</p>""",
))

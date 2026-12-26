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
{{graphique:effort}}
<p>Le désaccord porte sur la répartition de l'effort. Le MR veut limiter les nouvelles recettes. Vooruit demande une contribution plus forte des hauts revenus et le maintien de l'indexation [[tle]]. Les Engagés refusent des coupes dans les soins de santé [[rtbf-crise]]. Il s'agit donc d'un conflit de priorités, pas seulement d'un défaut de méthode.</p>
<p>Le 17 décembre, le Premier ministre démissionnaire a lancé la procédure de révision de la Constitution. L'adoption d'une déclaration de révision dissoudrait les Chambres, mais aucune date d'élection n'est fixée [[rtbf-crise]]. Des constitutionnalistes discutent de cet usage de la procédure et de l'étendue réelle des affaires courantes, notamment pour le dossier nucléaire [[circ]].</p>

<h2>Un accord qui portait déjà sa contradiction</h2>
<p>L'accord de la coalition Arizona, de plus de 200 pages, voulait ramener le déficit de l'État fédéral et de la sécurité sociale sous 3 % du PIB d'ici 2030. Il ajoutait un refinancement de la Défense et promettait une contribution juste des « épaules les plus larges » [[accord]]. Cinq partis pouvaient y lire cinq priorités différentes.</p>
<p>Une partie des recettes reposait en outre sur des effets futurs. Dès juin 2025, Fitch jugeait que le plan ne corrigeait que partiellement les déséquilibres et attendait un déficit proche de 5 % à moyen terme [[fitch25]].</p>

<h2>Quatre sorties possibles</h2>
<ul>
<li><strong>Recoller la coalition</strong>, au moins sur le budget. La confiance entre partenaires est très abîmée.</li>
<li><strong>Remplacer Vooruit</strong> par Anders et un député indépendant. Cette majorité aurait 76 sièges, soit exactement le minimum. Selon la synthèse A, le CD&amp;V et la N-VA n'y sont pas favorables [[doc-a]].</li>
<li><strong>Gouverner en minorité</strong>, avec un soutien à trouver texte par texte.</li>
<li><strong>Voter plus tôt.</strong> BX1 juge un scrutin en mars 2027 plus probable que les autres dates [[bx1-scenarios]].</li>
</ul>
<p>Le politologue Dave Sinardet estime qu'après des élections, le pays pourrait rester une année en affaires courantes [[reuters]]. Le nouveau gouvernement n'agirait alors qu'en 2028, juste avant l'échéance budgétaire de 2029.</p>

<h2>Ce que l'attente bloque concrètement</h2>
<ul>
<li>L'effort budgétaire de 10 milliards n'est pas compris dans les projections de la Banque nationale, faute de décision [[bnb-proj]].</li>
<li>La reprise des activités nucléaires d'Engie par l'État est suspendue. Les parties prolongent leur lettre d'intention jusqu'au 30 juin 2027 [[nuc-moustique]].</li>
<li>La norme de financement de la future police bruxelloise unique ne peut pas être adoptée [[fusion]].</li>
<li>L'achat de onze avions F-35 supplémentaires, pour près de 4 milliards d'euros selon le président du CD&amp;V, reste en suspens. Celui-ci demande une lecture stricte des affaires courantes [[f35]].</li>
<li>Le financement pluriannuel de la cybersécurité fédérale reste flou, selon la Cour des comptes [[nis2]].</li>
</ul>

<h2>Le fédéralisme, facteur de risque ou bouc émissaire ?</h2>
<p>Plusieurs évaluations indépendantes convergent sur un point : la dispersion des compétences ralentit la réponse aux risques transversaux. Le CERAC l'écrit pour le climat [[bcra]]. La Commission européenne la relève pour le budget et note que la Belgique était, jusqu'à récemment, le seul pays de l'Union sans planification budgétaire nationale pluriannuelle [[ce-pays]].</p>
<p>Cela ne prouve pas qu'un État plus centralisé, ou au contraire plus régionalisé, ferait mieux. La Wallonie et la Flandre ont formé leur gouvernement en quelques semaines ou quelques mois dans le même système [[bgm]]. L'argument institutionnel sert aussi des projets politiques opposés, et ce site ne tranche pas entre eux.</p>

<h2>Bruxelles, la crise dans la crise</h2>
<p>La Région bruxelloise a formé son gouvernement vingt mois après les élections [[bgm]]. Elle promet l'équilibre budgétaire en 2029, à 80 % par des économies. Elle annonce en même temps des allègements fiscaux [[dpr-bxl]].</p>
<p>Les désaccords n'ont pas disparu avec la formation. En octobre 2026, deux ministres socialistes ont quitté une réunion du gouvernement à propos de 131 millions d'euros destinés au logement social. Le renouvellement des conseils d'administration des organismes régionaux est resté bloqué jusqu'à l'été [[inst-bxl]]. La capitale cumule ainsi la dette régionale la plus lourde, la pauvreté la plus élevée et la gouvernance la plus fragmentée.</p>

<h2>Une dégradation que les agences ont notée</h2>
<p>Fitch a abaissé la note belge en juin 2025, en jugeant la position budgétaire du pays structurellement affaiblie [[fitch25]]. Moody's a invoqué la qualité des institutions pour abaisser la note en avril 2026 [[moodys]]. Ces avis viennent d'agences privées. Ils expriment une confiance autant qu'ils mesurent un fait.</p>

<h2>Les transferts entre Régions : un chiffre par méthode</h2>
<p>Les deux synthèses générales de départ affirment qu'aucune estimation n'est disponible. Il en existe au moins deux. La Banque nationale évalue la contribution annuelle moyenne de la Flandre à 4,2 milliards d'euros et celle de Bruxelles à environ 3 milliards, sur la période 2010-2021 [[bnb-regions]]. Willem Sas et Tom Truyts arrivent à 8,5 milliards pour la Flandre et 2,9 milliards pour Bruxelles autour de 2023 [[sas-truyts]].</p>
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

<p>Le problème est ancien. Entre 1995 et 2025, les comptes publics n'ont été en excédent que trois fois, en 2001, 2006 et 2007 [[deficit-dette]]. La faible charge d'intérêts des années 2010 a masqué cette habitude, que la remontée des taux rend de nouveau visible.</p>

<h2>Trois prévisions, trois hypothèses</h2>
{{graphique:deficit}}
<p>La Banque nationale (décembre 2026) prévoit une baisse temporaire à 4,7 % en 2026, puis une remontée à 6,4 % en 2029 [[bnb-proj]]. La Commission (novembre) voit 5,2 % en 2026 et 5,7 % en 2028 [[ce-prev]]. Le Bureau du Plan (février) tablait sur 4,9 % en 2026 et 6,3 % en 2031 [[bfp-budget]].</p>
<p>Les trois suivent une logique de politique inchangée : elles n'intègrent que les mesures décidées ou assez détaillées. Ce sont des avertissements, pas des prédictions. La Banque nationale précise qu'avec l'effort de 10 milliards en discussion, le déficit se stabiliserait autour de 5 % en 2029 [[bnb-proj]]. Son gouverneur évoque un ajustement d'environ 25 milliards sur cinq ans pour revenir à 3 % [[libre-gouv]].</p>

<p>L'OCDE avertit que la dette pourrait atteindre 117 % du PIB d'ici 2030 si la hausse des dépenses militaires et du vieillissement n'est pas compensée [[defense-bnb]]. Nous citons ce chiffre à travers la presse économique, sans avoir pu ouvrir l'étude.</p>

<h2>L'effet boule de neige</h2>
<p>Quand le taux moyen payé sur la dette dépasse la croissance du PIB en valeur, la dette augmente toute seule en proportion du PIB. La Belgique s'en approche sans disposer d'un excédent pour compenser. En 2025, son déficit hors intérêts était déjà proche de 2,9 % du PIB, selon notre calcul [[icn]].</p>
<p>Le taux moyen de la dette fédérale était encore de 2,01 % fin 2025, mais les nouveaux emprunts à long terme coûtaient 3,12 % [[bda]]. L'écart entre ces deux chiffres est la hausse déjà programmée. Les charges d'intérêts passeraient d'environ 14 milliards en 2025 à 27,5 milliards en 2031, selon une projection du Bureau du Plan citée par la synthèse A [[doc-a]]. Nous n'avons pas retrouvé ce chiffre à la source.</p>

<h2>Un refinancement étalé, qui se raccourcit</h2>
<p>La durée de vie moyenne de la dette fédérale est passée de 10,38 à 9,98 ans en 2025. Elle reste au-dessus du plancher que l'Agence de la Dette se fixe, soit 9,25 ans. L'État doit rembourser en moyenne 30,7 milliards d'euros par an pendant cinq ans, avec un pic de 39,6 milliards en 2028 [[bda]].</p>
<p>Cette structure protège : une hausse des taux n'agit que sur la part à renouveler. Elle retarde l'effet, elle ne l'annule pas.</p>

<h2>Des notes très différentes selon les entités</h2>
<p>Moody's attribue en avril 2026 la même note, A1, au fédéral et à la Flandre. La Communauté française reçoit A3 et la Wallonie Baa1. Pour la Communauté française, l'agence cite des déficits répétés et une faible marge de manœuvre. Elle compte aussi sur une intervention fédérale en cas de difficulté [[moodys-regions]]. La dette des uns est donc, en partie, garantie implicitement par les autres.</p>

<h2>Un plan d'économies difficile à chiffrer</h2>
<p>L'accord de gouvernement attendait plus des deux tiers de l'effort de réformes structurelles, dont le rendement est incertain [[accord]]. La Cour des comptes, citée par Fitch, voyait un risque élevé que ces économies indirectes soient surestimées [[fitch25]]. Des économistes de l'Université de Namur calculent que l'État fédéral pourrait respecter sa norme européenne de dépenses et dépasser pourtant de plus de 20 milliards d'euros, en 2029, le déficit prévu. Il échapperait alors sans doute aux sanctions, malgré des comptes dégradés [[unamur]].</p>
<p>La règle elle-même est instable. La Commission recense 43 changements fiscaux en Belgique en 2025, contre 14 en moyenne dans l'Union. Elle estime que l'écart entre la TVA due et la TVA perçue atteint environ 12 %, soit 2,5 points de plus que la moyenne européenne. Ce dernier chiffre porte sur 2023 [[kom0630]].</p>

<h2>Ce que la chute du gouvernement a changé</h2>
<p>Le premier jour de cotation après la démission, le taux belge à dix ans a dépassé 4 % en séance [[rendement]]. Reuters note que les taux belges montaient alors que d'autres baissaient en Europe [[reuters]]. L'écart avec la France restait de 38 points de base en faveur de la Belgique [[rendement]]. La réaction est donc réelle mais contenue, et nous n'avons pas de recul suffisant pour parler de tendance.</p>
<p>Fitch, S&amp;P et Moody's ont confirmé leurs notes entre octobre et novembre 2026, avant la démission [[ratings]]. S&amp;P et Moody's avaient abaissé la leur en avril [[moodys sp]].</p>

<h2>Le vieillissement : 1,5 ou 4,7 points de PIB ?</h2>
<p>Le Comité d'étude sur le vieillissement chiffre le coût budgétaire à 1,5 point de PIB entre 2025 et 2070, réforme des pensions comprise [[cev]]. La Commission européenne retient 4,7 points d'ici 2070, contre 1,3 pour l'Union, et estime que le projet de réforme en compenserait 1,3 [[ce-pays]]. Les périmètres et les hypothèses de productivité diffèrent. Le Comité lui-même arrive à 3,3 points si la productivité progresse de 0,9 % au lieu de 1,1 % par an [[cev]].</p>
""",
 nuance="""<p>La Commission ne juge pas nécessaire un examen approfondi de la Belgique pour déséquilibres macroéconomiques en 2027 [[alerte]]. Elle maintient aussi la suspension de la procédure pour déficit excessif, en partie grâce aux dérogations liées à la défense [[pde]].</p>
<p>Les ménages détiennent 1 408 milliards d'euros de patrimoine financier net [[bnb-patrimoine]]. Ce coussin est très inégalement réparti : 10 % des ménages possèdent 54,4 % du patrimoine net total, la moitié la moins riche 7,7 % [[bnb-distrib]]. Le présenter comme une réserve de l'État serait une erreur, comme l'explique la page <a href="epargne.html">Épargne et banques</a>.</p>""",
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
{{graphique:euroclear}}
<ul>
<li><strong>Juridique.</strong> Un tribunal de Moscou a condamné Euroclear en mai 2026 et l'appel a été rejeté en juillet. Euroclear conteste la compétence de ce tribunal [[euroclear]]. La Banque centrale de Russie attaque aussi le règlement européen devant le Tribunal de l'Union [[bankinglaw]].</li>
<li><strong>Financier.</strong> Les frais directs liés aux sanctions atteignent 233 millions d'euros sur les neuf premiers mois de 2026, dont 162 millions de provisions pour des litiges en Russie [[kyiv]].</li>
<li><strong>Politique.</strong> La Belgique héberge le risque d'une décision européenne. Elle a demandé des garanties sur le partage des pertes lors du débat sur le prêt adossé aux avoirs [[bankinglaw]].</li>
</ul>
<p>Le contraste entre 202 milliards d'avoirs et 9,2 milliards de fonds propres explique la demande belge de garanties. Il ne signifie pas qu'une perte de 202 milliards soit plausible : ces avoirs ont pour contrepartie une dette envers leur propriétaire russe, et ne sont pas l'argent d'Euroclear.</p>

<h2>Le risque de liquidité, moins visible</h2>
<p>Une garantie européenne ne vaut que si elle peut être activée immédiatement. Or un dépositaire central règle des transactions chaque jour. Une perte juridique contestée pendant des années n'aurait pas le même effet qu'une obligation de payer un lundi matin. C'est l'un des arguments d'Euroclear contre le prêt adossé aux avoirs, selon la synthèse A [[doc-a]].</p>

<h2>Les investisseurs privés, un front parallèle</h2>
<p>La banque centrale russe n'est pas la seule à agir. L'Institut Veblen recense 28 procédures ou menaces d'arbitrage liées aux sanctions, pour au moins 62 milliards de dollars dans le monde. Plusieurs investisseurs russes visent la Belgique pour des avoirs bloqués chez Euroclear [[veblen]]. Ces procédures passent par des traités d'investissement anciens et se plaident souvent sans publicité. L'institut milite contre ce type d'arbitrage, ce qui oriente sa présentation.</p>

<h2>Le coût politique du refus</h2>
<p>En bloquant le prêt en décembre 2025, la Belgique s'est protégée et exposée à la fois. Trois auteurs publiés par l'European Policy Centre proposent depuis de transférer tout le compte russe vers un dépositaire contrôlé par l'Union, avec une indemnité éventuelle pour la Belgique [[epc]]. Le pays perdrait un risque, et avec lui un moyen de peser dans la négociation.</p>

<h2>Un an après le compromis</h2>
<p>Le prêt européen de 90 milliards a été débloqué en avril 2026, quand la Hongrie a levé son veto [[hongrie]]. Le document C le présente encore comme bloqué [[doc-c]]. L'argent ne vient pas des avoirs russes, ce qui repousse la question sans la fermer.</p>
<p>Un autre point faible est belge. En septembre 2026, le Conseil d'État a mis en doute le pouvoir de l'administrateur général de la Trésorerie d'accorder des dérogations au gel. Une loi du 15 juillet avait tenté de confirmer ce pouvoir, avec un effet discuté. L'affaire C-499/26, pendante devant la Cour de justice de l'Union, porte sur les délais de déblocage chez Euroclear [[gel-guide]]. Les avoirs de particuliers et d'entreprises y sont plus concernés que ceux de la banque centrale.</p>

<h2>Un aimant pour les actes hostiles ?</h2>
<p>La Sûreté a relevé à l'automne 2025 des menaces publiques du renseignement russe à propos d'Euroclear [[vsse]]. L'OCAM y voit un élément central de la pression russe : cyberattaques, désinformation et intimidation [[ocam-rapport]]. Aucune source publique ne rattache pourtant un acte physique précis à ce dossier. Les <a href="drones.html">drones de 2025</a> sont l'exemple le plus cité et le moins prouvé.</p>
<p>Deux lectures s'opposent. Pour la Belgique, saisir les avoirs l'aurait exposée davantage. Pour l'institut britannique IISS, cité par le document D, montrer sa crainte de l'escalade l'encourage [[doc-d]]. Rien ne permet de vérifier l'une ou l'autre après coup.</p>
<p>Le scénario d'effondrement mérite aussi une réserve. En droit belge, la faillite suppose à la fois un arrêt durable des paiements et une perte de crédit, selon une note citée par le document C [[doc-c]]. Une condamnation à Moscou, non reconnue en Europe, n'y suffit pas.</p>

<h2>Attention au chiffre de 185 milliards</h2>
<p>Les documents de départ varient entre 185 et 202 milliards. Le premier montant circulait en 2025. Le second est celui publié par Euroclear pour fin juin 2026 et porte sur l'ensemble des avoirs russes sanctionnés [[euroclear]]. Nous retenons le second.</p>
""",
 nuance="""<p>Fitch a confirmé la note AA d'Euroclear, avec perspective stable, et le ratio de fonds propres durs avoisine 55 % [[euroclear]]. En dehors de la Russie, l'activité progresse, avec plus de 45 000 milliards d'euros de titres en conservation [[euroclear]].</p>""",
 inconnu="""<p>Aucune source consultée ne chiffre la probabilité d'une perte pour l'État belge. Le contenu exact d'éventuelles garanties européennes n'est pas public. Les données financières viennent d'Euroclear, partie au litige.</p>""",
 debat="""<p>La Commission avait proposé de prêter à l'Ukraine les liquidités immobilisées, à rembourser seulement si la Russie paie des réparations. Cette option n'a pas été adoptée [[bankinglaw]]. Le statu quo évite d'avoir à trancher la question de la propriété, mais il laisse le risque juridique concentré sur une seule société.</p>""",
))

PAGES.append(dict(
 slug="securite", nav="Sécurité", titre="Défense : un effort réel, difficile à mesurer",
 resume="Les dépenses militaires augmentent vite, mais leur poids va de 1,4 % à 3,4 % du PIB selon la méthode. Leur financement n'est pas assuré dans la durée. Les menaces hybrides ont désormais leur propre dossier.",
 carte="Dépenses militaires à 2 % du PIB selon l'OTAN, 1,4 % selon l'Europe. L'objectif de 2035 est de 3,5 %.",
 reperes=[
  ("Dépenses militaires 2025, norme OTAN", "2,0 % du PIB [[sipri otan-bt]]", "solide"),
  ("Dépenses militaires 2025, comptes européens", "1,4 % du PIB [[ouvalargent]]", "discute"),
  ("Hausse réelle des dépenses en 2025", "environ 59 % [[sipri]]", "solide"),
  ("Dépenses de défense en 2025, comptes nationaux", "8,68 milliards d'euros, +9,2 % en un an [[defense-bnb]]", "solide"),
  ("Militaires d'active", "environ 27 000, pour un objectif de 34 500 en 2035 [[mil]]", "solide"),
  ("Engagements OTAN pour 2035", "3,5 % du PIB pour la défense et 1,5 % pour la sécurité au sens large [[otan-bt vrt-def]]", "solide"),
 ],
 corps="""
<h2>Une menace réelle, des preuves inégales</h2>
<p>La Sûreté de l'État décrit une menace hybride russe en hausse depuis 2022 [[vsse]]. L'alerte de décembre 2026 a porté à 3 sur 4 le niveau de menace du secteur de la défense, et le ministre pointe la Russie sans exclure d'autres auteurs [[alerte-crimesite]]. Le <a href="guerre-hybride.html">dossier Guerre hybride</a> examine ces épisodes un par un : drones, incendies, espionnage, désinformation.</p>
<p>Les acteurs étatiques ne sont pas la seule menace. L'extrémisme islamiste représentait 39 % des signalements traités par l'OCAM en 2025, l'extrême droite 13 % et les acteurs étatiques 2 % [[ocam-rapport]]. En 2025, environ un tiers des dossiers de projets d'attentat impliquaient des mineurs [[vsse]].</p>
<p>Le niveau général de la menace reste à 3 sur 4 [[ocam-rapport]]. Dans le même temps, les signalements traités reculent : 332 en 2023, 213 en 2024 et 157 en 2025 [[ocam]]. Les deux constats ne se contredisent pas : le niveau décrit une possibilité, les signalements une fréquence.</p>

<h2>Trois façons de compter le même effort</h2>
<p>La Belgique est à 2,0 % du PIB selon l'OTAN et à 1,4 % selon les comptes européens. L'écart vient surtout du calendrier : l'Europe compte le matériel à la livraison, l'OTAN au paiement [[ouvalargent]]. Le gouvernement prévoit de rester à 2 % jusqu'en 2029 [[vrt-def]].</p>
{{graphique:defense}}
<p>Un troisième chiffre circule depuis avril 2026 : 3,44 % du PIB. Il ajoute 1,43 point de dépenses de « résilience », et le gouvernement en conclurait qu'aucun effort supplémentaire n'est nécessaire [[defense-344]]. L'information vient de sources anonymes, et la liste de ces dépenses n'est pas publiée.</p>
<p>En euros, la Banque nationale recense 8,68 milliards en 2025, contre 7,95 milliards en 2024 [[defense-bnb]]. Le document D rapporte ce montant au PIB de 2026 et en déduit un écart de 4,4 milliards avec la norme de l'OTAN [[doc-d]]. Le calcul mélange deux années. Il montre tout de même un vrai manque : aucun tableau officiel ne permet de passer d'une méthode à l'autre.</p>
<p>L'objectif allié pour 2035 est de 3,5 % en dépenses militaires strictes. Il faudrait environ 1,5 point de PIB supplémentaire [[otan-bt]], soit près de 10 milliards d'euros par an au PIB de 2025, selon notre calcul.</p>

<h2>Des hommes et des femmes avant du matériel</h2>
<p>La Défense a reçu plus de 16 000 candidatures et engagé 2 993 militaires en un an, au-delà de son objectif. Elle vise 34 500 militaires, 12 800 réservistes et 8 500 civils en 2035, contre environ 27 000, 3 257 et 3 500 aujourd'hui [[mil]]. Le recrutement s'améliore. La capacité à garder ces recrues pendant dix ans reste à démontrer.</p>
""",
 nuance="""<p>L'évaluation nationale des risques présentée en 2024 place les menaces hybrides, la désinformation, l'ingérence et l'espionnage en tête de 118 risques examinés. Elle juge les vagues de chaleur probables mais d'impact comparativement faible [[bnra]]. L'été 2026 invite à relire ce classement : la <a href="climat.html">chaleur</a> a causé près de 3 000 décès supplémentaires [[chaleur-en]]. C'est un jugement d'experts, pas un relevé de dommages.</p>""",
 inconnu="""<p>Par nature, une partie des faits est classifiée. Les services de renseignement ont une expertise réelle et aussi un intérêt à ce que la menace soit prise au sérieux. Nous n'avons volontairement pas repris les noms des entreprises menacées ni la localisation d'infrastructures sensibles, bien qu'ils soient publics.</p>""",
 debat="""<p>Faut-il financer la défense par l'impôt, par la dette ou par des économies ailleurs ? Le débat porte aussi sur la définition des 1,5 % de dépenses « connexes » de l'OTAN, qui peut inclure des ponts, des réseaux ou la cybersécurité.</p>""",
))

PAGES.append(dict(
 slug="economie", nav="Économie et industrie", titre="L'industrie recule, l'énergie renchérit tout",
 resume="La croissance reste faible, la chimie et la technologie perdent des emplois, et la hausse de l'énergie se transmet aux salaires. Le « handicap salarial », souvent cité comme cause principale, a disparu selon la mesure légale. Son calcul reste contesté de tous côtés.",
 carte="Croissance inférieure à 1 % et inflation proche de 4 %. La chimie a perdu 23 % de son chiffre d'affaires depuis 2022.",
 reperes=[
  ("Croissance 2026", "0,8 % (BNB) ou 0,7 % (Commission) [[bnb-proj ce-prev]]", "solide"),
  ("Inflation 2026 et 2027", "3,7 % puis 3,8 % [[bnb-proj]]", "solide"),
  ("Chiffre d'affaires de la chimie et des plastiques", "-23 % depuis 2022 [[essenscia]]", "discute"),
  ("Emplois perdus dans la technologie en un an", "près de 4 000 [[agoria]]", "discute"),
  ("Emplois perdus dans les faillites de 2025", "34 238, selon le Fonds de fermeture [[faillites25]]", "discute"),
  ("Coin fiscal, célibataire au salaire moyen", "52,5 % du coût du travail, le plus élevé de l'OCDE [[coin]]", "solide"),
  ("Écart salarial depuis 1996, mesure légale", "-1,0 à -1,1 % [[cce]]", "discute"),
 ],
 corps="""
<h2>La chimie, point de bascule</h2>
<p>Le secteur chimique a perdu 2 100 emplois en 2025. Le bénéfice cumulé des entreprises serait passé de 12,4 à 3 milliards d'euros en un an, selon une analyse de GraydonCreditsafe pour De Standaard [[chimie-bt]]. Il emploie encore un peu moins de 43 000 personnes [[chimie-bt]].</p>
<p>La fédération essenscia ajoute que le chiffre d'affaires de la chimie et des plastiques a baissé de 23 % depuis le record de 2022, et les exportations hors Union de 9,6 % en 2025 [[essenscia]]. Le point de départ compte : 2022 était une année de prix exceptionnels.</p>
{{graphique:investissement}}
<p>L'investissement inquiète davantage que la production. La Belgique attirait 15,3 % des grands projets européens du secteur entre 2016 et 2019, et 0,8 % depuis 2023 [[essenscia-inv]]. Ces parts reposent sur des annonces, où quelques projets suffisent à changer le résultat.</p>

<h2>Pharmacie, acier, technologie : trois situations</h2>
<ul>
<li><strong>Pharmacie.</strong> Elle porte des investissements record en recherche, de 7 milliards d'euros avec les biotechnologies et la chimie [[essenscia]]. Sa force est aussi une concentration : un petit nombre d'entreprises pèse sur les exportations, la recherche et l'impôt.</li>
<li><strong>Acier.</strong> Depuis le 1er janvier 2026, un mécanisme européen fait payer le carbone de l'acier, du ciment ou des engrais importés [[cbam]]. Il protège les producteurs européens et renchérit les achats des industries qui transforment ces matériaux. Nous n'avons pas trouvé de bilan chiffré récent de la sidérurgie belge.</li>
<li><strong>Technologie.</strong> Le secteur a perdu près de 4 000 emplois en un an, dont 70 % dans l'industrie, alors que son activité augmentait de 2,5 %. Agoria attribue au plus 80 à 100 pertes nettes à l'intelligence artificielle [[agoria]].</li>
</ul>

<h2>Faillites : moins nombreuses à l'automne, plus lourdes</h2>
<p>En 2025, 11 675 entreprises ont fait faillite et 34 238 emplois ont disparu, soit 11 % de plus qu'en 2024. L'horeca en a perdu près d'un tiers [[faillites25]]. Statbel compterait 29 877 emplois perdus, selon la synthèse A [[doc-a]] : les deux organismes ne mesurent pas la même chose. En septembre 2026, leur nombre recule de 13 % sur un an, mais les pertes d'emplois progressent de 13 %. Les transports, l'information et les services aux personnes battent des records sur neuf mois [[faillites26]]. Le nombre de faillites renseigne donc mal sur les dégâts : une seule grande entreprise peut peser plus que cent petites.</p>

<h2>Énergie, index, coûts : une transmission mesurable</h2>
<p>La Banque nationale prévoit une hausse de l'indice-santé de 4,4 % en 2027 et, la même année, une hausse des coûts salariaux horaires de 4,4 % [[bnb-proj]]. L'indexation transmet donc le choc énergétique aux salaires. Elle protège aussi en partie les ménages : malgré elle, leur pouvoir d'achat recule de 1,4 % en 2026 [[bnb-proj]].</p>

<p>Depuis juin 2026, l'indexation est plafonnée au-delà de 4 000 euros bruts [[bnb-proj]]. Cette mesure limite le coût pour les employeurs et réduit la protection des salaires moyens et élevés.</p>

<h2>Une économie ouverte dans un commerce qui se ferme</h2>
<p>Les droits de douane américains pèsent sur les exportations belges, mais n'expliquent pas tout leur recul. Selon la Banque nationale, les taux de change et la conjoncture ont davantage compté, et la pharmacie a été en partie exemptée [[tarifs-us]]. La Commission européenne relève aussi peu d'entreprises à forte croissance, 0,25 % contre 0,79 % dans l'Union [[ce-pays]]. Le pays invente beaucoup et fait grandir peu.</p>

<h2>Le handicap salarial, une bataille de formules</h2>
<p>Le Conseil central de l'économie estime que le coût salarial belge aura progressé de 1,0 à 1,1 % de moins que chez les voisins depuis 1996. Les syndicats parlent de près de 5 %. La fédération patronale FEB évoque un handicap d'environ 10 % en niveau en 2024 [[cce]]. L'un mesure une évolution, l'autre un niveau : les deux peuvent être exacts, et servent des conclusions opposées.</p>
<p>Le syndicat Synova ajoute que l'avantage belge atteindrait 2,7 % en comptant les baisses de cotisations, et que les entreprises affichent des marges brutes de 44 % [[synova]]. La marge moyenne ne dit rien, toutefois, des secteurs exposés comme la chimie, où elle peut être bien plus faible.</p>

""",
 nuance="""<p>Le solde courant est presque à l'équilibre selon la Banque nationale (-0,2 % du PIB) et légèrement négatif selon la Commission (-0,8 %) [[bnb-proj ce-prev]]. Les synthèses de départ parlaient de déficits de 1,3 % à 2,0 %, fondés sur des estimations plus anciennes. La recherche des entreprises atteint 3,36 % du PIB [[ce-pays]].</p>""",
 inconnu="""<p>La part de l'énergie dans les pertes d'emplois industriels n'est pas isolée. La concurrence chinoise, les droits de douane et la faible demande européenne agissent en même temps. Les chiffres sur la chimie viennent d'études sectorielles qui n'ont pas toutes le même périmètre.</p>""",
 debat="""<p>L'OCDE recommande une formation des salaires plus souple, moins de charges réglementaires et plus d'investissement dans les compétences [[ocde26]]. Baisser le coin fiscal fait consensus, son financement non. L'indexation automatique était l'un des points de rupture du gouvernement : Vooruit voulait la maintenir [[tle]]. Elle renchérit le travail à court terme et amortit la perte de pouvoir d'achat. Ces deux effets sont réels, et le débat porte sur leur poids respectif.</p>""",
))

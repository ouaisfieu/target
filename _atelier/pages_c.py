"""Pages transversales : accueil, interactions, autocritique."""

# (id, nom, x, y, nom sur téléphone, x, y) : positions relatives dans le schéma, de 0 à 1
NOEUDS = [
 ("gouvernance", "Gouvernance", .50, .04, "Gouvernance", .42, .02),
 ("criminalite", "Narcotrafic, police", .92, .04, "Narcotrafic", 1, .10),
 ("energie", "Énergie", .22, .20, "Énergie", .29, .14),
 ("justice", "Prisons, justice", .74, .26, "Justice", .92, .25),
 ("economie", "Économie, industrie", .05, .32, "Économie", 0, .25),
 ("euroclear", "Euroclear", .96, .40, "Euroclear", 1, .39),
 ("finances", "Finances", .50, .47, "Finances", .55, .39),
 ("infrastructures", "Port, rail, ponts", .05, .54, "Port, ponts", 0, .37),
 ("securite", "Sécurité", .80, .58, "Sécurité", 1, .52),
 ("epargne", "Épargne, banques", .05, .76, "Épargne", 0, .50),
 ("climat", "Climat, eau", .28, .68, "Climat", .27, .63),
 ("sante", "Pensions, santé", .60, .78, "Santé", .55, .72),
 ("numerique", "Cyber, numérique", .94, .80, "Numérique", 1, .66),
 ("pollutions", "Pollutions", .82, .97, "Pollutions", 1, .79),
 ("ecole", "École", .06, .97, "École", 0, .92),
 ("emploi", "Emploi", .26, .97, "Emploi", .42, .92),
 ("social", "Pauvreté, logement", .52, .97, "Pauvreté", 1, .92),
]

# (de, vers, mécanisme, statut, sources)
# statut : etabli | projete | hypothese
LIENS = [
 ("gouvernance", "finances", "L'effort budgétaire de 10 milliards d'euros reste sans décision.", "etabli", "bnb-proj rtbf-crise"),
 ("gouvernance", "energie", "Les discussions avec Engie sont suspendues jusqu'au prochain gouvernement.", "etabli", "nuc-moustique"),
 ("gouvernance", "criminalite", "La norme de financement de la police bruxelloise unique attend un gouvernement de plein exercice.", "etabli", "fusion"),
 ("energie", "economie", "Le prix de l'énergie passe dans l'indice, puis dans les salaires.", "etabli", "bnb-proj"),
 ("emploi", "social", "39,3 % des exclus du chômage obtiennent un revenu d'intégration au CPAS.", "etabli", "chomage-libre"),
 ("ecole", "emploi", "Le taux d'emploi passe de 46,4 % à 85,4 % selon le niveau de diplôme.", "etabli", "statbel-t2"),
 ("climat", "sante", "La chaleur provoque une forte surmortalité, liée aussi au logement et au niveau social.", "etabli", "chaleur-en chaleur-libre"),
 ("climat", "energie", "La chaleur et un vent faible ont contribué au record de prix du 24 juin 2026.", "etabli", "kpler"),
 ("infrastructures", "economie", "Un pont effondré et des travaux ont interrompu la navigation pendant 232 jours en 2025.", "etabli", "port-bxl"),
 ("numerique", "sante", "Des hôpitaux figurent parmi les victimes de fuites de données en 2026.", "etabli", "fuites"),
 ("justice", "finances", "Les astreintes impayées s'accumulent, pour environ 300 millions d'euros estimés.", "etabli", "astreintes"),
 ("securite", "finances", "L'objectif allié de 2035 demande environ 1,5 point de PIB supplémentaire.", "projete", "otan-bt"),
 ("sante", "finances", "Le vieillissement coûte de 1,5 à 4,7 points de PIB d'ici 2070, selon la méthode.", "projete", "cev ce-pays"),
 ("climat", "finances", "Sans adaptation, le climat alourdirait la dette publique d'ici la fin du siècle.", "projete", "bcra"),
 ("climat", "epargne", "Des logements devenus inassurables perdraient de la valeur et fragiliseraient les ménages endettés.", "hypothese", "cerac-eco"),
 ("pollutions", "sante", "Les PFAS sont mesurés dans le sang des riverains, mais leur effet sur chacun reste à démontrer.", "hypothese", "daardaar"),
 ("euroclear", "securite", "Le rôle d'Euroclear attirerait des actions hybrides russes.", "hypothese", "vsse"),
 ("euroclear", "finances", "Une perte juridique pourrait retomber sur l'État belge.", "hypothese", "bankinglaw"),
 ("criminalite", "justice", "La répression du trafic de drogue contribuerait à remplir les prisons.", "hypothese", "doc-a"),
 ("justice", "gouvernance", "L'inexécution des jugements affaiblirait la confiance dans l'État.", "hypothese", "etat-droit"),
 ("criminalite", "gouvernance", "La corruption liée au trafic menacerait des administrations.", "hypothese", "narco"),
]

ACCUEIL = """
<section class="ouverture">
<h1>Ce qui fragilise la Belgique, et ce qu'on en sait vraiment</h1>
<p class="chapo">Dix-sept domaines donnent des signes de fragilité. Leur point commun est moins la gravité de chacun que la lenteur des décisions qui y répondent. Ce site les décrit, source ses chiffres et signale ce qui reste discuté.</p>
<p class="date">État des connaissances au 26 décembre 2026.</p>
</section>

{{schema}}

<section>
<h2>Trois constats</h2>
<p><strong>Le budget est au croisement de presque tout.</strong> La défense, le vieillissement, le climat et la justice y envoient leur facture. La dette atteint 108,1 % du PIB [[icn]] et le gouvernement est tombé sur la répartition de l'effort [[rtbf-crise]].</p>
<p><strong>Le risque le plus meurtrier n'était pas le mieux classé.</strong> L'été 2026 a causé 2 935 décès supplémentaires [[chaleur-en]]. L'évaluation nationale des risques jugeait pourtant les vagues de chaleur probables, mais d'impact comparativement faible [[bnra]].</p>
<p><strong>L'effet domino est plausible, mais non mesuré.</strong> Nous avons relié ces fragilités par {{nliens}} mécanismes. {{netabli}} reposent sur des faits constatés, {{nprojete}} sur des projections et {{nhypothese}} restent des hypothèses. La page <a href="systeme.html">Interactions</a> détaille chaque lien.</p>
</section>

<section>
<h2>Les dix-sept domaines</h2>
{{domaines}}
</section>

<section>
<h2>Dossier : la guerre hybride</h2>
<p>Un attentat déjoué, deux attaques attribuées à l'Iran, des menaces russes, des espions rarement jugés : la Belgique est réellement visée. Elle se fragilise aussi elle-même. Onze pages séparent les faits des soupçons, publient un <a href="registre.html">registre des incidents</a> et se terminent par un <a href="bilan.html">bilan</a> qui prend position.</p>
{{dossier}}
</section>

<section>
<h2>Ce qui va mieux</h2>
<p>Une enquête sur les vulnérabilités sélectionne les mauvaises nouvelles. Voici ce qu'elle laisserait dans l'ombre.</p>
<ul>
<li>Le risque de pauvreté ou d'exclusion a baissé de 20,1 % à 16,5 % entre 2019 et 2025 [[silc silc-belga]].</li>
<li>Le risque de pauvreté des pensionnés est passé de 15,6 % en 2021 à 8,5 % en 2024, sous la moyenne de la population [[cev]].</li>
<li>L'approvisionnement électrique de l'hiver 2026-2027 est assuré [[elia-hiver]].</li>
<li>Les pénuries de médicaments notifiées ont reculé de 21 % en 2025 [[afmps]].</li>
<li>La Commission européenne ne prévoit pas d'examen approfondi des déséquilibres belges en 2027 [[alerte]].</li>
<li>Les rançongiciels recensés ont légèrement diminué en 2025 [[ccb]].</li>
</ul>
</section>

<section>
<h2>Et ensuite ?</h2>
<p>La page <a href="scenarios.html">Scénarios et leviers</a> décrit trois trajectoires possibles d'ici 2035, les dates à surveiller et les décisions qui changeraient le cours des choses. La page <a href="correspondance.html">Correspondance</a> indique, chapitre par chapitre, ce que deviennent ici les quatre documents de départ. Elle liste aussi ce que nous avons écarté, et pourquoi.</p>
</section>

<section>
<h2>Comment lire ce site</h2>
{{legende}}
<p>Chaque chiffre renvoie à une note en bas de page, qui précise la nature de la source. La <a href="critique.html">page d'autocritique</a> explique les erreurs corrigées, les biais des sources et les limites de la méthode. La <a href="sources.html">bibliographie</a> regroupe toutes les références.</p>
</section>
"""

SYSTEME = """
<h1>Comment les fragilités se répondent</h1>
<p class="chapo">Une vulnérabilité devient systémique quand elle en aggrave une autre. Nous avons retenu {{nliens}} liens et vérifié pour chacun ce que les sources établissent. Aucune étude trouvée ne mesure l'ensemble.</p>

{{schema}}

<p>Une chaîne reste à part, celle qui va de l'école à l'emploi puis à la pauvreté. Son effet sur les finances publiques est plausible, mais aucune des sources lues ne le chiffre pour la Belgique.</p>

<h2>Les liens, un par un</h2>
{{liens}}

<h2>Trois enchaînements à suivre</h2>
<h3>Le report budgétaire</h3>
<p>Sans gouvernement de plein exercice, l'effort budgétaire attend. Pendant ce temps, la Banque nationale voit le déficit remonter de 4,7 % du PIB en 2026 à 5,1 % en 2027 [[bnb-proj]]. Les charges d'intérêts augmentent et réduisent la marge pour la défense, la santé ou l'adaptation climatique. C'est l'enchaînement le mieux documenté.</p>
<h3>Le choc énergétique</h3>
<p>La hausse des prix de l'énergie nourrit l'inflation, puis l'indexation et les coûts salariaux [[bnb-proj]]. L'industrie chimique, grande consommatrice d'énergie, perd des emplois [[chimie-bt]]. La part de l'énergie dans ces pertes, face à la concurrence mondiale et à la demande faible, n'est pas isolée par les sources.</p>
<h3>La chaleur</h3>
<p>Une vague de chaleur frappe d'abord les personnes âgées, isolées ou mal logées. Elle sollicite des hôpitaux dont la marge est presque nulle [[maha]]. Le premier maillon est mesuré. Nous n'avons pas trouvé de données sur l'effet de l'été 2026 sur les hôpitaux.</p>

<h2>Les dix boucles des documents de départ, maillon par maillon</h2>
<p>Les documents A et B décrivent chacun cinq boucles, où chaque problème finirait par aggraver le premier [[doc-a doc-b]]. Trois se recoupent, ce qui en laisse sept. Une boucle n'est démontrée que si tous ses maillons le sont. Aucune ne l'est entièrement.</p>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Boucle</th><th scope="col">Ce qui est établi</th><th scope="col">Le maillon qui manque</th></tr></thead>
<tbody>
<tr><th scope="row">Crise politique, budget, marchés (A et B)</th><td>L'effort budgétaire est reporté [[rtbf-crise]]. Moody's a cité les institutions en abaissant la note [[moodys]].</td><td>Le retour vers l'instabilité politique. Les agences n'ont pas encore réagi à la démission.</td></tr>
<tr><th scope="row">Énergie, salaires, industrie (A et B)</th><td>Le prix de l'énergie passe dans l'indexation [[bnb-proj]]. La chimie perd des emplois [[chimie-bt]].</td><td>La part de l'énergie dans ces pertes, et leur effet sur les recettes publiques. Le port cite aussi les grèves et le commerce mondial [[port25]].</td></tr>
<tr><th scope="row">Euroclear, actes hybrides, cybersécurité (A et B)</th><td>La Russie poursuit Euroclear en justice [[euroclear]]. Le retard des administrations est documenté [[nis2]].</td><td>Aucune source publique ne prouve qu'un acte précis vise la Belgique à cause d'Euroclear. Le retard cyber a surtout des causes internes.</td></tr>
<tr><th scope="row">Réformes sociales, CPAS, tensions communautaires (A)</th><td>Une partie des exclus du chômage arrive au CPAS [[chomage-libre]].</td><td>L'effet sur les tensions entre Régions, affirmé sans mesure.</td></tr>
<tr><th scope="row">Narcotrafic, prisons, armée (A)</th><td>Les prisons débordent et des militaires patrouillent à Bruxelles [[vasilescu bgm-secu]].</td><td>Le Conseil de l'Europe attribue la surpopulation aux courtes peines, aux mandats d'arrêt et aux internements, sans isoler le trafic de drogue [[vasilescu]].</td></tr>
<tr><th scope="row">Climat, assurance, finances régionales (B)</th><td>En 2021, les assureurs ont payé au-delà du plafond légal et les Régions remboursent [[assuralia-22]].</td><td>Le retrait des réassureurs est une projection. Il n'est pas observé en Belgique.</td></tr>
<tr><th scope="row">École, emploi, pauvreté à Bruxelles (B)</th><td>Le diplôme pèse fortement sur l'emploi [[statbel-t2]].</td><td>Le recul scolaire est le plus fort en Flandre, là où l'emploi est le plus élevé [[pisa-ulg emploi-t3]]. Les élèves testés en 2025 ne travaillent pas encore.</td></tr>
</tbody></table></div>

<p>Le <a href="guerre-hybride.html">dossier Guerre hybride</a> applique le même test aux enchaînements décrits par les documents C et D, par exemple entre Euroclear, les drones et le trafic de drogue.</p>

<h2>Constaté, en cours ou possible</h2>
<p>Ce classement est notre jugement, pas celui d'une institution. Il repose sur une question simple : le dommage a-t-il déjà eu lieu ?</p>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Stade</th><th scope="col">Fragilités</th><th scope="col">Pourquoi</th></tr></thead>
<tbody>
<tr><th scope="row">Dommage déjà constaté</th><td>Surmortalité due à la chaleur, surpopulation carcérale, inexécution des jugements, pauvreté à Bruxelles</td><td>Les effets sont mesurés et touchent des personnes identifiables.</td></tr>
<tr><th scope="row">Dérive en cours</th><td>Dette publique, recul industriel, baisse du niveau scolaire, marges hospitalières, entretien des ponts</td><td>La tendance est documentée, son point de rupture ne l'est pas.</td></tr>
<tr><th scope="row">Choc possible</th><td>Perte liée à Euroclear, sabotage grave, manque d'électricité après 2028, retrait des réassureurs</td><td>L'impact serait élevé, la probabilité est inconnue ou contestée.</td></tr>
</tbody></table></div>

<h2>Les limites du mot « systémique »</h2>
<p>Un récit en boucle paraît toujours cohérent, même quand un maillon manque. C'est pourquoi nous présentons des liens séparés, que chacun peut contester un par un.</p>
<p>Le schéma ne montre pas non plus les amortisseurs : la sécurité sociale, la Banque centrale européenne, les marchés de l'énergie interconnectés ou l'épargne des ménages. Le FMI juge d'ailleurs l'économie belge résistante aux chocs successifs [[fmi]].</p>
"""

CRITIQUE = """
<h1>Autocritique : ce que ce site peut mal voir</h1>
<p class="chapo">Ce site part de six synthèses existantes, complétées par une recherche menée en décembre 2026 avec l'aide d'une intelligence artificielle. Les trois étapes peuvent introduire des erreurs. Voici celles que nous avons trouvées, et celles que nous ne pouvons pas exclure.</p>

<h2>Les erreurs corrigées dans les synthèses de départ</h2>
<p>Les six documents, appelés ici de A à F, sont solides sur l'ensemble et richement référencés. Les quatre derniers portent sur la guerre hybride. La vérification a toutefois révélé des points à corriger.</p>
<div class="defile"><table>
<thead><tr><th scope="col">Affirmation</th><th scope="col">Ce que la vérification montre</th></tr></thead>
<tbody>
<tr><td>165 millions d'euros de consultance pour prolonger le nucléaire (A)</td><td>Le montant est de 16,5 millions [[consultance]].</td></tr>
<tr><td>185 milliards d'avoirs russes chez Euroclear (A)</td><td>Euroclear publie 202 milliards fin juin 2026 [[euroclear]]. B donnait le bon montant.</td></tr>
<tr><td>Déficit de 5,2 % en 2026 (A et B)</td><td>C'est la prévision de la Commission [[ce-prev]]. La Banque nationale prévoit 4,7 % [[bnb-proj]], ce qu'aucun des deux ne signale.</td></tr>
<tr><td>Déficit courant de 1,3 % (A) ou 2,0 % (B) du PIB</td><td>Les estimations récentes sont plus favorables : 0,2 % pour la Banque nationale, 0,8 % pour la Commission [[bnb-proj ce-prev]].</td></tr>
<tr><td>635 « notifications NIS2 » (A)</td><td>Ce sont 635 incidents traités au niveau national en 2025 [[ccb]].</td></tr>
<tr><td>4 ans et 9 mois pour exécuter un arrêt de Strasbourg (A)</td><td>Le rapport européen de 2026 donne cinq ans [[etat-droit]].</td></tr>
<tr><td>Déclin scolaire centré sur la Fédération Wallonie-Bruxelles (B)</td><td>En lecture, la Flandre recule bien plus depuis 2018 [[pisa-ulg]]. B s'appuyait sur le communiqué d'un parti [[pisa-mr]].</td></tr>
<tr><td>Aucune estimation des transferts entre Régions (A et B)</td><td>Il en existe au moins deux, qui divergent du simple au double [[bnb-regions sas-truyts]].</td></tr>
<tr><td>Le sabotage redouté « s'est concrétisé » la veille de Noël (D)</td><td>Une alerte a été donnée. Rien ne s'est produit ce jour-là [[alerte-crimesite]].</td></tr>
<tr><td>Les agents recrutés pour la Russie se limitent en Belgique à des tracts (C)</td><td>Un homme est détenu depuis mai 2026, soupçonné d'avoir transmis des secrets d'État [[agent-anvers]].</td></tr>
<tr><td>Un ancien élu aurait travaillé pour le renseignement chinois (C)</td><td>L'affaire a été classée sans suite en mars 2026 [[elu-chine]].</td></tr>
<tr><td>L'île énergétique réunira 3,5 gigawatts et plusieurs liaisons internationales (C et D)</td><td>Le projet financé en raccorde 2,1, sans liaison internationale [[ile-bei ile-hvdc]].</td></tr>
<tr><td>La Hongrie bloque le prêt européen de 90 milliards (C)</td><td>Le veto a été levé en avril 2026 [[hongrie]].</td></tr>
<tr><td>Aucun acte violent récent attribué à un État en Belgique, et une menace iranienne située dans le passé (E)</td><td>L'OCAM attribue à l'Iran les attaques de Liège et d'Anvers de mars 2026 [[iran-ocam]]. F n'en parle pas non plus.</td></tr>
<tr><td>Un plan national de défense encore en attente d'accord politique (F)</td><td>Il a été approuvé fin juin 2026 [[shield]].</td></tr>
<tr><td>Trois « signaleurs de confiance » belges face aux plateformes (F)</td><td>Ils sont cinq en décembre 2026 [[dsa]].</td></tr>
<tr><td>Le ministre des Finances doit désormais signer lui-même les refus de dégel chez Euroclear (F)</td><td>L'arrêt ne vaut que pour l'affaire jugée. Une loi de juillet 2026 a rouvert la question, encore débattue [[gel-guide]].</td></tr>
</tbody></table></div>

<p>Le tableau complet de ce qui a été repris, corrigé ou écarté se trouve à la page <a href="correspondance.html">Correspondance</a>.</p>

<h2>Notre première version était trop légère</h2>
<p>La première édition de ce site comptait neuf domaines. Elle laissait de côté des chapitres entiers des deux documents sans le dire : la richesse des ménages, les faillites, les déchets nucléaires, les pollutions industrielles, la dépendance numérique ou les scénarios. L'auteur de la demande l'a relevé. Un site qui affiche sa rigueur doit aussi signaler ses trous, et cette édition corrige les deux défauts.</p>

<h2>Ce que la seconde vérification a changé</h2>
<p>L'édition précédente citait 41 sources reprises des deux documents sans que nous ayons pu les rouvrir. Elles ont toutes été réexaminées. Chaque chiffre a été confirmé dans une page ouverte, remplacé par une donnée équivalente ou retiré. Ce travail a révélé des erreurs que nous avions publiées.</p>
<ul>
<li>Le déficit de l'entité fédérale devait passer sous 3 % en 2030, et non en 2029.</li>
<li>Nous présentions Vooruit comme opposé à l'achat de onze F-35. Le parti n'avait pas tranché, et l'opposition venait du CD&amp;V [[f35]].</li>
<li>L'écart d'emploi entre la Belgique et l'Union pour les immigrés non européens est de 7,5 points selon l'étude ouverte, et non de près de 14 [[immigres]]. Les deux chiffres ne portent pas sur la même population.</li>
<li>Nous citions Bruxelles et la Flandre pour les difficultés à chauffer son logement, sans la Wallonie, qui est pourtant au moins aussi touchée que Bruxelles [[privation]].</li>
</ul>
<p>Le travail sur la guerre hybride a révélé une autre erreur de notre part. Nous avions classé comme introuvable la mise en garde de l'OCDE sur une dette à 117 % du PIB. Elle est rapportée par la presse économique [[defense-bnb]], et le document de départ avait raison de la citer. Une recherche infructueuse ne prouve pas qu'un chiffre est faux.</p>
<h2>Ce que la cinquième version a corrigé dans la quatrième</h2>
<p>La première édition du dossier sur la guerre hybride contenait des erreurs et des omissions que nous avions publiées.</p>
<ul>
<li><strong>Une omission grave.</strong> Nous écrivions qu'aucun acte violent n'était clairement attribué à un État. Les attaques de mars 2026 contre la communauté juive, attribuées à l'Iran, manquaient entièrement [[iran-ocam]].</li>
<li><strong>Une affaire dépassée.</strong> L'homme d'affaires russe d'Uccle était présenté comme simplement arrêté. Il avait été condamné en juin 2026 [[uccle-jugement]].</li>
<li><strong>Un équilibre incomplet.</strong> Nous détaillions les critiques contre l'achat de matériel antidrone sans dire que la justice n'y avait trouvé aucune infraction pénale [[drones-parquet]].</li>
<li><strong>Une dépendance minimisée.</strong> Nous donnions la part américaine du gaz européen, pas la part russe du gaz arrivé en Belgique [[gnl-continent gnl-rtbf]].</li>
</ul>
<p>Ces erreurs ont une cause commune. Nous étions partis des documents de départ et de leurs sujets, au lieu de chercher d'abord tous les actes recensés en Belgique. Le <a href="registre.html">registre</a> renverse cette méthode.</p>
<p>Une source ouverte n'est pas une source infaillible. Elle permet seulement de vérifier que le chiffre y figure.</p>

<h2>Ce que les synthèses ne voyaient pas</h2>
<ul>
<li>L'enquête d'avril 2026 qui conteste la vague de drones et les achats qui ont suivi [[pano-bt]], absente de C et D.</li>
<li>Les trois incendies de 2026 près de Liège et leur revendication anarchiste [[incendies-bt]].</li>
<li>La saisie d'un pétrolier sous faux pavillon [[ethera-bt]].</li>
<li>Le contenu de l'avis du Comité R sur les nouveaux pouvoirs des services [[comite-r]].</li>
<li>La surmortalité de l'été 2026 [[chaleur-en]].</li>
<li>La condamnation d'avril 2026 sur l'accueil des demandeurs d'asile et les astreintes impayées [[cedh astreintes]].</li>
<li>La baisse de la pauvreté des pensionnés [[cev]] et l'effet de l'âge de la pension sur les invalidités [[inami]].</li>
<li>La sécurité d'approvisionnement de l'hiver en cours [[elia-hiver]].</li>
</ul>
<p>Plusieurs de ces oublis portent sur de bonnes nouvelles ou des nuances. Chercher des vulnérabilités conduit à en trouver.</p>

<h2>Des sources qui ont des intérêts</h2>
{{composition}}
<p>Nous avons marqué comme « partie prenante » les organisations qui défendent un secteur, une cause ou une position. Leurs chiffres peuvent être justes. Mais Assuralia plaide pour un partage du risque avec l'État, Euroclear est partie au litige russe et un parti choisit ce qu'il publie.</p>
<ul>
<li><strong>La presse sert souvent de relais.</strong> Plusieurs rapports de la Cour des comptes, d'agences de notation ou de l'OTAN n'ont été lus qu'à travers des articles.</li>
<li><strong>Une source circulaire a été écartée.</strong> Le document A citait un site du même auteur que ce dépôt. S'y référer aurait donné l'illusion d'une confirmation indépendante.</li>
<li><strong>Un site citoyen reste utilisé pour deux données</strong> : l'écart entre comptes OTAN et européens et la détention de la dette [[ouvalargent deficit-be]]. Elles sont signalées comme discutées.</li>
</ul>

<h2>Écrire sur la guerre hybride sans y participer</h2>
<p>Ce sujet pose un problème particulier. Les services de renseignement ont besoin d'être crus, les industriels de vendre, les ministres de convaincre, et un État hostile de faire peur. Grossir la menace sert parfois tous ces acteurs à la fois. La minimiser sert aussi quelqu'un.</p>
<p>Nous avons donc noté le degré d'attribution de chaque épisode et cherché l'issue des affaires citées. Nous avons aussi omis les noms de suspects, les entreprises visées, les lieux sensibles et les lacunes d'équipement. Ce choix a un coût : le lecteur doit parfois ouvrir la source pour vérifier.</p>

<h2>Les limites de notre propre méthode</h2>
<ul>
<li><strong>Des enquêtes lues de seconde main.</strong> Nous n'avons pas pu ouvrir le site de la VRT ni celui de l'IISS. L'enquête sur les drones, le rapport sur les navires et l'étude suédoise sur les espions sont cités à travers d'autres publications.</li>
<li><strong>Une lecture assistée.</strong> Les pages ont été lues par une intelligence artificielle, qui peut mal résumer un passage. Certaines l'ont été dans une copie enregistrée quelques jours plus tôt. Avant de citer un chiffre, ouvrez la source.</li>
<li><strong>Des chiffres qui ne reposent que sur une synthèse.</strong> Certains passages disent « selon la synthèse A » ou « selon la synthèse B ». Le chiffre vient alors du document de départ, sans autre confirmation. Traitez-le comme une piste, pas comme une preuve.</li>
<li><strong>Des documents inaccessibles.</strong> Nous n'avons pas pu lire le corps de l'enquête économique 2026 de l'OCDE, les rapports complets des agences de notation ni plusieurs pages de Statbel. Pour ces dernières, nous citons la presse ou un organisme public qui en reprend les chiffres. Quelques articles sont réservés aux abonnés, et seul leur début a été lu.</li>
<li><strong>Un tri subjectif.</strong> Les dix-sept domaines viennent en grande partie des synthèses de départ. La démographie, l'agriculture, la biodiversité, la mobilité, les violences faites aux femmes ou les discriminations mériteraient leur propre page. Le logement n'est traité qu'à travers la pauvreté.</li>
<li><strong>Un biais francophone.</strong> La plupart des sources sont en français ou en anglais. Des analyses en néerlandais nous échappent, ce qui compte dans un pays où les diagnostics diffèrent selon la langue.</li>
<li><strong>Une photographie datée.</strong> Une partie des données de décembre 2026 sera révisée. La crise politique évolue chaque semaine.</li>
</ul>

<h2>Le mot « vulnérabilité » n'est pas neutre</h2>
<p>Il présente comme une faiblesse naturelle ce qui résulte parfois d'un choix. La surpopulation carcérale dépend de la politique pénale. Le déficit dépend d'arbitrages sur les impôts et les dépenses. Dire que « la Belgique est vulnérable » efface aussi une question : qui l'est, exactement ? Un ménage bruxellois mal logé et un détenteur de patrimoine financier ne vivent pas dans la même exposition.</p>
<p>Le même mot peut enfin servir à justifier l'urgence, et l'urgence à éviter le débat. C'est pourquoi les pages se terminent par les options en présence plutôt que par une recommandation. Une seule fait exception, le <a href="bilan.html">bilan</a> de la réponse aux menaces hybrides. Elle énonce des jugements, avec leurs critères et ce qui les ferait changer.</p>

<h2>Comment contester ce site</h2>
<p>La page <a href="methode.html">Méthode</a> explique nos échelles, nos critères et la façon de citer le site. Les affirmations chiffrées et leurs sources sont réunies dans un <a href="donnees/affirmations.csv" download>fichier CSV</a>, les incidents dans <a href="donnees/incidents.csv" download>un autre</a>. Une erreur peut être signalée sur <a href="https://github.com/ouaisfieu/target/issues">la page de suivi du dépôt</a>. L'indication la plus utile est l'affirmation visée et la source qui la contredit.</p>
"""

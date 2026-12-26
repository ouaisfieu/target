"""Pages transversales : accueil, interactions, autocritique."""

# (id, nom court, page, x, y) : position relative dans le schéma, de 0 à 1
NOEUDS = [
 ("gouvernance", "Gouvernance", .50, .07),
 ("euroclear", "Euroclear", .84, .20),
 ("securite", "Sécurité", .96, .48),
 ("justice", "Justice", .84, .76),
 ("finances", "Finances", .50, .50),
 ("social", "Social, santé", .50, .93),
 ("climat", "Climat, eau", .16, .76),
 ("economie", "Économie", .04, .48),
 ("energie", "Énergie", .16, .20),
]

# (de, vers, mécanisme, statut, sources)
# statut : etabli | projete | hypothese
LIENS = [
 ("gouvernance", "finances", "L'effort budgétaire de 10 milliards d'euros reste sans décision.", "etabli", "bnb-proj rtbf-crise"),
 ("gouvernance", "energie", "Les discussions avec Engie sont suspendues jusqu'au prochain gouvernement.", "etabli", "nuc-moustique"),
 ("energie", "economie", "Le prix de l'énergie passe dans l'indice, puis dans les salaires.", "etabli", "bnb-proj"),
 ("economie", "social", "39,3 % des exclus du chômage obtiennent un revenu d'intégration au CPAS.", "etabli", "chomage-libre"),
 ("climat", "social", "La chaleur provoque une forte surmortalité, liée aussi au logement et au niveau social.", "etabli", "chaleur-en chaleur-libre"),
 ("justice", "finances", "Les astreintes impayées s'accumulent, pour environ 300 millions d'euros estimés.", "etabli", "astreintes"),
 ("securite", "finances", "L'objectif allié de 2035 demande environ 1,5 point de PIB supplémentaire.", "projete", "otan-bt"),
 ("social", "finances", "Le vieillissement coûte de 1,5 à 4,7 points de PIB d'ici 2070, selon la méthode.", "projete", "cev ce-pays"),
 ("climat", "finances", "Sans adaptation, le climat alourdirait la dette publique d'ici la fin du siècle.", "projete", "bcra"),
 ("euroclear", "securite", "Le rôle d'Euroclear attirerait des actions hybrides russes.", "hypothese", "vsse"),
 ("euroclear", "finances", "Une perte juridique pourrait retomber sur l'État belge.", "hypothese", "bankinglaw"),
 ("justice", "gouvernance", "L'inexécution des jugements et le narcotrafic affaibliraient la confiance dans l'État.", "hypothese", "etat-droit narco"),
]

ACCUEIL = """
<section class="ouverture">
<h1>Ce qui fragilise la Belgique, et ce qu'on en sait vraiment</h1>
<p class="chapo">Neuf domaines donnent des signes de fragilité. Leur point commun est moins la gravité de chacun que la lenteur des décisions qui y répondent. Ce site les décrit, source ses chiffres et signale ce qui reste discuté.</p>
<p class="date">État des connaissances au 26 décembre 2026.</p>
</section>

{{schema}}

<section>
<h2>Trois constats</h2>
<p><strong>Le budget est au croisement de presque tout.</strong> La défense, le vieillissement, le climat et la justice y envoient leur facture. La dette atteint 108,1 % du PIB [[icn]] et le gouvernement est tombé sur la répartition de l'effort [[rtbf-crise]].</p>
<p><strong>Le risque le plus meurtrier n'était pas le mieux classé.</strong> L'été 2026 a causé 2 935 décès supplémentaires [[chaleur-en]]. L'évaluation nationale des risques jugeait pourtant les vagues de chaleur probables, mais d'impact comparativement faible [[bnra]].</p>
<p><strong>L'effet domino est plausible, mais non mesuré.</strong> Nous avons relié ces fragilités par douze mécanismes. Six reposent sur des faits constatés, trois sur des projections, trois restent des hypothèses. <a href="systeme.html">Le détail de chaque lien est ici</a>.</p>
</section>

<section>
<h2>Les neuf domaines</h2>
{{domaines}}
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
<h2>Comment lire ce site</h2>
{{legende}}
<p>Chaque chiffre renvoie à une note en bas de page, qui précise la nature de la source. La <a href="critique.html">page d'autocritique</a> explique les erreurs corrigées, les biais des sources et les limites de la méthode. La <a href="sources.html">bibliographie</a> regroupe toutes les références.</p>
</section>
"""

SYSTEME = """
<h1>Comment les fragilités se répondent</h1>
<p class="chapo">Une vulnérabilité devient systémique quand elle en aggrave une autre. Nous avons retenu douze liens et vérifié pour chacun ce que les sources établissent. Aucune étude trouvée ne mesure l'ensemble.</p>

{{schema}}

<h2>Les douze liens, un par un</h2>
{{liens}}

<h2>Trois enchaînements à suivre</h2>
<h3>Le report budgétaire</h3>
<p>Sans gouvernement de plein exercice, l'effort budgétaire attend. Pendant ce temps, la Banque nationale voit le déficit remonter de 4,7 % du PIB en 2026 à 5,1 % en 2027 [[bnb-proj]]. Les charges d'intérêts augmentent et réduisent la marge pour la défense, la santé ou l'adaptation climatique. C'est l'enchaînement le mieux documenté.</p>
<h3>Le choc énergétique</h3>
<p>La hausse des prix de l'énergie nourrit l'inflation, puis l'indexation et les coûts salariaux [[bnb-proj]]. L'industrie chimique, grande consommatrice d'énergie, perd des emplois [[chimie-bt]]. La part de l'énergie dans ces pertes, face à la concurrence mondiale et à la demande faible, n'est pas isolée par les sources.</p>
<h3>La chaleur</h3>
<p>Une vague de chaleur frappe d'abord les personnes âgées, isolées ou mal logées. Elle sollicite des hôpitaux dont la marge est presque nulle [[maha]]. Le premier maillon est mesuré. Nous n'avons pas trouvé de données sur l'effet de l'été 2026 sur les hôpitaux.</p>

<h2>Constaté, en cours ou possible</h2>
<p>Ce classement est notre jugement, pas celui d'une institution. Il repose sur une question simple : le dommage a-t-il déjà eu lieu ?</p>
<div class="defile"><table>
<thead><tr><th scope="col">Stade</th><th scope="col">Fragilités</th><th scope="col">Pourquoi</th></tr></thead>
<tbody>
<tr><th scope="row">Dommage déjà constaté</th><td>Surmortalité due à la chaleur, surpopulation carcérale, inexécution des jugements, pauvreté à Bruxelles</td><td>Les effets sont mesurés et touchent des personnes identifiables.</td></tr>
<tr><th scope="row">Dérive en cours</th><td>Dette publique, recul industriel, baisse du niveau scolaire, marges hospitalières, entretien des ponts</td><td>La tendance est documentée, son point de rupture ne l'est pas.</td></tr>
<tr><th scope="row">Choc possible</th><td>Perte liée à Euroclear, sabotage grave, manque d'électricité après 2028, retrait des réassureurs</td><td>L'impact serait élevé, la probabilité est inconnue ou contestée.</td></tr>
</tbody></table></div>

<h2>Les limites du mot « systémique »</h2>
<p>Les synthèses de départ décrivent toutes deux cinq boucles qui s'alimentent elles-mêmes [[doc-a doc-b]]. L'idée est utile pour penser, mais elle a un défaut : un récit en boucle paraît toujours cohérent, même quand un maillon manque. Nous n'avons donc pas repris les boucles. Nous présentons des liens séparés, que chacun peut contester un par un.</p>
<p>Le schéma ne montre pas non plus les amortisseurs : la sécurité sociale, la Banque centrale européenne, les marchés de l'énergie interconnectés ou l'épargne des ménages. Le FMI juge d'ailleurs l'économie belge résistante aux chocs successifs [[fmi]].</p>
"""

CRITIQUE = """
<h1>Autocritique : ce que ce site peut mal voir</h1>
<p class="chapo">Ce site part de deux synthèses existantes, complétées par une recherche menée en décembre 2026 avec l'aide d'une intelligence artificielle. Les trois étapes peuvent introduire des erreurs. Voici celles que nous avons trouvées, et celles que nous ne pouvons pas exclure.</p>

<h2>Les erreurs corrigées dans les synthèses de départ</h2>
<p>Les deux documents, appelés ici A et B, sont solides sur l'ensemble et richement référencés. La vérification a toutefois révélé des points à corriger.</p>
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
</tbody></table></div>

<h2>Ce que les deux synthèses ne voyaient pas</h2>
<ul>
<li>La surmortalité de l'été 2026 [[chaleur-en]].</li>
<li>La condamnation d'avril 2026 sur l'accueil des demandeurs d'asile et les astreintes impayées [[cedh astreintes]].</li>
<li>La baisse de la pauvreté des pensionnés [[cev]] et l'effet de l'âge de la pension sur les invalidités [[inami]].</li>
<li>La sécurité d'approvisionnement de l'hiver en cours [[elia-hiver]].</li>
</ul>
<p>Trois de ces oublis portent sur de bonnes nouvelles ou des nuances. Chercher des vulnérabilités conduit à en trouver.</p>

<h2>Des sources qui ont des intérêts</h2>
{{composition}}
<p>Nous avons marqué comme « partie prenante » les organisations qui défendent un secteur, une cause ou une position. Leurs chiffres peuvent être justes. Mais Assuralia plaide pour un partage du risque avec l'État, Euroclear est partie au litige russe et un parti choisit ce qu'il publie.</p>
<ul>
<li><strong>La presse sert souvent de relais.</strong> Plusieurs rapports de la Cour des comptes, d'agences de notation ou de l'OTAN n'ont été lus qu'à travers des articles.</li>
<li><strong>Une source circulaire a été écartée.</strong> Le document A citait un site du même auteur que ce dépôt. S'y référer aurait donné l'illusion d'une confirmation indépendante.</li>
<li><strong>Un site citoyen reste utilisé pour deux données</strong> : l'écart entre comptes OTAN et européens et la détention de la dette [[ouvalargent deficit-be]]. Elles sont signalées comme discutées.</li>
</ul>

<h2>Les limites de notre propre méthode</h2>
<ul>
<li><strong>Une lecture assistée.</strong> Les pages ont été lues par une intelligence artificielle, qui peut mal résumer un passage. Certaines l'ont été dans une copie enregistrée quelques jours plus tôt. Avant de citer un chiffre, ouvrez la source.</li>
<li><strong>Des documents inaccessibles.</strong> Nous n'avons pas pu lire le corps de l'enquête économique 2026 de l'OCDE, les rapports complets des agences de notation ni plusieurs tableaux de Statbel.</li>
<li><strong>Un tri subjectif.</strong> Les neuf domaines viennent en grande partie des synthèses de départ. Le logement, la démographie, l'agriculture, la biodiversité, la mobilité, les violences faites aux femmes ou les discriminations mériteraient leur propre page.</li>
<li><strong>Un biais francophone.</strong> La plupart des sources sont en français ou en anglais. Des analyses en néerlandais nous échappent, ce qui compte dans un pays où les diagnostics diffèrent selon la langue.</li>
<li><strong>Une photographie datée.</strong> Une partie des données de décembre 2026 sera révisée. La crise politique évolue chaque semaine.</li>
</ul>

<h2>Le mot « vulnérabilité » n'est pas neutre</h2>
<p>Il présente comme une faiblesse naturelle ce qui résulte parfois d'un choix. La surpopulation carcérale dépend de la politique pénale. Le déficit dépend d'arbitrages sur les impôts et les dépenses. Dire que « la Belgique est vulnérable » efface aussi une question : qui l'est, exactement ? Un ménage bruxellois mal logé et un détenteur de patrimoine financier ne vivent pas dans la même exposition.</p>
<p>Le même mot peut enfin servir à justifier l'urgence, et l'urgence à éviter le débat. C'est pourquoi chaque page se termine par les options en présence plutôt que par une recommandation.</p>

<h2>Comment contester ce site</h2>
<p>Les affirmations chiffrées et leurs sources sont réunies dans un <a href="donnees/affirmations.csv" download>fichier CSV</a>. Une erreur peut être signalée sur <a href="https://github.com/ouaisfieu/target/issues">la page de suivi du dépôt</a>. L'indication la plus utile est l'affirmation visée et la source qui la contredit.</p>
"""

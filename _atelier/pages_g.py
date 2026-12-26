"""Dossier « guerre hybride », deuxième partie : registre, contradictions, services vitaux, comparaison, bilan.

Même syntaxe que pages_f.py. En plus :
  {{i:total}}, {{i:iran}}, {{i:solide+violence}}   nombre d'incidents du registre qui répondent à ces critères
  {{registre}}                                     tableau filtrable des incidents
  {{v:solide}}, {{v:progres}}, {{v:discute}}, {{v:fragile}}   verdict de la page bilan
"""

PAGES = []

PAGES.append(dict(
 slug="registre", nav="Registre des incidents", titre="Registre : {{i:total}} incidents, et ce que l'on peut en prouver",
 resume="Aucune autorité belge ne publie la liste des actes hostiles attribués à des États. En voici une, de 2013 à 2026, avec le degré de preuve et la suite de chaque affaire. Elle réserve une surprise : la violence la mieux attribuée désigne l'Iran, pas la Russie.",
 carte="{{i:total}} incidents de 2013 à 2026, avec leur degré de preuve et leur suite judiciaire.",
 reperes=[],
 corps="""
<h2>Ce que le registre montre</h2>
<p>Sur {{i:total}} incidents, {{i:solide}} ont une origine établie et {{i:attribue}} sont attribués par une autorité. Les autres restent soupçonnés, au nombre de {{i:discute}}, ou non prouvés, au nombre de {{i:fragile}}.</p>
{{graphique:registre_etats}}
<p><strong>La violence attribuée désigne l'Iran.</strong> Le registre compte {{i:violence}} actes de violence. Trois sont reliés à l'Iran, par un jugement ou par le directeur de l'OCAM. Le quatrième vise un journaliste congolais, et le juge y voit un mobile politique. Aucun ne met la Russie en cause.</p>
<p><strong>La Russie est la plus présente, sans violence à ce jour.</strong> Elle apparaît dans {{i:russie}} incidents : menaces publiques, influence, sites saturés, navires, exportations illégales. L'alerte de décembre 2026 montre que les services craignent un changement de nature.</p>
<p><strong>Le gouvernement désigne rarement un État.</strong> Selon les Affaires étrangères, interrogées par la RTBF en septembre 2026, la seule attribution publique d'une menace hybride reste une cyberattaque reliée à la Chine en 2022 [[drones-150]]. L'expulsion de 21 Russes la même année n'entre pas dans ce compte. Les autres attributions viennent d'un juge, d'un service, d'un responsable ou de la presse.</p>
<p><strong>Le débat public suit une autre carte.</strong> Les six documents de travail à l'origine de ce site ne parlent pas des attaques de mars 2026 contre la communauté juive, et la première version de ce dossier non plus. Regarder surtout vers Moscou nous avait fait manquer l'essentiel de la violence.</p>
<p>Un registre compte ce qui a été rendu public, pas ce qui s'est passé. Sa répartition par pays reflète aussi l'attention des services et des médias.</p>

<h2>Les incidents</h2>
{{legende-attribution}}
{{registre}}

<h2>Comment une affaire entre dans ce registre</h2>
<ul>
<li>Elle touche la Belgique, une personne qui y vit ou une institution installée sur son sol.</li>
<li>Une autorité, un juge ou un média reconnu y évoque un État étranger, ou bien l'affaire est présentée comme une attaque hybride dans le débat public.</li>
<li>Une source ouverte permet de la vérifier.</li>
</ul>
<p>Nous retenons donc aussi des affaires où l'accusation tient mal. Les retirer donnerait au registre une solidité trompeuse. Les cyberattaques sans soupçon d'État se trouvent à la page <a href="numerique.html">Cyber et numérique</a>. La date d'une ligne sert de lien permanent, et l'ensemble existe en <a href="donnees/incidents.csv" download>fichier CSV</a>.</p>
<p>Aucun suspect n'est nommé. Une personne arrêtée est présumée innocente, et une condamnation peut faire l'objet d'un appel.</p>
""",
 liens=[],
 nuance="""<p>« Attribuée » ne veut pas dire prouvée. Pour les attaques de Liège et d'Anvers, l'accusation repose en Belgique sur la parole d'un haut responsable [[iran-ocam]]. Elle est plus solide depuis les poursuites engagées aux États-Unis [[iran-itv]], mais aucun juge belge ne s'est prononcé.</p>
<p>À l'inverse, « non prouvée » n'innocente personne.</p>""",
 inconnu="""<p>Ce registre est incomplet, sans que nous puissions dire de combien. Il lui manque les affaires jamais rendues publiques, celles que seule la presse néerlandophone a suivies et celles que nous n'avons pas trouvées. L'issue de plusieurs enquêtes n'est publiée nulle part, à notre connaissance.</p>""",
 debat="""<p>L'État devrait-il tenir ce registre lui-même ? Sa stratégie de sécurité promet de révéler l'origine d'une attaque étatique quand les conditions juridiques, techniques et politiques sont réunies [[sns-texte]]. Elle ne prévoit ni liste ni délai, et une seule attribution publique est connue [[drones-150]]. Un bilan annuel, même partiel, permettrait au Parlement et au public de juger. Il obligerait aussi les services à dire ce qu'ils ignorent, et pourrait révéler leurs méthodes à ceux qu'ils surveillent.</p>""",
))

PAGES.append(dict(
 slug="contradictions", nav="Contradictions belges", titre="Contradictions belges : ce que le pays s'inflige à lui-même",
 resume="La Belgique dénonce des pressions étrangères. Dans le même temps, elle achète du gaz russe, a laissé un groupe d'État chinois prendre un terminal et reste muette quand l'espion est un allié. Ces choix ont des raisons. Ils ont aussi un coût pour sa crédibilité.",
 carte="Gaz russe, ports chinois, espions alliés : six écarts entre les paroles et les actes.",
 reperes=[
  ("Part de la Russie dans le GNL importé par la Belgique en juillet 2026", "100 % [[gnl-continent]]", "discute"),
  ("Part de la Russie dans le GNL arrivé à Zeebrugge sur six mois, été 2026", "49 %, contre 36 % pour les États-Unis [[gnl-rtbf]]", "solide"),
  ("Achats belges de GNL russe, de 2022 à août 2026", "8,4 milliards d'euros selon les douanes, de 5 à 13 milliards selon la méthode [[warbalance]]", "discute"),
  ("Part du groupe chinois COSCO dans un terminal de Zeebrugge", "90 % depuis 2018 [[clingendael]]", "solide"),
  ("Marchandises envoyées illégalement en Russie dans l'affaire d'Uccle", "plus de 400 tonnes [[uccle-jugement]]", "solide"),
 ],
 corps="""
<h2>Condamner Moscou, acheter son gaz</h2>
<p>En juillet 2026, tout le gaz liquéfié importé par la Belgique venait de Russie, soit environ 400 000 tonnes [[gnl-continent]]. Sur six mois, la part russe à Zeebrugge était de 49 % [[gnl-rtbf]]. Une initiative privée évalue ces achats à 8,4 milliards d'euros depuis 2022, à partir des données douanières. Elle chiffre l'aide belge à l'Ukraine à 5,8 milliards, accueil des réfugiés et part européenne compris [[warbalance]].</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>L'interdiction européenne ne s'applique aux contrats de longue durée que le 1er janvier 2027 [[gnl-bt]]. Zeebrugge est une plaque tournante, et une partie du gaz repart vers d'autres pays. Tous gaz confondus, la Russie n'était en juillet que le troisième fournisseur, derrière la Norvège et le Royaume-Uni [[gnl-rtbf]]. L'ensemble des achats à la Russie a baissé de 60 % entre 2021 et 2025 [[warbalance]].</dd>
<dt>Notre jugement</dt><dd>C'était légal, et c'était un choix. Un pays qui héberge l'Union européenne et demande à ses citoyens de financer sa défense aurait dû expliquer cette facture. Elle est venue de la presse et d'initiatives privées.</dd>
</dl>

<h2>Surveiller les ports, après y avoir laissé entrer Pékin</h2>
<p>Le groupe d'État chinois COSCO détient 90 % d'un terminal à conteneurs de Zeebrugge depuis 2018 et 20 % d'un terminal d'Anvers depuis 2004. Un autre groupe chinois y possède 5 % [[clingendael]]. Ces prises de participation précèdent le filtrage des investissements, entré en vigueur en 2023.</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>L'institut Clingendael juge cette présence importante sur le plan stratégique, mais limitée dans la pratique. Ces parts représentent moins de 10 % de la capacité portuaire, et bien d'autres ports européens ont accepté les mêmes investisseurs [[clingendael]].</dd>
<dt>Notre jugement</dt><dd>Le premier refus d'un investissement, en juillet 2026 [[ide-liedekerke]], montre que l'outil fonctionne. Il ne regarde que vers l'avant. Aucune source lue n'annonce un réexamen des participations anciennes.</dd>
</dl>

<h2>Nommer Pékin, taire Londres</h2>
<p>En 2018, un rapport confidentiel du parquet fédéral a désigné le renseignement britannique comme l'auteur principal du piratage de Belgacom. Il l'accusait aussi d'avoir voulu saboter l'enquête. Le Premier ministre et le ministre de la Justice n'ont pas souhaité commenter [[belgacom]]. En 2022, le gouvernement a pourtant nommé publiquement des groupes de pirates chinois [[chine-2022]].</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>Un allié partage aussi des renseignements, et le perdre a un prix. Le rapport n'était pas public, et une accusation officielle demande des preuves que l'on accepte de montrer.</dd>
<dt>Notre jugement</dt><dd>Deux poids, deux mesures. Le Comité R a lui-même jugé en 2022 que les services prêtaient trop peu d'attention à l'espionnage, y compris celui de pays amis [[pegasus-r]]. On a appris en décembre 2026 qu'ils avaient relié l'espionnage de deux journalistes à un État, sans dire lequel [[politico]]. Le public ne sait donc pas s'il s'agit d'un adversaire ou d'un partenaire.</dd>
</dl>

<h2>Punir le terrorisme d'État, puis rendre son auteur</h2>
<p>En 2021, la justice belge a condamné un diplomate iranien à vingt ans de prison pour un projet d'attentat [[assadi]]. En mai 2023, la Belgique l'a échangé contre un travailleur humanitaire belge. L'Iran l'avait condamné à quarante ans de prison à l'issue d'un procès à huis clos [[assadi-echange]].</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>Un homme que la Belgique dit innocent était détenu depuis 455 jours [[assadi-echange]]. Un État a aussi des devoirs envers ses citoyens.</dd>
<dt>Notre jugement</dt><dd>C'est la décision la plus défendable de cette page, et peut-être la plus coûteuse. Le mouvement visé par l'attentat a parlé d'une rançon versée à la prise d'otages [[assadi-echange]]. Aucune source ne relie cet échange aux attaques de 2026. Le risque d'encourager la méthode, lui, était connu.</dd>
</dl>

<h2>Exiger la vérité, transmettre une fausse image</h2>
<p>À l'automne 2025, le ministre de la Défense a transmis à un journaliste la vidéo d'un prétendu grand drone. C'était un hélicoptère de la police [[pano-dw]]. Des documents internes, cités par l'opposition écologiste, font état d'un premier avertissement le 6 novembre et d'un rapport définitif le 12. Devant le Parlement, le ministre a daté sa découverte du 19 novembre [[video-bt]].</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>Les avis se contredisaient. Le 4 novembre, le contrôle aérien affirmait à la Défense qu'il ne s'agissait certainement pas d'un hélicoptère. Le renseignement militaire n'a conclu que le 18 [[video-dronewatch]].</dd>
<dt>Notre jugement</dt><dd>L'erreur de départ est excusable. L'avoir laissée circuler après un avertissement interne ne l'est pas. Aucune puissance étrangère n'a eu à fabriquer cette fausse nouvelle.</dd>
</dl>

<h2>Accueillir des opposants, sans les prévenir du danger</h2>
<p>Un journaliste congolais réfugié a été agressé à Tirlemont en août 2025. Le Comité R conclut que la Sûreté disposait d'assez d'éléments pour alerter la police, la justice et la personne menacée. Elle ne l'a pas fait. Le renseignement militaire n'avait pas de documentaliste permanent entre fin 2023 et fin 2025, ni de base de données centrale [[tirlemont-r]]. L'homme a de nouveau été attaqué en avril 2026 [[tirlemont]].</p>
<dl class="contre">
<dt>Ce qui se défend</dt><dd>La Sûreté jugeait les menaces imprécises et improbables [[tirlemont-r]]. Un service qui alerte pour chaque rumeur n'est plus écouté.</dd>
<dt>Notre jugement</dt><dd>C'est l'échec le plus concret du registre. L'information existait, et elle n'a pas atteint celui qu'elle devait protéger. L'OCAM, de son côté, n'a ni définition ni statistique sur les menaces contre les opposants [[opposants-ocam]].</dd>
</dl>
""",
 liens=[
  ("energie", "Les contrats de gaz russe ont duré près de cinq ans après l'invasion de l'Ukraine.", "etabli", "gnl-bt"),
  ("infrastructures", "Des groupes chinois détiennent des parts dans des terminaux portuaires belges.", "etabli", "clingendael"),
  ("euroclear", "La crédibilité de la Belgique dans ce dossier dépend aussi de sa cohérence sur le gaz.", "hypothese", "gnl-rtbf"),
 ],
 nuance="""<p>Peu d'États résisteraient à cet exercice. D'autres pays européens achètent du gaz russe [[gnl-rtbf]] et détiennent des terminaux en commun avec des groupes chinois [[clingendael]]. Une démocratie se contredit au grand jour, parce que sa presse, ses juges et ses organes de contrôle publient ce qui la gêne. Presque tout ce qui figure ici vient d'eux.</p>""",
 inconnu="""<p>Nous ne savons pas quelle part du gaz russe débarqué à Zeebrugge a été consommée en Belgique. Nous n'avons pas trouvé de justification officielle détaillée des silences sur Belgacom et sur les journalistes espionnés. Les raisons peuvent être sérieuses. Elles ne sont pas publiques.</p>""",
 debat="""<p>Une contradiction assumée vaut mieux qu'une vertu affichée. Le gouvernement aurait pu dire : nous achetons ce gaz jusqu'à telle date, pour telles raisons, et voici ce que cela coûte. Ce serait inconfortable. Ce serait aussi la meilleure défense contre ceux qui exploitent l'hypocrisie des démocraties.</p>""",
))

PAGES.append(dict(
 slug="services-vitaux", nav="Services vitaux", titre="Soixante-douze heures : ce qui tient, ce qui lâche",
 resume="L'État demande aux ménages de pouvoir tenir trois jours. Privés d'électricité, plusieurs services dont ils dépendent lâcheraient bien avant. Cette page rassemble les durées connues, quelle que soit la cause de la panne, et ne désigne aucun site.",
 carte="Deux heures de réseau mobile, 96 jours de pétrole : ce qui tient et ce qui lâche en cas de coupure.",
 reperes=[
  ("Réseau mobile après une coupure générale", "environ 2 heures [[blackout]]", "discute"),
  ("Antennes du réseau radio des secours", "de 8 à 24 heures, selon un document de 2018 [[astrid]]", "discute"),
  ("Coût estimé d'une journée de panne générale", "environ 1 milliard d'euros [[blackout]]", "fragile"),
  ("Hôpitaux dont la sécurité numérique est jugée insuffisante", "76,2 % [[hopitaux-cyber]]", "solide"),
  ("Réserves de pétrole, juin 2026", "environ 96 jours, pour un minimum européen de 90 [[petrole]]", "solide"),
  ("Ménages avec un kit d'urgence, même partiel", "moins d'un sur cinq [[guide-urgence]]", "solide"),
 ],
 corps="""
<h2>Le trou des premières heures</h2>
<p>Le Centre de crise recommande de pouvoir vivre 72 heures sans aide [[guide-urgence]]. En cas de panne générale, le réseau mobile tomberait après environ deux heures [[blackout]]. Or une alerte officielle arrive surtout par téléphone.</p>
<p>Nous en déduisons une faiblesse que les sources lues ne formulent pas ainsi : l'État prévoit trois jours d'autonomie, mais son principal moyen de parler à la population pourrait s'éteindre dès les premières heures. La radio à piles du kit n'est donc pas un gadget. C'est peut-être son objet le plus utile, si les émetteurs restent alimentés. La RTBF estime ses propres batteries à environ cinq heures [[blackout]].</p>

<h2>Service par service</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Service</th><th scope="col">Ce que l'on sait</th><th scope="col">Le point faible</th></tr></thead>
<tbody>
<tr><th scope="row">Électricité</th><td>Le réseau peut redémarrer sans aide extérieure, grâce notamment à une centrale hydraulique [[blackout]].</td><td>Tout le reste en dépend. Aucun exercice général n'a publié ses résultats.</td></tr>
<tr><th scope="row">Radio des secours</th><td>Les antennes tiennent de 8 à 24 heures sur batterie, davantage à la campagne qu'en ville [[astrid]].</td><td>Le document date de 2018. Nous n'avons pas trouvé de mise à jour.</td></tr>
<tr><th scope="row">Paiements</th><td>Le 30 mars 2026, la panne d'un seul prestataire a bloqué les cartes de débit et les distributeurs [[bancontact]].</td><td>Un point de passage unique. Le gouverneur de la Banque nationale conseille de garder un peu d'argent liquide [[liquide]].</td></tr>
<tr><th scope="row">Hôpitaux</th><td>En janvier 2026, une cyberattaque a fait annuler 70 opérations en un jour dans un hôpital anversois [[hopital-attaque]].</td><td>Trois hôpitaux sur quatre sont mal protégés, pour une aide de 15 millions d'euros par an [[hopitaux-cyber]].</td></tr>
<tr><th scope="row">Médicaments</th><td>Un outil de suivi des stocks a été approuvé en juillet 2026 [[medicaments]].</td><td>Suivre une pénurie n'est pas constituer une réserve.</td></tr>
<tr><th scope="row">Carburant</th><td>Le pays dépasse le minimum européen, avec environ 96 jours de stock [[petrole]].</td><td>Le plan de répartition d'urgence date de mai 2026. Il applique une directive de 2009 [[petrole-plan]].</td></tr>
<tr><th scope="row">Alerte</th><td>BE-Alert a servi pendant l'incendie des Fagnes en août 2026, jusqu'à 147 000 destinataires [[fagnes-chambre]].</td><td>Le système dépend des réseaux de téléphonie.</td></tr>
<tr><th scope="row">Abris</th><td>Le Centre de crise n'a pas de stratégie. Le ministre de la Défense propose d'adapter les futurs parkings souterrains [[abris]].</td><td>Une idée lancée en 2025, sans texte trouvé depuis.</td></tr>
</tbody></table></div>

<h2>Ce qui est solide</h2>
<p>Les réserves de pétrole sont suffisantes, les alertes ont fonctionné dans une vraie crise, et une campagne de préparation de quatre ans a commencé en avril 2026 [[prets-ensemble]]. En juin 2026, un premier plan national de défense a réuni l'État fédéral, les Régions et les Communautés autour des ports, des routes, des soins et du numérique [[shield]].</p>
<p>Notre réserve porte sur la preuve. Ce plan doit encore être testé, et ni son budget ni son calendrier ne figurent dans les sources lues [[shield]].</p>

<h2>Une directive de 2009, appliquée en 2026</h2>
<p>Le plan pétrolier résume une habitude belge. L'Union demandait depuis 2009 des procédures d'urgence pour répartir le carburant. La Belgique les a adoptées dix-sept ans plus tard, pendant une guerre qui menaçait les livraisons [[petrole-plan petrole]]. Le texte est bon. Il est arrivé quand on en avait besoin, et non avant.</p>
""",
 liens=[
  ("energie", "Une coupure d'électricité arrête en quelques heures les autres services vitaux.", "etabli", "blackout"),
  ("sante", "Une cyberattaque a déjà bloqué des opérations dans un hôpital belge.", "etabli", "hopital-attaque"),
  ("numerique", "Les paiements par carte reposent sur un très petit nombre de prestataires.", "etabli", "bancontact"),
  ("social", "Les ménages modestes ont moins de place et d'argent pour se préparer.", "hypothese", "guide-urgence"),
 ],
 nuance="""<p>Aucune des pannes citées n'a été attribuée à un État. Une panne informatique, une tempête ou une erreur produisent les mêmes effets. C'est justement l'argument en faveur de ces dépenses : elles servent même si l'attaque ne vient jamais.</p>""",
 inconnu="""<p>Les sources lues ne disent rien d'utile sur l'eau potable, les égouts, les maisons de repos, les prisons ou les patients soignés à domicile. L'autonomie réelle des groupes électrogènes n'est pas publiée. Une partie de ces silences protège les sites. Une autre pourrait cacher l'absence d'inventaire.</p>""",
 debat="""<p>Qui doit payer pour des batteries, des stocks et des lits vides ? Un opérateur privé n'a pas intérêt à financer une heure d'autonomie que personne ne lui demande. Un minimum légal coûterait aux clients. Ne rien fixer reporte le coût sur le jour de la crise, et sur ceux qui n'ont pas pu se préparer.</p>""",
))

PAGES.append(dict(
 slug="comparaison", nav="Comparaison", titre="Comparaison : une population moyenne, une justice en retrait",
 resume="Face aux menaces hybrides, les Belges se sentent aussi bien préparés que la moyenne des Européens. En revanche, le pays qui héberge l'Union et l'OTAN condamne très peu d'espions. Et il n'a rien de comparable aux abris finlandais.",
 carte="Deux condamnations pour espionnage en dix-sept ans, contre dix-neuf en Estonie.",
 reperes=[
  ("Personnes condamnées pour espionnage en Belgique, de 2008 à 2024", "2, sur 70 en Europe [[foi]]", "solide"),
  ("Belges qui se sentent bien préparés à une catastrophe, 2024", "37 %, comme la moyenne européenne [[prepares-ue]]", "solide"),
  ("Places dans les abris finlandais", "environ 4,8 millions [[finlande]]", "solide"),
  ("Dépenses de défense belges, 2026", "2 % du PIB, contre 2,53 % pour l'Europe et le Canada [[clashreport]]", "solide"),
 ],
 corps="""
<h2>Condamner les espions : la Belgique loin derrière</h2>
{{graphique:condamnations}}
<p>L'agence de recherche de la défense suédoise a compté les personnes condamnées pour espionnage en Europe entre 2008 et 2024. La Belgique n'en a que deux. Pour les auteurs, il est très peu probable que cela reflète la réalité dans la capitale administrative et politique de l'Union [[foi]].</p>
<p>Le chiffre mesure la justice, pas l'espionnage. L'Estonie condamne beaucoup parce qu'elle cherche, et parce que sa loi le permet. La Belgique préfère expulser et refuser des visas [[vsse]]. Surtout, son Code pénal ne visait pas l'espionnage en temps de paix avant avril 2024 [[vsse24]]. Le reproche porte donc sur un retard législatif de plusieurs décennies.</p>

<h2>Juger le sabotage : l'exemple de ses voisins</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Pays</th><th scope="col">Affaire</th><th scope="col">Résultat</th></tr></thead>
<tbody>
<tr><th scope="row">Royaume-Uni</th><td>L'incendie d'un entrepôt londonien, avec le soutien du groupe Wagner selon l'accusation.</td><td>Dix-sept et douze ans de prison en octobre 2025, les premières peines fondées sur une loi de 2023 [[londres]].</td></tr>
<tr><th scope="row">Allemagne</th><td>Des colis de test envoyés pour préparer des sabotages, à l'initiative d'une entité russe.</td><td>Une condamnation à quinze mois en août 2026, et deux acquittements faute de preuves [[stuttgart]].</td></tr>
<tr><th scope="row">Belgique</th><td>Les attaques contre la communauté juive, attribuées à l'Iran.</td><td>Sept suspects arrêtés en juin 2026, aucun procès annoncé [[synagogue-arrets]].</td></tr>
</tbody></table></div>
<p>Les deux acquittements allemands comptent autant que la condamnation. Un procès public établit qui savait, qui ignorait et qui commandait. Une attribution faite par un ministre ou un service ne permet pas cette vérification.</p>

<h2>Préparer la population</h2>
{{graphique:prepares}}
<p>En 2024, la Belgique se situait exactement dans la moyenne européenne et devant les Pays-Bas. Le sentiment d'être prêt n'est pas une préparation. Neuf Européens sur cent seulement connaissaient le plan de leur pays, contre une vingtaine en Suède et en Finlande [[prepares-ue]].</p>
<p>La durée d'autonomie conseillée varie aussi : 72 heures en Belgique et aux Pays-Bas, une semaine en Suède, dix jours dans l'idéal en Allemagne [[72h-ue]]. La Finlande dispose d'environ 50 500 abris pour 4,8 millions de personnes [[finlande]]. La Suède consacre environ 12 milliards de couronnes à la défense civile de 2026 à 2028 [[suede]]. La Belgique n'a pas de stratégie d'abris [[abris]].</p>

<h2>Ce que la Belgique fait mieux que d'autres</h2>
<p>Un institut de La Haye cite sa coopération entre État et entreprises en cybersécurité comme un exemple et ne lui trouve qu'un retard mineur dans ce domaine [[hcss]]. Elle a aussi saisi un pétrolier sous faux pavillon [[ethera-bt]], et son organe de contrôle des services publie des rapports d'une rare franchise [[tirlemont-r comite-r]].</p>
""",
 liens=[
  ("justice", "Des parquets surchargés instruisent lentement des dossiers complexes.", "hypothese", "etat-droit"),
  ("securite", "La dépense militaire se situe au niveau de l'ancien objectif de l'OTAN, 2 % du PIB.", "etabli", "clashreport"),
 ],
 nuance="""<p>La Finlande partage plus de mille kilomètres de frontière avec la Russie. Son système repose sur le service militaire, une petite population et une culture politique propre. L'étude citée prévient qu'il ne se transpose pas tel quel [[finlande]]. La comparaison indique ce qui est possible, pas ce qu'il faudrait copier.</p>""",
 inconnu="""<p>L'étude suédoise ne détaille pas les deux condamnations belges dans la version que nous avons lue, un article qui la résume. Aucune comparaison européenne ne porte à la fois sur les hôpitaux, les abris, la justice et l'information. Un classement général de la Belgique n'aurait donc pas de base sérieuse, et nous n'en proposons pas.</p>""",
 debat="""<p>Faut-il plus de procès ? Une expulsion est rapide et ne révèle rien des méthodes des services. Un procès dure des années et peut échouer, comme le montrent le classement de l'affaire de l'ancien élu [[elu-chine]] et les acquittements allemands. Mais lui seul transforme un soupçon en fait que chacun peut vérifier.</p>""",
))

PAGES.append(dict(
 slug="bilan", nav="Bilan", titre="Bilan : notre jugement, fonction par fonction",
 resume="Les autres pages présentent des faits et des options. Celle-ci prend position. Douze fonctions sont jugées sur des preuves publiques, avec ce qui nous ferait changer d'avis. Notre conclusion : la Belgique écrit de bonnes lois, souvent en retard, et elle a réduit ce qui sert à secourir.",
 carte="Douze fonctions jugées, de « solide » à « défaillant », avec ce qui changerait notre avis.",
 reperes=[],
 corps="""
<h2>Comment nous jugeons</h2>
<p>Un verdict repose sur trois questions. La fonction est-elle remplie aujourd'hui ? Les moyens augmentent-ils ou diminuent-ils ? Quelqu'un de l'extérieur peut-il le vérifier ? Nous ne donnons pas de note chiffrée, car elle suggérerait une précision que nous n'avons pas.</p>
{{legende-verdict}}

<h2>Douze fonctions</h2>
<div class="defile"><table class="verdicts">
<thead><tr><th scope="col">Fonction</th><th scope="col">Verdict</th><th scope="col">Pourquoi</th><th scope="col">Ce qui nous ferait changer d'avis</th></tr></thead>
<tbody>
<tr><th scope="row">Contrôler les services secrets</th><td>{{v:solide}}</td><td>Le Comité R publie des rapports sévères, interdit des collectes illégales, 12 en 2025, et réforme environ 30 % des refus d'habilitation contestés [[comite-r-2025]].</td><td>Un affaiblissement de ses pouvoirs dans la prochaine loi sur les services.</td></tr>
<tr><th scope="row">Coopérer avec les alliés</th><td>{{v:solide}}</td><td>Trois pays ont prêté main-forte pendant la crise de novembre 2025 [[egmont-drones]]. La saisie du pétrolier était franco-belge [[ethera-bt]], et l'alerte de décembre venait d'un service allié [[alerte-crimesite]].</td><td>Une crise qui touche plusieurs pays à la fois.</td></tr>
<tr><th scope="row">Filtrer les investissements</th><td>{{v:solide}}</td><td>191 dossiers notifiés en un an, et un premier refus en juillet 2026 [[ide-pwc ide-liedekerke]].</td><td>Une prise de contrôle sensible qui aurait échappé au filtre.</td></tr>
<tr><th scope="row">Surveiller la mer du Nord</th><td>{{v:progres}}</td><td>Six pays coopèrent [[mer-nord]], et la Belgique a osé une saisie [[ethera-bt]].</td><td>Un bilan public, même partiel, des mouvements suspects.</td></tr>
<tr><th scope="row">Coordonner l'État et les Régions</th><td>{{v:progres}}</td><td>Le premier plan de défense commun depuis la guerre froide date de juin 2026 [[shield]].</td><td>Un exercice national dont les conclusions sont publiées.</td></tr>
<tr><th scope="row">Protéger les réseaux informatiques</th><td>{{v:discute}}</td><td>La loi est venue tôt. Mais la plupart des entités fédérales risquent de manquer l'échéance d'avril 2027 [[nis2]], et trois hôpitaux sur quatre sont mal protégés [[hopitaux-cyber]].</td><td>Une administration fédérale en règle à la date qu'elle impose aux autres.</td></tr>
<tr><th scope="row">Protéger les entités critiques</th><td>{{v:discute}}</td><td>L'Europe attendait la loi pour octobre 2024. Elle a été votée en décembre 2025 [[cer-loi]]. Les entreprises de défense réclament encore le droit de brouiller des drones [[sabotage-bt]].</td><td>Des plans de résilience appliqués en 2027, avec un nombre d'entités rendu public.</td></tr>
<tr><th scope="row">Juger les actes hostiles</th><td>{{v:discute}}</td><td>Deux condamnations pour espionnage en dix-sept ans [[foi]]. En 2026, des peines lourdes sont tombées pour des exportations illégales [[uccle-jugement]] et pour l'agression d'un opposant [[tirlemont]].</td><td>Un procès sur les attaques de mars 2026, ou un premier jugement fondé sur la loi de 2024.</td></tr>
<tr><th scope="row">Prévenir les personnes menacées</th><td>{{v:fragile}}</td><td>La Sûreté avait assez d'éléments, mais n'a averti ni la police ni la victime [[tirlemont-r]]. L'OCAM n'a pas de critères pour les opposants [[opposants-ocam]].</td><td>Une directive sur l'alerte des personnes menacées, comme le demande le Comité R.</td></tr>
<tr><th scope="row">Dire ce que l'on sait</th><td>{{v:fragile}}</td><td>Une vidéo fausse diffusée malgré un avertissement [[video-bt]], des totaux contradictoires [[chambre-drones drones-42]], un État espion non nommé [[politico]] et une seule attribution officielle depuis 2022 [[drones-150]].</td><td>Un bilan annuel des attributions, avec leur degré de certitude.</td></tr>
<tr><th scope="row">Secourir la population</th><td>{{v:fragile}}</td><td>La Protection civile est passée de 420 à 197 professionnels, et de 600 à 123 volontaires [[protection-civile]]. C'est une décision, pas un accident.</td><td>Des effectifs en hausse et une troisième implantation.</td></tr>
<tr><th scope="row">Tenir trois jours</th><td>{{v:fragile}}</td><td>Moins d'un ménage sur cinq a un kit, même partiel [[guide-urgence]]. Le réseau mobile tiendrait environ deux heures [[blackout]], et il n'existe pas de stratégie d'abris [[abris]].</td><td>Une autonomie minimale imposée aux réseaux, et une aide aux ménages modestes.</td></tr>
</tbody></table></div>

<h2>Nos trois reproches les plus graves</h2>
<p><strong>Avoir réduit de moitié ceux qui secourent.</strong> La réforme de 2019 n'a laissé que deux casernes, et les effectifs professionnels ont été réduits de plus de moitié. Aucun gouvernement ne l'a corrigée ensuite. Il a fallu l'incendie des Fagnes pour que le ministre de l'Intérieur parle de réévaluer les implantations [[protection-civile]]. Aucun adversaire n'a fait autant de tort à cette capacité.</p>
<p><strong>Avoir abîmé la parole publique.</strong> Lors de la crise des drones, l'État a parlé avant de savoir, puis tardé à se corriger. La justice n'a trouvé aucune infraction pénale dans les achats qui ont suivi [[drones-parquet]]. Le service d'audit fédéral a refusé deux fois de les examiner, et la Cour des comptes a été chargée du contrôle [[drones-audit]]. Le jour où une attaque sera prouvée, il faudra que les gens y croient.</p>
<p><strong>Avoir laissé un homme sans avertissement.</strong> L'agression de Tirlemont montre ce que coûte une information mal partagée. Le même défaut avait été relevé en 2021 dans l'affaire d'un militaire radicalisé et armé. Le Comité R parlait déjà d'erreurs graves à tous les niveaux du renseignement militaire [[conings]].</p>

<h2>Ce qui relève de la malchance, ou des autres</h2>
<p>Être juste demande aussi de retirer de la liste ce que la Belgique ne maîtrise pas. Elle n'a pas choisi d'être la cible de Moscou à cause d'<a href="euroclear.html">Euroclear</a> : le gel des avoirs est une décision européenne, et le risque est resté belge. Les grandes plateformes dépendent de régulateurs étrangers. En 2025, 62 des 65 plaintes recevables ont été transmises à d'autres pays, dont 50 à l'Irlande [[dsa]]. Enfin, la guerre au Moyen-Orient et la fin du gaz russe pèsent sur tous ses voisins.</p>

<h2>Qui peut agir</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Responsable</th><th scope="col">Ce qui dépend de lui</th><th scope="col">Difficulté réelle</th></tr></thead>
<tbody>
<tr><th scope="row">Le prochain gouvernement fédéral</th><td>Reconstruire la Protection civile, publier un bilan des attributions, fixer une autonomie minimale des réseaux.</td><td>Un budget à redresser et une formation qui peut durer.</td></tr>
<tr><th scope="row">Le ministre de la Défense</th><td>Séparer la communication politique de l'information vérifiée.</td><td>La pression des médias pendant une alerte.</td></tr>
<tr><th scope="row">Les Régions et les Communautés</th><td>Les ponts, les ports, les hôpitaux et l'éducation aux médias.</td><td>Des moyens inégaux et des calendriers différents.</td></tr>
<tr><th scope="row">Le Parlement</th><td>Suivre l'audit des achats, débattre des nouveaux pouvoirs des services et réclamer des chiffres.</td><td>Un accès limité aux documents classifiés.</td></tr>
<tr><th scope="row">Les services de renseignement</th><td>Un protocole de partage et une règle d'alerte, demandés par le Comité R [[tirlemont-r]].</td><td>La protection des sources.</td></tr>
</tbody></table></div>

<h2>Les promesses à vérifier</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Échéance</th><th scope="col">Engagement</th><th scope="col">État connu au 26 décembre 2026</th></tr></thead>
<tbody>
<tr><th scope="row">Décembre 2026</th><td>Audit définitif de la Cour des comptes sur l'achat de matériel antidrone [[drones-audit]].</td><td>Aucune publication trouvée.</td></tr>
<tr><th scope="row">1er janvier 2027</th><td>Fin des contrats de gaz liquéfié russe de longue durée [[gnl-bt]].</td><td>Dernier navire attendu le 24 décembre [[gnl-bt]].</td></tr>
<tr><th scope="row">Avril 2027</th><td>Mise en conformité des administrations avec la loi sur la cybersécurité.</td><td>La plupart risquent d'être en retard [[nis2]].</td></tr>
<tr><th scope="row">2027</th><td>Plans de résilience des entités critiques [[cer-strategie]].</td><td>Le nombre d'entités n'est pas publié.</td></tr>
<tr><th scope="row">Sans date</th><td>Vote du projet sur les brouilleurs de drones [[loi-brouilleurs]].</td><td>Gouvernement démissionnaire.</td></tr>
<tr><th scope="row">Sans date</th><td>Indicateurs mesurables de la stratégie de sécurité [[sns-texte]].</td><td>Annoncés « quand c'est possible », sans échéance.</td></tr>
<tr><th scope="row">Jusqu'en 2030</th><td>Campagne de préparation de la population [[prets-ensemble]].</td><td>Première année en cours.</td></tr>
</tbody></table></div>
<p>Cette liste est le meilleur moyen de nous contredire. Une promesse tenue doit faire monter le verdict correspondant.</p>
""",
 liens=[],
 nuance="""<p>Nous jugeons depuis des sources publiques, ce qui désavantage les services dont les succès restent secrets. Et nous jugeons après coup. En novembre 2025, un responsable qui n'aurait rien fait face à des signalements de drones serait critiqué ici pour son inaction.</p>
<p>Le verdict « défaillant » vise une fonction, pas les personnes qui l'exercent. Les agents de la Protection civile ont prêté 2 674 heures de travail aux Fagnes depuis une seule des deux casernes [[fagnes-chambre]].</p>""",
 inconnu="""<p>Nous n'avons eu accès à aucun document classifié ni mené d'entretien. Le plan de défense de juin 2026 n'est connu que par son annonce. Un verdict pourrait changer si son contenu était publié.</p>""",
 debat="""<p>Un site doit-il juger ? Ailleurs, nous présentons des options. Ici, nous avons choisi de conclure, parce qu'une critique sans verdict laisse croire que toutes les positions se valent. Le lecteur dispose des mêmes sources que nous et peut arriver à un autre classement.</p>""",
))

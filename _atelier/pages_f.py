"""Dossier « guerre hybride », première partie : six pages. La suite est dans pages_g.py. Syntaxe : voir pages_a.py.

En plus : {{a:solide}}, {{a:attribue}}, {{a:discute}} et {{a:fragile}} affichent le degré d'attribution à un État étranger,
et la clé « liens » remplace les liens du schéma général.
"""

PAGES = []

PAGES.append(dict(
 slug="guerre-hybride", nav="Vue d'ensemble", titre="Guerre hybride : trier les faits, les soupçons et les récits",
 resume="La Belgique subit des pressions réelles : attaques attribuées à l'Iran, menaces russes, espionnage chinois. Mais l'épisode le plus médiatisé, celui des drones de 2025, n'a produit aucune preuve matérielle. Ce dossier sépare ce qui est établi de ce qui est supposé, puis juge la réponse belge.",
 carte="Qui agit contre la Belgique, sur quelles preuves, et pourquoi le mot « hybride » pose problème.",
 reperes=[
  ("Attaques violentes attribuées à un État par le directeur de l'OCAM en 2026", "2, à Liège et à Anvers, sans blessé [[iran-ocam]]", "discute"),
  ("Personnes condamnées pour espionnage, de 2008 à 2024", "2 [[foi]]", "solide"),
  ("Preuve matérielle de drones hostiles", "aucune rendue publique [[drones-42 pano-bt]]", "solide"),
  ("Part des acteurs étatiques dans les menaces signalées à l'OCAM en 2025", "2 % de 157 signalements [[ocam-rapport]]", "discute"),
  ("Belges qui voient dans l'invasion de l'Ukraine une menace pour leur pays", "72 % [[eurobarometre]]", "solide"),
  ("Belges favorables au soutien européen à l'Ukraine", "76 % [[eurobarometre]]", "solide"),
 ],
 corps="""
<h2>Un mot commode, une notion floue</h2>
<p>La « guerre hybride » désigne des actions hostiles menées sous le seuil de la guerre ouverte : espionnage, sabotage, cyberattaques, désinformation, pressions économiques. Samuel Longuet, chercheur au GRIP, parle d'un concept « fourre-tout ». Des alliés de la Belgique, comme les États-Unis, entreraient aussi dans la définition [[grip-hybride]].</p>
<p>La critique vient également des juristes. Michael Schmitt et Ryan Goodman demandent d'abandonner le mot pour les sabotages violents. Quand un État en est l'auteur, écrivent-ils, il s'agit d'un recours à la force interdit par la Charte des Nations unies. Le terme « hybride » en masquerait la gravité [[justsecurity]].</p>
<p>Les deux objections vont dans des sens opposés. La première craint que le mot justifie une réponse militaire à des problèmes civils. La seconde craint qu'il excuse l'inaction. Nous gardons l'expression parce que les institutions l'utilisent, et nous précisons à chaque fois l'acte dont il s'agit.</p>

<h2>Qui fait quoi ?</h2>
<p>Nous avons recensé {{i:total}} incidents depuis 2013 dans un <a href="registre.html">registre</a> qui indique, pour chacun, le degré de preuve et la suite judiciaire. Voici ce qu'il en ressort, État par État.</p>
{{legende-attribution}}
<div class="defile"><table class="large3">
<thead><tr><th scope="col">État</th><th scope="col">Établi ou attribué par une autorité</th><th scope="col">Soupçonné ou non prouvé</th></tr></thead>
<tbody>
<tr><th scope="row">Iran</th><td>Un attentat déjoué en 2018, jugé en Belgique [[assadi]]. Une explosion devant une synagogue de Liège et l'incendie d'une voiture à Anvers en mars 2026, selon le directeur de l'OCAM [[iran-ocam]].</td><td>Le rôle exact des sept personnes arrêtées en juin 2026 [[synagogue-arrets]].</td></tr>
<tr><th scope="row">Russie</th><td>Des menaces publiques à propos d'Euroclear [[vsse]], une condamnation d'Euroclear à Moscou [[bankinglaw]], un réseau d'influence au Parlement européen [[voice]] et un pétrolier sous faux pavillon [[ethera-bt]].</td><td>Les drones de 2025 [[drones-42]], les pannes de GPS [[gps-dh]], l'agent présumé d'Anvers [[agent-anvers]] et l'alerte de Noël 2026 [[alerte-crimesite]].</td></tr>
<tr><th scope="row">Chine</th><td>Le piratage de l'Intérieur et de la Défense, attribué par le gouvernement en 2022 [[chine-2022]]. Des contacts et des paiements avec un ancien élu, sans infraction prouvée [[elu-chine]].</td><td>Le piratage des courriels de la Sûreté [[surete-piratee]] et la plateforme d'Alibaba à Liège [[cainiao]].</td></tr>
<tr><th scope="row">Rwanda et RD Congo</th><td>Un logiciel espion contre un journaliste belge, très probablement à l'initiative du Rwanda [[pegasus-rwanda]].</td><td>Le commanditaire d'une agression contre un opposant congolais, que le juge qualifie de politique [[tirlemont]].</td></tr>
<tr><th scope="row">Des alliés</th><td>Aucune attribution officielle.</td><td>Le renseignement britannique, désigné par un rapport confidentiel du parquet pour le piratage de Belgacom [[belgacom]].</td></tr>
</tbody></table></div>
<p>Les actes violents les mieux attribués désignent donc l'Iran. Aucun acte violent commis en Belgique n'est aujourd'hui attribué officiellement à la Russie. Cela n'innocente personne : un service étranger prudent chercherait précisément à produire le doute.</p>
<p>Le gouvernement belge désigne rarement un État. Selon les Affaires étrangères, sa seule attribution publique d'une menace hybride reste une cyberattaque reliée à la Chine en 2022 [[drones-150]].</p>

<h2>Les enchaînements, maillon par maillon</h2>
<p>Les documents C et D décrivent un système où chaque faiblesse alimente les autres [[doc-c doc-d]]. Nous avons testé leurs principaux enchaînements.</p>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Enchaînement affirmé</th><th scope="col">Ce qui l'appuie</th><th scope="col">Ce qui manque</th></tr></thead>
<tbody>
<tr><th scope="row">Les avoirs russes attirent des actes hostiles</th><td>Les menaces du renseignement russe [[vsse]] et l'avis de la Défense, qui parle de l'hypothèse la plus plausible pour les drones [[pano-bt]].</td><td>Une preuve formelle, comme la Défense le reconnaît.</td></tr>
<tr><th scope="row">Le trafic de drogue fournit des exécutants</th><td>Des États recrutent des personnes au passé criminel [[egmont-drones]].</td><td>Une affaire belge reliant un réseau de la cocaïne à un service étranger. Le document C le reconnaît aussi [[doc-c]].</td></tr>
<tr><th scope="row">L'éclatement des compétences ralentit la réponse</th><td>L'Institut Egmont voit dans les drones un révélateur de ces coutures entre police, armée et aviation civile [[egmont-drones]].</td><td>Une mesure du retard, ou une comparaison avec un État centralisé.</td></tr>
<tr><th scope="row">Un fournisseur piraté en atteint beaucoup d'autres</th><td>Un recensement privé compte 49 attaques passées par un fournisseur sur 156 [[fmcyber]].</td><td>Les auteurs. Ils ne sont nommés que dans 14 cas sur 156, et jamais comme un État.</td></tr>
<tr><th scope="row">La désinformation use le soutien à l'Ukraine</th><td>La Sûreté décrit des récits qui visent cet effet [[vsse]].</td><td>L'effet lui-même. Fin 2025, 76 % des Belges approuvaient encore ce soutien [[eurobarometre]].</td></tr>
</tbody></table></div>

<h2>Le risque de se tromper de cible</h2>
<p>Pour l'Institut Egmont, une attaque hybride cherche moins à détruire qu'à distraire. Une réaction excessive peut donc servir l'adversaire [[egmont-drones]]. Yannick Quéau, du GRIP, juge que la Belgique n'est pas prête, mais aussi que la défense militaire ne protège ni de la désinformation ni de l'ingérence [[grip-prete]].</p>
<p>Une <a href="contradictions.html">page</a> examine ce que la Belgique s'inflige à elle-même, une <a href="comparaison.html">autre</a> la compare à ses voisins, et le <a href="bilan.html">bilan</a> prend position. Les <a href="euroclear.html">avoirs russes</a>, la <a href="numerique.html">cybersécurité</a> et le <a href="securite.html">budget de la défense</a> ont déjà leur page.</p>
""",
 liens=[
  ("euroclear", "Les avoirs russes placent la Belgique au centre d'un conflit qui la dépasse.", "etabli", "vsse"),
  ("gouvernance", "Le gouvernement, démissionnaire depuis le 12 décembre 2026, gère l'alerte de fin d'année en affaires courantes.", "etabli", "rtbf-crise"),
  ("numerique", "Le retard de sécurité des administrations faciliterait une attaque étatique autant que criminelle.", "hypothese", "nis2"),
 ],
 nuance="""<p>L'absence de preuve publique n'est pas une preuve d'absence. Les services détiennent des éléments qu'ils ne publient pas, et d'autres pays européens ont établi des sabotages. L'Allemagne a officiellement attribué à la Russie une tentative d'attaque par drone à Leipzig [[egmont-hybride]].</p>
<p>À l'inverse, le faible poids des acteurs étatiques dans les signalements de l'OCAM ne mesure pas l'espionnage. Cet organe suit surtout l'extrémisme et le terrorisme [[ocam-rapport]].</p>""",
 inconnu="""<p>Aucun bilan officiel ne recense les actes hostiles d'État en Belgique avec leur degré de preuve. Le registre est notre construction, à partir de sources ouvertes. Une enquête judiciaire peut le démentir demain. La base sur laquelle les attaques de mars 2026 sont attribuées à l'Iran n'a pas été rendue publique en Belgique.</p>""",
 debat="""<p>Faut-il nommer la Russie avant d'avoir des preuves ? Le faire tôt montre de la fermeté et prépare l'opinion. Se tromper en public abîme la crédibilité dont l'État aura besoin le jour où la preuve existera. L'épisode des drones illustre ce second risque.</p>""",
))

PAGES.append(dict(
 slug="drones", nav="Drones et sabotage", titre="Drones et sabotage : 558 signalements, aucune preuve matérielle",
 resume="À l'automne 2025, des drones signalés au-dessus de bases et d'aéroports ont paralysé des vols et déclenché 50 millions d'euros d'achats urgents. Un an plus tard, aucun appareil hostile n'est documenté. Le risque de sabotage, lui, a pris une forme plus concrète.",
 carte="558 signalements, 42 jugés très probables par l'armée, aucune preuve matérielle publiée.",
 reperes=[
  ("Signalements reçus", "558 du 1er septembre 2025 au 21 janvier 2026 [[chambre-drones]]", "discute"),
  ("Cas jugés très probables par le renseignement militaire", "42 au-dessus de zones militaires [[drones-42]]", "discute"),
  ("Interruptions du trafic à Bruxelles et à Liège", "jusqu'à neuf, en novembre et décembre 2025 [[bruzz]]", "solide"),
  ("Vols annulés à Bruxelles le 4 novembre 2025", "environ 40 [[vols-annules]]", "solide"),
  ("Achats urgents de matériel antidrone", "50 millions d'euros [[pano-bt]]", "solide"),
  ("Niveau de menace du secteur de la défense, fin 2026", "3 sur 4 [[alerte-crimesite sgrs]]", "solide"),
 ],
 corps="""
<h2>Que reste-t-il des 558 signalements ?</h2>
{{graphique:signalements}}
<p>Le ministre de l'Intérieur a présenté ce total avec prudence. Il parle d'observations, de nombreux faux positifs et de plusieurs signalements pour un même fait. Le nombre exact « pourrait être nettement inférieur » [[chambre-drones]]. Il n'exclut pas non plus des imitateurs belges [[bruzz]].</p>
<p>Les chiffres officiels ne concordent même pas entre eux. L'Intérieur compte 130 signalements au-dessus de sites militaires [[chambre-drones]], la Défense environ 250 [[drones-42]]. Nous n'avons pas trouvé d'explication publique.</p>
<p>La Sûreté de l'État écrit que beaucoup de témoins ont confondu un avion ou une étoile avec un drone. Des survols réels ont eu lieu, mais leur lien avec une campagne russe restait à l'enquête [[vsse]]. Le renseignement militaire est plus affirmatif sur un point et prudent sur l'autre. Il parle d'opérations planifiées et coordonnées à grande échelle, mais reconnaît qu'aucun élément matériel ne confirme la piste russe [[sgrs-rapport]].</p>

<h2>L'hélicoptère et le marché public</h2>
<p>En avril 2026, l'émission Pano de la VRT a conclu qu'aucune preuve n'établissait la présence de drones hostiles. Elle a aussi révélé que le ministre de la Défense avait transmis à un journal la vidéo d'un « énorme drone » au-dessus de Zaventem. Il s'agissait d'un hélicoptère de la police [[pano-dw pano-bt]].</p>
<p>Des documents internes, révélés en juillet 2026, montrent que son ministère avait reçu un premier avertissement le 6 novembre 2025 et un rapport définitif le 12. Devant le Parlement, il avait daté sa découverte du 19 [[video-bt]]. Les avis internes se contredisaient toutefois : le contrôle aérien avait d'abord exclu un hélicoptère [[video-dronewatch]].</p>
<p>L'enquête conteste également les achats : pas d'appel d'offres classique, avis négatif de l'Inspection des finances et prix jugés trop élevés. Le ministère répond que la procédure était légale, que les prix ont été contrôlés et que le matériel comparé n'était pas le même. Il maintient qu'un lien russe est « l'hypothèse la plus plausible », sans preuve formelle [[pano-bt]].</p>
<p>La justice a depuis examiné ces achats. En septembre 2026, le parquet de Bruxelles a classé le volet des marchés publics et demandé un non-lieu pour un soupçon de délit d'initié. Il ne relève aucune infraction pénale, mais n'exclut pas des manquements de procédure et ne se prononce pas sur l'utilité de l'achat [[drones-parquet]]. Le service d'audit fédéral a refusé deux fois d'examiner le dossier. La Cour des comptes devait rendre son rapport définitif en décembre 2026 [[drones-audit]]. Nous ne l'avons pas trouvé.</p>
<p>Les documents C et D ne mentionnent ni l'enquête, ni la vidéo, ni les 42 cas retenus [[doc-c doc-d]]. C'est leur lacune la plus importante.</p>

<h2>Trois lectures du même automne</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Lecture</th><th scope="col">Arguments</th><th scope="col">Faiblesse</th></tr></thead>
<tbody>
<tr><th scope="row">Une campagne russe</th><td>L'institut IISS a étudié 144 incidents dans 13 pays et juge une campagne coordonnée très probable. Un drone lancé d'un navire russe a été repéré près de la Suède en février 2026 [[iiss-dronexl]].</td><td>Ce cas suédois est le seul rattaché publiquement à un navire. L'institut n'affirme pas que chaque observation était réelle.</td></tr>
<tr><th scope="row">Une panique collective</th><td>Beaucoup de faux positifs, une vidéo erronée, un pic de signalements pendant le pic médiatique [[chambre-drones pano-dw]]. À Copenhague, la police a clos l'enquête sans confirmer de drone [[iiss-dronexl]].</td><td>Elle n'explique pas les 42 cas sans autre explication plausible selon l'armée [[drones-42]].</td></tr>
<tr><th scope="row">Un mélange</th><td>Quelques survols réels, grossis par l'attention, les erreurs et peut-être des imitateurs.</td><td>Compatible avec toutes les sources, donc difficile à démentir.</td></tr>
</tbody></table></div>
<p>La troisième lecture nous paraît la mieux accordée aux éléments publics. C'est un jugement, pas une conclusion d'enquête.</p>

<h2>Le sabotage : une menace moins visible, plus documentée</h2>
<p>Entre août et novembre 2026, trois incendies ont touché des entreprises liées à la défense en province de Liège. Pour le premier, le parquet a relevé trois départs de feu distincts. Un groupe se présentant comme anarchiste a revendiqué les trois [[incendies-bt]]. Le ministre de la Défense l'a accusé publiquement [[incendies-aa]]. Une entreprise conteste pourtant la date avancée et dit n'avoir aucune preuve d'un acte volontaire. L'authenticité de la revendication n'est pas établie [[incendies-bt]].</p>
<p>La menace a aussi un visage public. En avril 2026, Moscou a publié les noms et adresses d'entreprises européennes qui soutiennent l'Ukraine, en les présentant comme des cibles militaires légitimes. L'institut américain CSIS, qui le rapporte, constate une hausse de 16 % des sabotages en Europe sur un an. Il ne cite pas la Belgique [[csis]].</p>
<p>Le 23 décembre, les services ont averti le secteur d'une attaque possible la veille de Noël. Un service étranger allié avait intercepté un message en ligne, sans cible nommée. L'OCAM a relevé le niveau de menace du secteur de 2 à 3 sur 4, et rien ne s'est produit ce jour-là [[alerte-crimesite]]. Le document D écrit que le sabotage redouté « s'est concrétisé » [[doc-d]]. Les sources décrivent une alerte, pas un acte.</p>
<p>Les attaques physiques les plus graves de 2026 n'ont pas visé l'industrie. En mars, un engin a explosé devant une synagogue de Liège et une voiture a brûlé dans le quartier juif d'Anvers. Le directeur de l'OCAM les attribue à l'Iran [[iran-ocam]]. Selon des responsables cités par la presse britannique, le réseau payait des délinquants locaux, dont certains ignoraient peut-être pour qui ils agissaient [[iran-itv]]. C'est la méthode que l'on redoute de la Russie, employée par un autre État.</p>
<p>Dans le dossier des entreprises, le même ministre a donc désigné un groupe d'extrême gauche en novembre et surtout la Russie en décembre. Les deux pistes peuvent être vraies, pour des faits différents. Elles rappellent qu'un incendie dans une usine d'armement n'a pas qu'un seul suspect possible.</p>

<h2>Qui peut neutraliser un drone ?</h2>
<p>En novembre 2025, la Belgique a reçu l'aide de l'Allemagne, de la France et du Royaume-Uni [[egmont-drones]]. Cette solidarité a fonctionné. Elle montre aussi que le pays ne pouvait pas surveiller seul tous ses sites à la fois. S'y ajoute une limite voulue par le droit : la force est strictement encadrée au-dessus des zones habitées, rappelle le document D [[doc-d]].</p>
<p>Brouiller un drone est en principe interdit, sauf pour la police, l'armée et l'OTAN. Un projet de loi déposé le 24 novembre 2026 étendrait ce droit aux entités critiques, aux sites nucléaires et Seveso, aux prisons et aux institutions européennes, pour protéger leurs propres sites [[loi-brouilleurs brouilleurs]]. Son adoption n'était pas acquise après la chute du gouvernement.</p>
<p>Les entreprises de défense demandent un droit comparable [[sabotage-bt]]. Un brouilleur peut toutefois gêner d'autres communications. Le texte impose donc une autorisation, une analyse de risque et une déclaration dans les deux heures [[loi-brouilleurs]].</p>
""",
 liens=[
  ("infrastructures", "Les alertes ont interrompu le trafic de deux aéroports.", "etabli", "bruzz"),
  ("finances", "Les achats urgents ont coûté 50 millions d'euros, dans une procédure contestée.", "etabli", "pano-bt"),
  ("securite", "Protéger des usines privées mobiliserait des policiers ou des militaires.", "hypothese", "sabotage-bt"),
 ],
 nuance="""<p>Une fausse alerte peut avoir de vrais effets : des passagers bloqués, des patrouilles déplacées, une confiance entamée. Suspendre les vols en cas de doute reste une décision de sécurité défendable. Le reproche porte sur la communication et les achats, moins sur la prudence.</p>""",
 inconnu="""<p>En septembre 2026, le parquet fédéral traitait 26 dossiers liés aux drones, sans conclusion publique. Environ 150 signalements jugés crédibles ont été enregistrés depuis le début de l'année, avec une méthode de comptage différente de celle de 2025 [[drones-150]]. Nous n'avons pas pu ouvrir l'enquête de la VRT elle-même, ni le rapport de l'IISS. Nous les citons à travers la presse, dont deux sites spécialisés dans les drones.</p>""",
 debat="""<p>Fallait-il acheter vite, avec un risque de surpayer, ou attendre des preuves au risque d'être pris au dépourvu ? Le Parlement a ouvert ce débat en avril 2026, et la majorité a fini par confier un audit à la Cour des comptes [[drones-audit]].</p>""",
))

PAGES.append(dict(
 slug="mer-du-nord", nav="Mer du Nord et gaz", titre="Mer du Nord : une surveillance réelle, une île réduite, un gaz qui change de drapeau",
 resume="La Belgique a saisi un pétrolier sous faux pavillon et suit les navires russes. Elle a aussi importé du gaz liquéfié russe jusqu'à la veille de son interdiction. L'Union le remplace par du gaz surtout américain : la dépendance se déplace plus qu'elle ne disparaît.",
 carte="Un pétrolier saisi, et 69 % du gaz liquéfié européen fourni par les États-Unis.",
 reperes=[
  ("Infractions relevées sur le pétrolier saisi", "45, surtout de faux certificats [[ethera-bt]]", "solide"),
  ("Caution exigée pour son départ", "plus de 10 millions d'euros [[ethera-bt]]", "solide"),
  ("Éolien raccordable à l'île Princesse Élisabeth", "2,1 des 3,5 gigawatts prévus [[ile-hvdc ile-bei]]", "solide"),
  ("Électricité importée, 1er janvier au 7 décembre 2026", "31,5 térawattheures, +37 % en un an [[bx1-import]]", "solide"),
  ("Part des États-Unis dans le GNL importé par l'Union", "69,2 % au troisième trimestre 2026 [[gnl-energynews]]", "solide"),
  ("Part de la Russie dans le GNL arrivé à Zeebrugge sur six mois, été 2026", "49 % [[gnl-rtbf]]", "solide"),
  ("Fin des contrats de GNL russe à long terme", "1er janvier 2027 [[gnl-bt]]", "solide"),
 ],
 corps="""
<h2>Le pétrolier de Zeebrugge</h2>
<p>Dans la nuit du 28 février au 1er mars 2026, les marines belge et française ont arraisonné un pétrolier vide au large d'Ostende. Il battait un pavillon guinéen que l'administration maritime juge faux, et figurait sur la liste européenne des sanctions [[ethera-bt ethera-dh]].</p>
<p>L'affaire montre aussi les limites du droit. Naviguer sans pavillon n'est pas une infraction pénale en Belgique. L'abordage s'est appuyé sur le droit de la mer, et l'enquête pénale porte sur de faux documents [[ethera-bt]]. La saisie pénale a depuis été levée, et seule la saisie administrative retient le navire. En avril, un tribunal a rejeté la demande de départ du propriétaire [[ethera-dh]]. Début septembre, le navire était toujours à quai [[ethera-lokaal]].</p>
<p>Les documents C et D n'évoquent pas cette saisie. Elle est pourtant l'action belge la plus nette contre la flotte fantôme. Un chercheur britannique constatait en mars que les saisies de navires n'avaient entraîné aucune représaille. Moscou parle de piraterie et menace d'en exercer [[ethera-bt]].</p>

<h2>Surveiller n'est pas constater une attaque</h2>
<p>La Sûreté signalait dans son rapport 2024 de plus en plus de mouvements suspects de navires, parfois sur des routes illégales [[vsse24]]. En juin 2024, la presse attribuait aux services belges le chiffre de près de 200 navires civils russes ayant espionné la mer du Nord [[navires-200]]. L'article complet est payant et nous n'avons pas pu lire la méthode. Le document E ajoute, d'après la même enquête, 945 actions suspectes, sans période précise ni part belge [[doc-e]].</p>
<p>Le sous-marin russe suivi le 8 octobre 2025 se trouvait dans la zone économique exclusive, qui s'étend bien au-delà des eaux territoriales [[sous-marin]]. Le droit de la mer y autorise le passage. Parler d'une incursion serait inexact.</p>
<p>Aucune source lue ne signale de sabotage confirmé contre un câble ou une conduite belge. Nous ne publions ni tracés ni points d'arrivée à terre.</p>

<h2>L'île énergétique concentrera moins que prévu</h2>
<p>Les deux documents décrivent un futur nœud où se croiseraient éoliennes et liaisons internationales [[doc-c doc-d]]. Cette image est en partie dépassée. En juin 2025, le gouvernement a retiré la partie en courant continu pour limiter les coûts. La liaison prévue avec le Royaume-Uni ne se fera pas sous sa forme initiale [[ile-hvdc]].</p>
<p>Le projet financé raccorde deux parcs, soit environ 2,1 gigawatts. Le troisième, de 1,4 gigawatt, n'a pas de solution de raccordement [[ile-bei]]. L'appel d'offres du premier parc a encore pris du retard en 2026 [[aegir]]. Le risque de concentration diminue donc, mais le gain d'indépendance énergétique aussi.</p>

<h2>Importer de l'électricité n'est pas toujours une faiblesse</h2>
<p>Près d'un tiers de l'électricité consommée en 2026 venait de l'étranger, un record. La cause est connue : l'arrêt programmé de deux réacteurs entre avril et novembre, et des importations moins chères que le démarrage de centrales à gaz belges [[bx1-import]]. Des travaux semblables sont prévus en 2027 et 2028.</p>
<p>L'interconnexion expose aux prix et aux pannes des voisins. Elle permet aussi de remplacer une centrale arrêtée. Présenter ce record comme une vulnérabilité hybride, comme le fait le document D [[doc-d]], ajoute une menace que les faits de 2026 ne montrent pas.</p>

<h2>Du gaz russe au gaz américain</h2>
{{graphique:gnl}}
<p>Le dernier méthanier russe était attendu à Zeebrugge le 24 décembre 2026. L'interdiction européenne s'applique dès le 1er janvier 2027 aux contrats de longue durée, dont celui signé par Fluxys en 2015 [[gnl-bt]].</p>
<p>La Belgique n'a pas anticipé cette date. En juillet 2026, tout le gaz liquéfié qu'elle importait venait de Russie [[gnl-continent]]. Sur six mois, la part russe à Zeebrugge atteignait 49 %, devant les États-Unis à 36 %. Le GNL ne représentait toutefois que 7,1 % de l'énergie primaire du pays en 2025, et une partie repart vers les voisins [[gnl-rtbf]]. La page <a href="contradictions.html">Contradictions belges</a> discute ce choix.</p>
<p>Le vide se remplit surtout de gaz américain. L'arrêt des livraisons du Qatar, dû à la guerre au Moyen-Orient, accentue le mouvement [[gnl-bt]]. L'ambassadeur des États-Unis demande un appel d'offres public pour les capacités libérées. Il accuse aussi le groupe russe Novatek de vouloir contourner les sanctions, une affirmation qui ne repose que sur sa parole [[gnl-energynews]]. L'ambassadeur démarche lui-même des groupes pétroliers américains pour une offre commune. Son avertissement est donc aussi un argument de vente.</p>
<p>Une dépendance envers un allié n'a pas les mêmes risques qu'une dépendance envers un adversaire. Elle reste une dépendance, avec un prix et un pouvoir de pression.</p>
""",
 liens=[
  ("energie", "L'arrêt de deux réacteurs a conduit à des importations record d'électricité.", "etabli", "bx1-import"),
  ("infrastructures", "Zeebrugge concentre le gaz liquéfié et des flux portuaires civils et militaires.", "etabli", "gnl-bt hns-flows"),
  ("economie", "Un gaz importé plus cher ou coupé se répercuterait sur l'industrie.", "hypothese", "bnb-proj"),
 ],
 nuance="""<p>Six pays riverains de la mer du Nord coopèrent depuis avril 2024 pour protéger leurs infrastructures [[mer-nord]]. La Belgique n'est donc pas seule à surveiller sa zone.</p>""",
 inconnu="""<p>Les audits de sécurité du terminal gazier et des conduites ne sont pas publics, ce qui est normal. Les clauses qui lient encore Fluxys à son client russe ne le sont pas non plus. Le rapport 2025 de la Sûreté ne contient pas de bilan chiffré pour la mer du Nord dans la partie que nous avons lue.</p>""",
 debat="""<p>Faut-il attribuer les capacités de Zeebrugge au plus offrant, ou limiter la part d'un seul fournisseur ? La première option rapporte davantage. La seconde coûte plus cher et demande une règle que l'Union n'a pas fixée, à notre connaissance.</p>""",
))

PAGES.append(dict(
 slug="espionnage", nav="Espionnage et influence", titre="Espionnage : beaucoup d'affaires, peu de condamnations",
 resume="Bruxelles attire les espions parce qu'elle héberge l'Union européenne et l'OTAN. Depuis 2024, la loi permet de mieux les poursuivre. Mais les condamnations restent rares : deux personnes en dix-sept ans, selon une étude suédoise.",
 carte="Deux condamnations pour espionnage en dix-sept ans, et huit dossiers dont nous avons cherché l'issue.",
 reperes=[
  ("Personnes condamnées pour espionnage en Belgique, de 2008 à 2024", "2, sur 70 en Europe [[foi]]", "solide"),
  ("Visas diplomatiques russes refusés", "plus de la moitié certains mois de 2025 [[vsse]]", "solide"),
  ("Investissements étrangers notifiés", "191 de juillet 2025 à juin 2026, contre 100 un an plus tôt [[ide-pwc ide-cc]]", "solide"),
  ("Investissements interdits depuis 2023", "un seul, en juillet 2026 [[ide-liedekerke]]", "solide"),
  ("Part de la Chine dans les notifications", "3,7 %, contre 41,5 % pour les États-Unis [[ide-pwc]]", "discute"),
  ("Personnes inculpées dans l'affaire Huawei", "huit en avril 2025 [[huawei-rtbf]]", "solide"),
 ],
 corps="""
<h2>Ce que la loi a changé</h2>
<p>Jusqu'en avril 2024, l'espionnage et l'ingérence se poursuivaient difficilement hors d'un contexte militaire. Le Code pénal les vise désormais aussi en temps de paix [[vsse24]].</p>
<p>La Sûreté entrave surtout les espions avant tout procès. Certains mois de 2025, la Belgique a refusé plus de la moitié des visas diplomatiques demandés par la Russie, car les personnes travaillaient pour un service de renseignement [[vsse]]. Ce succès ne laisse aucune trace judiciaire.</p>

<h2>Où en sont les affaires ?</h2>
<p>Les documents C et D présentent plusieurs dossiers sans leur issue la plus récente. Nous l'avons cherchée. Toute personne citée par la justice reste présumée innocente, et nous ne publions pas de noms.</p>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Affaire</th><th scope="col">Soupçon</th><th scope="col">Dernier état connu</th></tr></thead>
<tbody>
<tr><th scope="row">Un ancien élu et le renseignement chinois</th><td>Des contacts pendant plusieurs années, révélés en 2023.</td><td>Classée sans suite en mars 2026. Les contacts et des paiements sont établis, pas une infraction pénale [[elu-chine]].</td></tr>
<tr><th scope="row">Voice of Europe</th><td>Influence russe au Parlement européen, enquête ouverte en 2024 [[doc-c]].</td><td>Aucune inculpation publique trouvée.</td></tr>
<tr><th scope="row">Huawei au Parlement européen</th><td>Corruption d'élus par des lobbyistes.</td><td>Huit inculpés en avril 2025 [[huawei-rtbf]]. En juin 2026, le Parlement a refusé de lever l'immunité de quatre députés, ce qui freine l'enquête [[huawei-tnw]].</td></tr>
<tr><th scope="row">Une technologie de puces électroniques</th><td>Transfert vers la Chine de savoir-faire d'une usine flamande en faillite.</td><td>Un suspect détenu depuis mai 2026. Il conteste les faits, et son avocat affirme que l'espionnage n'est plus retenu contre lui [[puces]].</td></tr>
<tr><th scope="row">Un « agent jetable » à Anvers</th><td>Transmission de secrets d'État à la Russie.</td><td>Détention confirmée en juin 2026, avec un appel en cours [[agent-anvers]].</td></tr>
<tr><th scope="row">Un homme d'affaires russe à Uccle</th><td>Des médias le présentent comme un agent militaire, ce qu'il nie.</td><td>Condamné en juin 2026 à cinq ans de prison pour avoir exporté illégalement plus de 400 tonnes de marchandises vers la Russie. Il n'a pas été jugé pour espionnage. Son avocat juge la peine excessive, et un éventuel appel n'est pas connu [[uccle-jugement]].</td></tr>
<tr><th scope="row">Une stagiaire de l'OTAN à Mons</th><td>Espionnage au profit d'un pays tiers, que les autorités ne nomment pas [[otan-stagiaire]].</td><td>Arrêtée en juillet 2026, placée sous surveillance électronique fin novembre [[otan-suite]].</td></tr>
<tr><th scope="row">La plateforme logistique d'Alibaba à Liège</th><td>Accès possible de l'État chinois à des données de transport.</td><td>Surveillance révélée en 2023, démentie par l'entreprise [[cainiao]]. Aucun bilan public trouvé depuis.</td></tr>
</tbody></table></div>
<p>Deux explications s'opposent. Soit la preuve est difficile à réunir, soit la réputation de « nid d'espions » dépasse les faits jugeables. L'agence de recherche de la défense suédoise penche pour la première. Avec deux condamnés entre 2008 et 2024, elle juge très peu probable que le chiffre belge reflète la réalité [[foi]]. La page <a href="comparaison.html">Comparaison</a> détaille ces chiffres.</p>

<h2>Des exécutants ordinaires</h2>
<p>La Sûreté décrit des recrues occasionnelles, limitées début 2026 à des actes de faible portée. Elle craignait une escalade [[vsse]]. L'arrestation d'Anvers est postérieure à ce rapport.</p>
<p>Un chercheur de l'université de Leyde a étudié ces profils en Europe. L'agent type a une trentaine d'années. La moitié ont été recrutés par Telegram, un quart par des relations personnelles [[jetables]]. Le portrait de l'adolescent manipulé n'est donc pas le plus fréquent.</p>

<h2>Les investissements : filtrer sans fermer</h2>
{{graphique:filtrage}}
<p>La Belgique examine certains investissements étrangers depuis juillet 2023. Sur 191 dossiers déposés en 2025-2026, 162 ont été acceptés sans condition et 2 avec des conditions [[ide-pwc]].</p>
<p>Le premier refus date du 13 juillet 2026. Il visait le rachat d'un opérateur d'hélicoptères actif en mer et dans la sous-traitance militaire, par une société établie en Irlande et détenue par des capitaux chinois. L'autorité a jugé qu'aucune mesure corrective ne suffisait [[ide-liedekerke]]. Le commentaire que nous citons vient du cabinet qui conseillait l'acheteur.</p>
<p>La faible part de la Chine dans les dossiers ne rassure pas entièrement. L'acheteur refusé était établi en Irlande, ce qui montre comment une origine peut se brouiller. Le filtre ne voit pas non plus un ingénieur qui change d'employeur, ni un partenariat universitaire.</p>

<h2>Les cibles dont on parle le moins</h2>
<p>Des régimes autoritaires surveillent et intimident des opposants réfugiés en Belgique. Certains les font passer pour des « terroristes » auprès des autorités [[vsse]]. Ici, la vulnérabilité n'est pas celle de l'État mais celle de personnes, parfois elles-mêmes regardées avec méfiance.</p>
""",
 liens=[
  ("justice", "Les nouvelles infractions demandent du temps à des parquets déjà chargés.", "hypothese", "etat-droit"),
  ("economie", "Le filtrage touche des secteurs où la Belgique cherche des investisseurs.", "etabli", "ide-pwc"),
  ("criminalite", "Des services recrutent des personnes au passé criminel.", "etabli", "egmont-drones"),
 ],
 nuance="""<p>La Sûreté rappelle elle-même que la tentation est grande de tout attribuer à la Russie [[vsse]]. La Chine intéresse moins les médias, mais la Sûreté la suit de près. Elle compte environ 130 diplomates chinois en Belgique, en précisant que tous ne sont pas des espions [[vsse]]. Tous les contacts avec un diplomate ou une entreprise de ces pays ne sont pas suspects.</p>""",
 inconnu="""<p>Le nombre de personnes poursuivies pour espionnage ou ingérence depuis 2024 n'apparaît dans aucune source lue. L'étude suédoise s'arrête à cette date. La justice ne publie pas toujours les classements sans suite. Notre tableau peut donc oublier des affaires, y compris des condamnations.</p>""",
 debat="""<p>Comment protéger la recherche sans soupçonner les chercheurs selon leur nationalité ? Des contrôles par technologie visent le risque plus précisément que des contrôles par origine. Ils demandent des spécialistes que les universités n'ont pas toujours.</p>""",
))

PAGES.append(dict(
 slug="information", nav="Information et confiance", titre="Désinformation : une menace décrite, un effet jamais mesuré",
 resume="Des récits pro-russes circulent en Belgique, mais aucune source ne mesure leur influence. La confiance dans les médias baisse pour d'autres raisons aussi. L'épisode des drones montre que l'État peut lui-même diffuser une information fausse.",
 carte="La confiance baisse pour tous les médias. L'effet propre de la propagande russe reste inconnu.",
 reperes=[
  ("Confiance dans la télévision", "69 %, contre 77 % un an plus tôt [[eurobarometre]]", "solide"),
  ("Confiance dans les réseaux sociaux", "23 %, en baisse de 11 points [[eurobarometre]]", "solide"),
  ("Effet de l'intelligence artificielle sur les élections de 2024", "« extrêmement limité » selon la Sûreté [[vsse24]]", "solide"),
  ("Budget militaire prévu pour l'influence et l'information", "10,9 millions d'euros sur un total de 3,5 milliards [[ici]]", "solide"),
 ],
 corps="""
<h2>Ce que décrivent les services</h2>
<p>La Sûreté ne parle pas d'un orchestre dirigé depuis Moscou. Elle décrit une association lâche d'individus, de sites et de canaux [[vsse]]. Leurs récits présentent le soutien à l'Ukraine comme ruineux et le gouvernement comme trompeur, selon le document C [[doc-c]].</p>
<p>La Russie n'est pas seule. Pendant la crise au Congo, des comptes surtout rwandais ont diffusé de fausses informations sur la présence militaire belge [[sgrs-rapport]]. Cet exemple est absent des deux documents.</p>
<p>L'intelligence artificielle rend ces contenus plus faciles à produire [[vsse]]. Produire davantage ne signifie pas convaincre davantage. Aux élections de 2024, l'effet redouté ne s'est pas matérialisé [[vsse24]].</p>

<h2>La confiance recule partout</h2>
{{graphique:confiance}}
<p>En un an, la radio, la télévision, la presse écrite, Internet et les réseaux sociaux ont tous perdu en crédibilité [[eurobarometre]]. La baisse touche autant les médias professionnels que les plateformes. Rien ne permet de l'attribuer à une opération étrangère.</p>
<p>La confiance n'est pas égale partout. En 2024, 51 % des Flamands faisaient confiance à la presse, contre 35 % des Wallons [[edmo-be]].</p>
<p>Un recul général pose un problème différent d'un mensonge précis. Quand plus personne n'est cru, une mise en garde officielle perd aussi de sa force.</p>

<h2>Le jour où l'erreur est venue de l'État</h2>
<p>Pendant la vague de drones, une vidéo présentée comme celle d'un énorme drone a circulé dans la presse. Elle montrait un hélicoptère de la police, et le ministre de la Défense a reconnu l'avoir transmise [[pano-dw]]. Selon des documents internes, son ministère avait été averti dès le 6 novembre 2025, avant la correction publique du 19 [[video-bt]]. Il a depuis qualifié l'épisode de particulièrement pénible [[drones-42]].</p>
<p>L'Institut Egmont avait prévenu dès novembre 2025. Des récits accusaient le gouvernement d'avoir organisé les incidents. Reconnaître l'incertitude limiterait mieux ces rumeurs que des déclarations contradictoires [[egmont-drones]].</p>
<p>Nous en tirons une règle simple : une autorité devrait toujours dire ce qu'elle sait, ce qu'elle suppose et ce qu'elle ignore. Ce site essaie de s'y tenir.</p>

<h2>Face aux plateformes, un guichet qui transmet</h2>
<p>Le règlement européen sur les services numériques permet de se plaindre d'une plateforme. En 2025, le régulateur belge a reçu 65 plaintes recevables et en a transmis 62 à d'autres pays, dont 50 à l'Irlande, où beaucoup de ces entreprises ont leur siège. Cinq organismes belges ont le statut de « signaleur de confiance ». Aucun n'est spécialisé dans l'ingérence étrangère [[dsa]].</p>
<p>Le droit belge ne vise pas en tant que tel le partage individuel de fausses informations [[edmo-be]]. Ce n'est pas forcément un défaut : une telle interdiction menacerait vite la liberté d'expression.</p>

<h2>Peu d'argent militaire, et c'est peut-être normal</h2>
{{graphique:portefeuille}}
<p>Le document C souligne que l'influence ne reçoit que 0,3 % de ce portefeuille [[doc-c]]. Le calcul est exact [[ici]], mais sa lecture mérite une réserve. Lutter contre la désinformation chez soi relève d'abord des médias, de l'école, de la justice et des régulateurs. Une armée qui agirait sur l'opinion de son propre pays poserait un problème démocratique.</p>
""",
 liens=[
  ("ecole", "La lecture critique s'apprend, alors que les scores en lecture reculent dans les deux grandes Communautés.", "hypothese", "pisa-ulg"),
  ("gouvernance", "Des messages contradictoires entre responsables nourrissent les soupçons.", "hypothese", "egmont-drones"),
 ],
 nuance="""<p>L'opinion belge a peu bougé dans le sens voulu par Moscou : 80 % des personnes interrogées voyaient encore l'invasion comme une menace pour la sécurité européenne à l'automne 2025, et 76 % soutenaient l'aide à l'Ukraine [[eurobarometre]]. Ces chiffres datent d'octobre 2025, avant l'effort budgétaire de 2026.</p>""",
 inconnu="""<p>Nous n'avons trouvé aucune étude belge récente sur l'audience réelle de ces contenus, ni sur leur effet dans chaque Région ou en langue allemande. Dire que la désinformation « menace la démocratie » ou qu'elle est « sans effet » dépasse donc ce que l'on sait.</p>""",
 debat="""<p>Combattre un contenu faux sans toucher à une opinion est difficile. En janvier 2026, la Cour constitutionnelle a annulé l'infraction de réception d'un secret d'État, jugée disproportionnée pour la liberté de la presse. Elle a aussi limité la portée du délit d'atteinte à l'autorité de l'État [[ldh-code]]. Protéger l'information suppose parfois de protéger ceux qui dérangent.</p>""",
))

PAGES.append(dict(
 slug="riposte", nav="La riposte", titre="La riposte : beaucoup de lois, peu de réserves",
 resume="Depuis 2024, la Belgique a renforcé ses lois et ses plans. Les moyens humains suivent moins vite, surtout à la Protection civile. Et de nouveaux pouvoirs pour les services secrets posent une question de contrôle.",
 carte="Des lois nouvelles chaque année, et une Protection civile divisée par deux depuis 2019.",
 reperes=[
  ("Professionnels de la Protection civile", "420 avant la réforme de 2019, 197 prévus en 2027 [[protection-civile]]", "solide"),
  ("Volontaires de la Protection civile", "600 avant la réforme, 123 en 2026 [[protection-civile]]", "solide"),
  ("Ménages avec un kit d'urgence, même partiel", "moins d'un sur cinq [[guide-urgence]]", "solide"),
  ("Soignants et étudiants jamais formés à une attaque dans un hôpital", "98,3 % de 345 personnes interrogées [[soignants]]", "discute"),
  ("Dépenses de défense et de résilience, calcul du gouvernement", "3,44 % du PIB, dont 2,01 % militaires [[defense-344]]", "discute"),
 ],
 corps="""
<h2>Un arsenal qui se remplit</h2>
<div class="defile"><table class="large3">
<thead><tr><th scope="col">Date</th><th scope="col">Texte</th><th scope="col">Ce qu'il reste à faire</th></tr></thead>
<tbody>
<tr><th scope="row">Avril 2024</th><td>L'espionnage et l'ingérence deviennent punissables en temps de paix [[vsse24]].</td><td>Aboutir à des jugements, voir <a href="espionnage.html">Espionnage</a>.</td></tr>
<tr><th scope="row">Octobre 2024</th><td>La loi NIS2 sur la cybersécurité entre en vigueur [[doc-d]].</td><td>La plupart des entités fédérales risquent de manquer l'échéance d'avril 2027 [[nis2]].</td></tr>
<tr><th scope="row">Décembre 2025</th><td>Une loi impose des analyses de risque et des plans aux entités critiques [[cer-loi]].</td><td>Appliquer les mesures dix mois après la désignation. Le nombre d'entités n'est pas publié [[cer-strategie]].</td></tr>
<tr><th scope="row">Juin 2026</th><td>L'État fédéral, les Régions et les Communautés approuvent un premier plan national de défense, sans équivalent depuis la guerre froide [[shield]].</td><td>Le tester. Ni le budget ni le calendrier ne sont connus [[shield]].</td></tr>
<tr><th scope="row">Juillet 2026</th><td>Le gouvernement publie une stratégie nationale de sécurité révisée [[sns]].</td><td>Fixer les indicateurs, promis « quand c'est possible » et sans date [[sns-texte]].</td></tr>
<tr><th scope="row">Novembre 2026</th><td>Un projet de loi élargit l'usage des brouilleurs de drones [[loi-brouilleurs]].</td><td>Le faire voter pendant les affaires courantes.</td></tr>
</tbody></table></div>
<p>Le schéma se répète : le texte arrive à temps ou presque, l'exécution suit plus tard. Ce constat, commun aux documents C et D [[doc-c doc-d]], est le mieux étayé de leur analyse.</p>

<h2>Des services secrets qui pourraient agir</h2>
<p>Un avant-projet de loi donnerait aux services de renseignement une mission nouvelle : entraver une menace, et plus seulement l'observer. La Sûreté y voit une petite révolution et assure qu'il ne s'agit pas d'un blanc-seing [[vsse]].</p>
<p>Leur organe de contrôle est plus sévère. Dans son avis du 3 juin 2026, le Comité permanent R juge le terme « entrave » « bien trop vague ». Il estime le régime en partie incompatible avec le principe de proportionnalité. Il demande que la décision revienne à une autre instance que celle qui l'exécute, et un débat démocratique approfondi [[comite-r]].</p>
<p>Le document D signale l'existence de cet avis en précisant que son contenu n'était pas accessible [[doc-d]]. Il est public. Nous n'avons pas trouvé de vote sur ce texte avant la chute du gouvernement.</p>

<h2>Un contrôle qui fonctionne, des services qui se parlent mal</h2>
<p>Le Comité R publie des rapports sans complaisance. En 2025, il a interdit l'utilisation de données collectées illégalement dans 12 cas, sur 3 135 méthodes de surveillance particulières [[comite-r-2025]].</p>
<p>Son enquête la plus sévère porte sur un journaliste congolais agressé à Tirlemont en août 2025. La Sûreté détenait assez d'éléments pour alerter la police et la victime, et ne l'a pas fait. Le renseignement militaire n'avait ni base de données centrale ni documentaliste permanent [[tirlemont-r]]. Une autre enquête relève que l'OCAM n'a pas de critères pour évaluer les menaces contre des opposants étrangers [[opposants-ocam]]. En 2021 déjà, le Comité parlait d'erreurs graves à tous les niveaux dans l'affaire d'un militaire radicalisé [[conings]].</p>

<h2>La Protection civile, angle mort de la réforme</h2>
{{graphique:protection}}
<p>La réforme de 2019 n'a gardé que deux casernes. Après l'incendie des Fagnes, en septembre 2026, le ministre de l'Intérieur a reconnu devant la Chambre qu'il fallait réévaluer les implantations. Il a annoncé le recrutement de 72 volontaires spécialisés [[protection-civile]].</p>
<p>Il prépare aussi une force fédérale de 1 200 personnes : 800 policiers déjà en poste et 400 réservistes. Sa mission prioritaire serait le maintien de l'ordre [[reserve-1200]]. Ce n'est pas le même besoin que pomper de l'eau, évacuer un quartier ou alimenter un hôpital en électricité.</p>

<h2>La population et les soignants</h2>
<p>Le Centre de crise a publié en octobre 2026 un guide de 28 pages et recommande de pouvoir tenir 72 heures. Selon un sondage de juin, presque tous les ménages connaissent le kit d'urgence. Moins d'un sur cinq en possède un, même incomplet, et la plupart ne comptent pas s'en procurer [[guide-urgence]].</p>
<p>Un kit coûte de l'argent et de la place. Ceux qui en auraient le plus besoin, dans un petit logement ou avec un petit revenu, sont aussi les moins à même de le constituer. Les sources lues n'abordent pas cette inégalité.</p>
<p>Côté soins, une étude menée notamment à l'Université d'Anvers et à l'UCLouvain trouve que presque aucun répondant n'a été formé à une attaque dans un hôpital. Cette étude, présentée en congrès, repose sur les déclarations de 345 personnes. Une enquête officielle auprès de 99 sites hospitaliers existe, mais ses résultats, jugés sensibles, n'ont pas été publiés [[soignants]].</p>

<h2>Accueillir des troupes alliées</h2>
<p>En cas de crise à l'est, la Belgique servirait de porte d'entrée à des renforts de l'OTAN. La Défense a réservé 250 millions d'euros en juin 2026 pour garantir une capacité dans les ports [[hns-flows]]. Personne ne publie d'évaluation des ponts et des voies ferrées pour cet usage. Leur <a href="infrastructures.html">état général</a>, lui, est documenté et préoccupant.</p>
""",
 liens=[
  ("climat", "C'est l'incendie des Fagnes, et non un acte hostile, qui a conduit à revoir l'organisation de la Protection civile.", "etabli", "protection-civile"),
  ("sante", "Des hôpitaux aux marges presque nulles ont peu de réserve pour un afflux de blessés.", "hypothese", "maha soignants"),
  ("infrastructures", "Les ponts et les ports utiles aux civils serviraient aussi aux renforts alliés.", "hypothese", "hns-flows"),
 ],
 nuance="""<p>Beaucoup de ces mesures servent quelle que soit la cause. Un plan de crise, un stock d'eau ou un pont solide aident face à une crue, une panne ou un sabotage. C'est un argument pour investir dans la résilience civile, même si la menace étrangère était surestimée.</p>""",
 inconnu="""<p>Nous n'avons repris que les principaux points de l'avis du Comité R. Le plan national de défense de juin 2026 n'est pas public, à notre connaissance. Le calcul des 3,44 % vient de sources anonymes citées par la presse [[defense-344]].</p>""",
 debat="""<p>Jusqu'où aller au nom de la sécurité ? Un État qui agit en secret sans contrôle fort affaiblit ce qu'il veut protéger. Un État qui ne peut pas agir laisse le terrain à d'autres. Le Comité R ne refuse pas l'entrave : il demande qu'elle reste exceptionnelle, définie et contrôlée [[comite-r]].</p>""",
))

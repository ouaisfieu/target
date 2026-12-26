"""Registre des sources.

Chaque entrée : identifiant -> (titre, éditeur, date, url, nature, lecture)

nature  : officiel | international | presse | interesse | academique | citoyen
          « interesse » = organisation qui défend une position ou un secteur.
lecture : lu    = page ouverte et exploitée pendant la recherche de décembre 2026
          repris = source citée par les documents de départ, non rouverte
"""

S = {
# --- Politique et institutions
"tle": ("Le roi accepte la démission du Premier ministre Bart De Wever sur fond de crise budgétaire", "Toute l'Europe", "décembre 2026", "https://www.touteleurope.eu/vie-politique-des-etats-membres/belgique-le-roi-accepte-la-demission-du-premier-ministre-bart-de-wever-sur-fond-de-crise-budgetaire/", "presse", "lu"),
"rtbf-crise": ("Crise gouvernementale : comment en est-on arrivé là ?", "RTBF Actus", "18 décembre 2026", "https://www.rtbf.be/article/crise-gouvernementale-demission-refuse-conclave-rate-demission-accepte-et-le-flou-comment-en-est-on-arrive-la-11831790", "presse", "lu"),
"libre-gouv": ("Qui gouverne encore la Belgique ?", "La Libre", "22 décembre 2026", "https://www.lalibre.be/belgique/politique-belge/2026/12/22/qui-gouverne-encore-la-belgique-tout-le-monde-se-regarde-en-chiens-de-faience-FJFLLHKKNBDW7OVS2ZE2S45C7E/", "presse", "lu"),
"circ": ("Chute du gouvernement Arizona : décryptages constitutionnels", "CIRC, UCLouvain Saint-Louis Bruxelles", "18 décembre 2026", "https://www.circ.usaintlouis.be/chute-du-gouvernement-arizona-decryptages-constitutionnels/", "academique", "lu"),
"reuters": ("Belgian parties divided over way forward after government's collapse", "Reuters, via Investing.com", "14 décembre 2026", "https://www.investing.com/news/economy-news/belgian-parties-divided-over-way-forward-after-governments-collapse-5085579", "presse", "lu"),
"bgm": ("Délais de formation : trois Régions, trois vitesses", "Brussels Governance Monitor", "2026", "https://governance.brussels/fr/comparaisons/formation-timeline", "citoyen", "lu"),
"bnb-regions": ("Bruxelles ne bénéficie pas des richesses qu'elle produit, la Wallonie déficitaire (étude de la BNB)", "Belga, via La DH", "23 octobre 2025", "https://www.dhnet.be/dernieres-depeches/2025/10/23/bruxelles-ne-beneficie-pas-des-richesses-quelle-produit-la-wallonie-deficitaire-5LTPWKLZ45HAXND2EVVY2EKMFM/", "presse", "lu"),
"sas-truyts": ("Les transferts financiers de la Flandre ralentissent, ceux de Bruxelles en hausse (étude Sas et Truyts)", "Belga, via Le Spécialiste", "11 mai 2024", "https://www.lespecialiste.be/fr/gestion/les-transferts-financiers-de-la-flandre-ralentissent-ceux-de-bruxelles-en-hausse.html", "presse", "lu"),
"cpi": ("Belgium stagnates in anti-corruption index (indice 2025)", "Belga News Agency", "février 2026", "https://www.belganewsagency.eu/ngo-issues-warning-as-belgium-stagnates-in-anti-corruption-index", "presse", "lu"),
"crisp": ("La formation du gouvernement De Wever (juin 2024 - février 2025)", "CRISP", "2025", "https://www.crisp.be/fr/catalogue/2148-la-formation-du-gouvernement-de-wever-juin-2024-fevrier-2025.html", "academique", "lu"),

# --- Finances publiques
"bnb-proj": ("Projections économiques pour la Belgique, décembre 2026", "Banque nationale de Belgique", "18 décembre 2026", "https://www.nbb.be/fr/publications-et-recherche/toutes-les-publications/economic-projections-belgium-december-2026", "officiel", "lu"),
"ce-prev": ("Economic forecast for Belgium, automne 2026", "Commission européenne", "17 novembre 2026", "https://economy-finance.ec.europa.eu/economic-surveillance-eu-member-states/country-pages/belgium/economic-forecast-belgium_en", "international", "lu"),
"bfp-budget": ("Budget économique 2026 et perspectives 2026-2031", "Conseil des ministres, news.belgium.be", "13 février 2026", "https://news.belgium.be/fr/node/42954/pdf", "officiel", "lu"),
"icn": ("Notification du déficit et de la dette publics, octobre 2026", "Institut des comptes nationaux et BNB", "octobre 2026", "https://www.nbb.be/doc/dq/e/dq3/histo/nedb2610.pdf", "officiel", "lu"),
"bnb-rapport": ("Rapport 2025, chapitre 4 : finances publiques", "Banque nationale de Belgique", "février 2026", "https://www.nbb.be/doc/ts/publications/nbbreport/2025/en/t1/report2025_tii_h4.pdf", "officiel", "lu"),
"eurostat-dette": ("Government debt at 87.8% of GDP in euro area (T4 2025)", "Eurostat", "22 avril 2026", "https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-22042026-bp", "international", "lu"),
"ratings": ("Notations de l'État fédéral", "Agence fédérale de la Dette", "consulté en décembre 2026", "https://www.debtagency.be/fr/datafederalstateratings", "officiel", "lu"),
"moodys": ("Moody's downgrades Belgium's credit rating for first time in 15 years", "Belga News Agency", "avril 2026", "https://www.belganewsagency.eu/moodys-downgrades-belgiums-credit-rating-for-first-time-in-15-years-9l3tkm", "presse", "lu"),
"sp": ("S&P lowers Belgium's credit rating", "The Brussels Times", "24 avril 2026", "https://www.brusselstimes.com/belgium/2096805/sp-lowers-belgian-credit-rating/", "presse", "lu"),
"deficit-be": ("Méthode de calcul", "deficit.be (Copr SRL)", "consulté en décembre 2026", "https://deficit.be/methode/", "citoyen", "lu"),
"pde": ("La Belgique échappe pour l'instant aux sanctions budgétaires européennes", "Business AM", "24 novembre 2026", "https://fr.businessam.be/?p=301433", "presse", "lu"),
"cdc-budget": ("Budget fédéral 2026 : ce que la Cour des comptes remet en question", "Blog de l'OECCBB, d'après la presse", "2026", "https://blog.oeccbb.be/fr/article/budget-federal-2026-ce-que-la-cour-des-comptes-remet-en-question-dans-la-copie-de-larizona/30217", "interesse", "lu"),
"bfp-regions": ("Bruxelles : l'analyse du Bureau du Plan confirme l'urgence de freiner la dette", "Belga, via La DH", "15 septembre 2026", "https://www.dhnet.be/dernieres-depeches/2026/09/15/bruxelles-lanalyse-du-bureau-du-plan-confirme-lurgence-de-freiner-la-dette-SJO2M47THNGFJLKXTUYE64BBUM/", "presse", "lu"),
"rendement": ("Belgian bond yield tops 4% after De Wever government falls", "Antigua News", "15 décembre 2026", "https://antigua.news/2026/12/15/belgium-bond-yields-budget-crisis-de-wever-france-2027-borrowing", "presse", "lu"),
"bnb-patrimoine": ("Comptes financiers de la Belgique, 2e trimestre 2026", "Banque nationale de Belgique", "2026", "https://www.nbb.be/fr/statistiques/derniers-chiffres/comptes-financiers-de-la-belgique-2026q2", "officiel", "lu"),
"bnb-distrib": ("Distribution du patrimoine net des ménages, 1er trimestre 2026", "Banque nationale de Belgique", "28 septembre 2026", "https://www.nbb.be/fr/statistiques/derniers-chiffres/distribution-du-patrimoine-net-des-menages-2026q1", "officiel", "lu"),
"fmi": ("Belgique : consultation 2025 au titre de l'article IV", "Fonds monétaire international", "19 février 2026", "https://www.imf.org/en/publications/cr/issues/2026/02/19/belgium-2025-article-iv-consultation-press-release-staff-report-and-statement-by-the-574079", "international", "lu"),
"ce-pays": ("2026 Country Report - Belgium", "Commission européenne", "juin 2026", "https://data.consilium.europa.eu/doc/document/ST-10116-2026-ADD-1/en/pdf", "international", "lu"),

"alerte": ("Rapport 2027 sur le mécanisme d'alerte (déséquilibres macroéconomiques)", "Commission européenne", "novembre 2026", "https://data.consilium.europa.eu/doc/document/ST-16391-2026-INIT/en/pdf", "international", "lu"),

# --- Euroclear
"euroclear": ("Results for the first half year ended 30 June 2026", "Euroclear", "17 juillet 2026", "https://www.euroclear.com/newsandinsights/en/press/2026/mr-20-euroclear-h1-2026-results.html", "interesse", "lu"),
"kyiv": ("Russia's legal siege over assets continues, costing Euroclear hundreds of millions", "The Kyiv Independent", "30 octobre 2026", "https://kyivindependent.com/russias-legal-siege-over-assets-continues-costing-euroclear-hundreds-of-millions-of-euros-in-2026/", "presse", "lu"),
"bankinglaw": ("Russian assets at Euroclear: immobilised, not confiscated", "bankinglaw.be (Gilles Laguesse)", "9 septembre 2026", "https://bankinglaw.be/en/russian-assets-euroclear-immobilised/", "academique", "lu"),

# --- Sécurité
"vsse": ("Intelligence Report 2025", "Sûreté de l'État (VSSE)", "janvier 2026", "https://vsse.be/sites/default/files/2026-01/IR25-EN.pdf", "officiel", "lu"),
"sgrs": ("Les renseignements militaires avertissent les entreprises de défense d'une menace tangible", "Belga, via La DH", "24 décembre 2026", "https://www.dhnet.be/dernieres-depeches/2026/12/24/les-renseignements-militaires-avertissent-les-entreprises-de-defense-dune-menace-tangible-2CEDJBCAHRHBPNIOGJ5GKQKUIQ/", "presse", "lu"),
"sipri": ("Trends in World Military Expenditure, 2025", "SIPRI", "avril 2026", "https://www.sipri.org/sites/default/files/2026-04/2604_milex_2025.pdf", "academique", "lu"),
"otan-bt": ("Belgium reaches NATO target but remains among Europe's lowest spenders", "The Brussels Times", "18 juin 2026", "https://www.brusselstimes.com/belgium/2198215/belgium-reaches-nato-target-for-defence-spending-but-remains-among-europes-lowest-spenders/", "presse", "lu"),
"vrt-def": ("Belgium to keep defence spending at 2% of GDP till 2029", "VRT NWS", "8 juillet 2026", "https://www.vrt.be/vrtnws/en/2026/07/08/belgium-to-keep-defence-spending-at-2-of-gdp-till-2029-commitm/", "presse", "lu"),
"ouvalargent": ("Sécurité, justice et défense", "Où va l'argent ?", "2026", "https://ouvalargent.be/fr/depenses/securite-justice-defense/", "citoyen", "lu"),
"bnra": ("What are the biggest threats to Belgium? (présentation de l'évaluation nationale des risques)", "The Brussels Times", "29 octobre 2024", "https://brusselstimes.com/belgium/1288892/cyberattacks-fake-news-and-climate-change-what-are-the-biggest-threats-to-belgium/", "presse", "lu"),
"ccb": ("Key figures 2025", "Centre pour la cybersécurité Belgique (CCB)", "2026", "https://ccb.belgium.be/news/key-figures-2025", "officiel", "lu"),
"cyber-bt": ("More cyber incidents in nine months than in all of 2025", "The Brussels Times, d'après L'Echo", "automne 2026", "https://www.brusselstimes.com/business/2364134/belgian-businesses-report-more-cyber-incidents-in-nine-months-than-in-all-of-2025", "presse", "lu"),
"nis2": ("Federal agencies not ready for cybersecurity law, auditors say", "The Brussels Times, d'après la Cour des comptes", "14 septembre 2026", "https://www.brusselstimes.com/2317769/federal-agencies-not-ready-for-cybersecurity-law-auditors-say", "presse", "lu"),

# --- Économie et emploi
"coin": ("Taxing Wages 2026, vue d'ensemble", "OCDE", "avril 2026", "https://www.oecd.org/en/publications/2026/04/taxing-wages-2026_d1f39986/full-report/overview_d93131c3.html", "international", "lu"),
"cce": ("Le coût salarial horaire belge évolue moins vite que celui des pays voisins", "BX1, d'après le Conseil central de l'économie", "18 février 2026", "https://bx1.be/categories/economie/le-cout-salarial-horaire-belge-evolue-moins-vite-que-celui-des-pays-voisins/", "presse", "lu"),
"chimie-bt": ("Job losses mount as Belgium's chemicals crisis deepens", "The Brussels Times, d'après De Standaard et GraydonCreditsafe", "24 décembre 2026", "https://www.brusselstimes.com/2462973/job-losses-mount-as-belgiums-chemicals-crisis-deepens", "presse", "lu"),
"port": ("Strong recovery in container throughput in volatile trading environment", "Port of Antwerp-Bruges, via AJOT", "octobre 2026", "https://www.ajot.com/news/port-of-antwerp-bruges-sees-strong-recovery-in-container-throughput-in-volatile-trading-environment", "interesse", "lu"),
"port25": ("Port of Antwerp-Bruges clôture l'année 2025", "Port of Antwerp-Bruges", "janvier 2026", "https://newsroom.portofantwerpbruges.com/fr/communiques-de-presse/port-of-antwerp-bruges-cl%C3%B4ture-lann%C3%A9e-2025-en-faisant-preuve-de-r%C3%A9silience-dans-une-p%C3%A9riode-de-turbulences-%C3%A9conomiques", "interesse", "lu"),
"emploi-t3": ("Le taux de chômage des jeunes dépasse la barre des 20 % (Statbel, T3 2026)", "Belga, via La DH", "10 décembre 2026", "https://www.dhnet.be/dernieres-depeches/2026/12/10/le-taux-de-chomage-des-jeunes-depasse-la-barre-des-20-Y2EZV2K5CJFYNEH733KRE3O4QA/", "presse", "lu"),
"chomage-libre": ("Où basculent les exclus du chômage, région par région", "La Libre, d'après le SPP Intégration sociale et l'Onem", "3 septembre 2026", "https://www.lalibre.be/belgique/2026/09/03/en-flandre-les-exclus-du-chomage-sont-plus-nombreux-quen-wallonie-ou-a-bruxelles-a-basculer-sur-la-mutuelle-VW3UVXHCRVABJPDPXFKZ7OFWYY/", "presse", "lu"),
"chomage-ps": ("Le PS dénonce un « échec » de la réforme du chômage", "Belga, via La DH", "3 décembre 2026", "https://www.dhnet.be/dernieres-depeches/2026/12/03/reforme-du-chomage-le-ps-denonce-un-echec-de-la-reforme-du-chomage-MQZCZO65YRC37IEC74NG6DSVUA/", "presse", "lu"),

# --- Énergie et infrastructures
"elia-hiver": ("La sécurité d'approvisionnement entièrement assurée pour l'hiver 2026-2027", "RTBF Actus, d'après Elia", "30 octobre 2025", "https://www.rtbf.be/article/la-securite-d-approvisionnement-electrique-entierement-assuree-pour-l-hiver-2026-2027annonce-elia-11624829", "presse", "lu"),
"elia-etude": ("Étude Adequacy & Flexibility 2026-2036, communiqué", "Elia", "27 juin 2025", "https://www.elia.be/-/media/project/elia/shared/documents/press-releases/2025/20250627_pressreleaseadeqflex_fr.pdf", "interesse", "lu"),
"nuc-libre": ("Les milliards des provisions nucléaires au cœur de la bataille entre Engie et le gouvernement", "La Libre", "11 décembre 2026", "https://www.lalibre.be/economie/conjoncture/2026/12/11/les-milliards-des-provisions-nucleaires-au-coeur-de-la-bataille-entre-engie-et-le-gouvernement-RDWCT6QI4RGHHFLJZGUHQ5PP3A/", "presse", "lu"),
"nuc-moustique": ("La facture qui fait dérailler les négociations nucléaires entre Engie et l'État", "Moustique", "15 décembre 2026", "https://www.moustique.be/notre-epoque/les-infos/2026/12/15/29-milliards-deuros-la-facture-cachee-qui-fait-derailler-les-negociations-nucleaires-entre-engie-et-letat-belge-KHZPJT2ODZC4BA57HKZCH7MQSM/", "presse", "lu"),
"consultance": ("La prolongation de Doel 4 et Tihange 3 a coûté 16,5 millions en consultance", "Trends-Tendances", "2026", "https://trends.levif.be/a-la-une/energie/nucleaire/la-prolongation-des-doel-4-et-tihange-3-a-coute-165-millions-en-consultance/", "presse", "lu"),
"ile": ("Princess Elisabeth Island's total cost remains confidential", "The Brussels Times", "7 septembre 2026", "https://www.brusselstimes.com/belgium/2307508/princess-elisabeth-islands-total-cost-remains-confidential", "presse", "lu"),
"mog": ("Extension du Modular Offshore Grid : date limite de mise en service", "Conseil des ministres, news.belgium.be", "18 juillet 2026", "https://news.belgium.be/fr/node/44859/pdf", "officiel", "lu"),
"ponts": ("Les ponts wallons dangereux pour la circulation sont fermés, assure le ministre", "RTBF Actus et Belga", "13 juillet 2026", "https://www.rtbf.be/article/les-ponts-wallons-dangereux-pour-la-circulation-sont-fermes-assure-le-ministre-desquesnes-11757309", "presse", "lu"),

# --- Climat et environnement
"chaleur-en": ("Belgium logs nearly 3,000 excess deaths during summer heatwaves", "Euronews, d'après Sciensano", "3 septembre 2026", "https://euronews.com/my-europe/2026/09/03/belgium-logs-nearly-3000-excess-deaths-during-summer-heatwaves-health-institute-says", "presse", "lu"),
"chaleur-libre": ("Le lourd bilan de la canicule en Belgique : une surmortalité record en Europe", "La Libre et Belga", "27 juillet 2026", "https://www.lalibre.be/belgique/societe/2026/07/27/le-lourd-bilan-de-la-canicule-en-belgique-une-surmortalite-record-en-europe-BUPBMKWCHNDJFHSDP23P5HGWEM/", "presse", "lu"),
"sciensano": ("Surveillance de la mortalité, données préliminaires", "Sciensano", "juillet 2026", "https://matra.sciensano.be/PDFs/flash202607.pdf", "officiel", "lu"),
"bcra": ("Évaluation belge des risques climatiques, dossier de presse", "CERAC", "novembre 2025", "https://news.belgium.be/sites/default/files/news-items/attachments/2025-11/BCRA_Dossier%20de%20presse_FR..pdf", "officiel", "lu"),
"cerac-eco": ("Évaluation des risques climatiques : économie et finances", "CERAC", "novembre 2025", "https://www.cerac.be/fr/bcra/economie-et-finances", "officiel", "lu"),
"assuralia": ("Cinq ans après les inondations", "Assuralia", "30 juin 2026", "https://press.assuralia.be/cinq-ans-apres-les-inondations-les-assureurs-oeuvrent-pour-davantage-de-prevention-et-un-cadre-legal-operationnel", "interesse", "lu"),
"eau": ("Water Wise EU: Belgium", "Commission européenne, DG Environnement", "consulté en 2026", "https://environment.ec.europa.eu/topics/water/water-wise-eu/belgium_en", "international", "lu"),
"clientearth": ("Human rights complaint filed against Belgium over PFAS", "ClientEarth", "8 juillet 2026", "https://www.clientearth.org/latest/press-office/press-releases/human-rights-complaint-filed-against-belgium-over-pfas/", "interesse", "lu"),

# --- Social, santé, école
"silc": ("The evolution of the social situation and social protection in Belgium, résultats EU-SILC 2025", "SPF Sécurité sociale", "2026", "https://socialsecurity.belgium.be/sites/default/files/content/docs/en/publications/silc/silc-analysis-social-situation-and-protection-belgium-2025-results-en.pdf", "officiel", "lu"),
"silc-belga": ("Poverty indicators decline in Belgium, but regional gaps persist", "Belga News Agency, d'après Statbel", "février 2026", "https://www.belganewsagency.eu/poverty-indicators-decline-in-belgium-but-regional-gaps-persist", "presse", "lu"),
"bx1-arope": ("Plus d'un Bruxellois sur trois est exposé au risque de pauvreté (Statbel, SILC 2024)", "BX1", "16 octobre 2025", "https://bx1.be/categories/news/plus-dun-bruxellois-sur-trois-est-expose-au-risque-de-pauvrete-il-sagit-du-taux-le-plus-eleve-du-pays/", "presse", "lu"),
"statbel-arope": ("Risque de pauvreté ou d'exclusion sociale", "Statbel", "5 février 2026", "https://statbel.fgov.be/fr/themes/menages/pauvrete-et-conditions-de-vie/risque-de-pauvrete-ou-dexclusion-sociale", "officiel", "repris"),
"vivalis": ("Baromètre social 2025, résumé", "Vivalis, Observatoire de la santé et du social", "avril 2026", "https://www.vivalis.brussels/sites/default/files/2026-04/Barometre2025ResumeFR_5_1.pdf", "officiel", "lu"),
"cev": ("Vieillissement en Belgique à l'horizon 2070 (résumé du rapport 2026 du Comité d'étude sur le vieillissement)", "Forum for the Future", "juillet 2026", "https://blog.forumforthefuture.be/fr/article/vieillissement-en-belgique-a-lhorizon-2070-les-depenses-sociales-augmentent-jusquen-2050-puis-se-stabilisent-../31873", "interesse", "lu"),
"inami": ("Statistiques sur l'invalidité des salariés et chômeurs en 2025", "INAMI", "2026", "https://www.inami.fgov.be/fr/statistiques/statistiques-indemnites/statistiques-2025/statistiques-sur-l-invalidite-des-travailleurs-salaries-et-chomeurs-en-2025", "officiel", "lu"),
"invalides": ("Plus de 576 000 Belges indemnisés en invalidité en 2025", "Pharma-Sphere, d'après l'INAMI", "2026", "https://www.pharma-sphere.be/fr/actualites/invalidite-de-longue-duree-plus-de-576-000-belges-indemnises-en-2025-les-troubles-mentaux-restent-la-premiere-cause.html", "presse", "repris"),
"maha": ("Analyse MAHA 2026 des hôpitaux généraux (exercice 2025)", "Belfius", "novembre 2026", "https://www.belfius.be/about-us/dam/corporate/press-room/press-articles/downloads/fr/2026/Conférence-de-presse-Slides-MAHA-FR.pdf", "interesse", "lu"),
"afmps": ("Le nombre de médicaments indisponibles a baissé de 21 % en 2025", "Belga, via La DH, d'après l'AFMPS", "20 octobre 2026", "https://www.dhnet.be/dernieres-depeches/2026/10/20/le-nombre-de-medicaments-indisponibles-a-baisse-de-21-en-2025-RVFPJYWMW5EZ5PGM7PAZFGECKI/", "presse", "lu"),
"pisa-ulg": ("PISA 2025, synthèse et diapositives", "Université de Liège (équipe PISA-FWB)", "8 septembre 2026", "https://orbi.uliege.be/bitstream/2268/349304/2/pisa2025_synthese_et_slides_08092026.pdf", "academique", "lu"),
"pisa-csc": ("PISA 2025, note de synthèse", "CSC-Enseignement", "septembre 2026", "https://www.lacsc.be/docs/default-source/acv-csc-docsitemap/6000-centrales/6660-csc-enseignement/6690-documents/documents-thematiques/pisa-2025.pdf?sfvrsn=4df40223_1", "interesse", "lu"),
"pisa-mr": ("PISA 2025 : face au recul de nos élèves", "Mouvement réformateur", "septembre 2026", "https://www.mr.be/actu/nos-positions-3/pisa-2025-face-au-recul-de-nos-eleves-les-reformes-de-l-enseignement-portees-par-le-mr-sont-plus-necessaires-que-jamais-1998", "interesse", "repris"),

# --- Justice
"ccsp": ("Rapport annuel 2025", "Conseil central de surveillance pénitentiaire", "mai 2026", "https://ccsp.belgium.be/wp-content/uploads/2026/05/Rapport-annuel-2025-du-CCSP.pdf", "officiel", "lu"),
"lpost": ("Surpopulation carcérale : déclarations de la ministre à la Chambre", "L-Post", "4 juin 2026", "https://lpost.be/breaking-news/surpopulation-carcerale-en-raison-du-non-respect-de-differentes-obligations-de-bien-etre-la-belgique-doit-payer-200-millions-deuros-dastreintes/", "presse", "lu"),
"etat-droit": ("Rapport 2026 sur l'État de droit, chapitre Belgique", "Commission européenne", "juillet 2026", "https://data.consilium.europa.eu/doc/document/ST-11674-2026-ADD-2/fr/pdf", "international", "lu"),
"cedh": ("La Belgique condamnée par la CEDH pour avoir laissé à la rue des demandeurs d'asile", "L'Avenir", "9 avril 2026", "https://www.lavenir.net/actu/belgique/2026/04/09/la-belgique-condamnee-par-la-cedh-pour-avoir-laisse-a-la-rue-des-demandeurs-dasile-GEIR7ONNDFCADCNOBTB5MY3JJI/", "presse", "lu"),
"astreintes": ("L'État belge accumule les astreintes et refuse de les payer", "L'Avenir", "20 avril 2026", "https://www.lavenir.net/actu/2026/04/20/letat-belge-accumule-les-astreintes-et-se-refuse-a-les-payer-plusieurs-centaines-de-millions-deuros-en-jeu-W3HEG3ZQVBDNVMH6U4HTT3TBKE/", "presse", "lu"),
"safe": ("Faits et chiffres", "safe.brussels", "2026", "https://safe.brussels/fr/faits-chiffres", "officiel", "lu"),
"tirs26": ("Rétrospective 2026 : une année marquante pour la police", "BX1", "décembre 2026", "https://bx1.be/categories/societe/retrospective-2026-trafic-de-drogue-manifestations-retour-sur-une-annee-marquante-pour-la-police/", "presse", "lu"),
"cocaine": ("Amount of cocaine seized in Antwerp last year falls below record figures", "The Brussels Times", "janvier 2026", "https://www.brusselstimes.com/1929200/amount-of-cocaine-seized-in-antwerp-last-year-falls-below-record-figures", "presse", "lu"),
"conteneurs": ("Surpopulation carcérale : pas de conteneurs aménagés avant 2029", "Belga, via La Libre", "20 octobre 2026", "https://www.lalibre.be/dernieres-depeches/2026/10/20/surpopulation-carcerale-pas-de-conteneurs-amenages-avant-2029-pour-contrer-la-surpopulation-carcerale-F5DUMSRJOREFVM36ET2OBVZ62U/", "presse", "lu"),
"narco": ("« La Belgique devient un narco-État » : lettre ouverte d'une juge d'instruction anversoise", "RTBF Actus", "27 octobre 2025", "https://www.rtbf.be/article/la-belgique-devient-un-narco-etat-une-juge-d-instruction-anversoise-denonce-la-situation-dans-une-lettre-ouverte-11622802", "presse", "lu"),

# --- Documents de départ
"doc-a": ("Anatomie d'un État sous tension (document A)", "Document fourni par le commanditaire du site", "26 décembre 2026", "", "citoyen", "lu"),
"doc-b": ("Anatomie d'une fragilité (document B)", "Document fourni par le commanditaire du site", "26 décembre 2026", "", "citoyen", "lu"),
}

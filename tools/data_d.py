# -*- coding: utf-8 -*-
# Projets personnels ajoutés en décembre 2026 (sites hébergés sur GitHub Pages)
from data_c import A, LIST, ORDER, SHORT, Q

A["appli-revision"] = dict(
 kicker="Projet personnel · application de révision", title="Mes révisions : une appli pour préparer le DAEU B",
 lead="Une application de révision qui s’installe sur le téléphone : une fiche par chapitre, des exercices corrigés et un planning de la semaine.",
 desc="Projet personnel : une application de révision pour le DAEU B, installable sur téléphone, avec 42 chapitres, des exercices corrigés et un planning hebdomadaire.",
 cover=("appli-revision.jpg","Écran d’accueil de l’application Mes révisions : progression du DAEU B et cinq matières"),
 link=("https://massfr.github.io/mes-revisions/","Ouvrir l’application"),
 meta=[("Rôle","Conception et développement"),("Client","Projet personnel"),("Outil","HTML, CSS, JavaScript"),("Public","Candidats au DAEU B")],
 ctx=("Réviser partout, même sans connexion",["Après les quatre fiches interactives, je voulais réunir toutes les matières au même endroit. J’ai fait une application que l’on ouvre depuis un lien et que l’on installe sur l’écran d’accueil, comme une application classique.","Elle est gratuite, sans compte, et fonctionne sans connexion une fois ouverte. La progression est enregistrée sur le téléphone, et un bouton de sauvegarde permet de la télécharger ou de la restaurer."]),
 steps=("Ce qu’il y a dedans",[("Reprendre le programme","42 chapitres issus du cours en ligne du DAEU B 2026 : biologie, chimie, géologie, mathématiques et français. Chaque chapitre a sa fiche avec les notions clés."),("Des exercices qui changent","En maths et en chimie, les exercices sont générés avec des valeurs au hasard, et la correction est calculée étape par étape. Les autres matières ont une banque d’exercices rédigés et corrigés."),("Organiser la semaine","Un planning de la semaine, une barre de progression par matière et un tirage « au hasard » pour réviser un chapitre sans choisir.")]),
 shots=[],
 res=("L’application en chiffres",[("42","chapitres dans 5 matières"),("0","compte à créer, et aucune connexion nécessaire une fois l’appli ouverte"),("2","systèmes : iPhone (Safari) et Android (Chrome) pour l’installer")]),
 quote=False, nxt="punchline")

A["punchline"] = dict(
 kicker="Projet personnel · jeux musicaux", title="Punchline : blindtests, mini-jeux et tierlists",
 lead="Un site de jeux musicaux gratuit autour du rap, du rock, de la variété et de la chanson française.",
 desc="Projet personnel : Punchline, un site gratuit de blindtests, mini-jeux et tierlists musicales, sans inscription, dans un seul fichier HTML.",
 cover=("punchline.jpg","Accueil du site Punchline : titre en grand sur fond bleu et pochettes d’albums"),
 link=("https://massfr.github.io/Punchline/","Jouer sur Punchline"),
 meta=[("Rôle","Conception, design et développement"),("Client","Projet personnel"),("Outil","HTML, CSS, JavaScript"),("Public","Amateurs de musique")],
 ctx=("Jouer en quelques secondes",["Je voulais un site où l’on joue tout de suite avec ses amis, sans créer de compte ni payer. Punchline propose des blindtests par thème ou par artiste, des mini-jeux et des tierlists, de Piaf à aujourd’hui.","Le site tient dans un seul fichier index.html. Les extraits audio de 30 secondes et les pochettes viennent de l’API iTunes d’Apple, et les paroles de LRCLIB."]),
 steps=("Ce qu’on peut y faire",[("Les blindtests","245 blindtests classés par thème ou par artiste, et un créateur pour monter le sien."),("Les mini-jeux","15 mini-jeux autour de la musique, avec un classement par jeu enregistré dans le navigateur."),("Les tierlists","Classer des albums à partir de leurs pochettes, pour comparer ses goûts.")]),
 shots=[],
 res=("Punchline en chiffres",[("15","mini-jeux"),("245","blindtests"),("1","seul fichier HTML, sans compte ni inscription")]),
 quote=False, nxt="punchline")

A["asm-stats"] = dict(
 kicker="Projet personnel · statistiques de football", title="Monaco Stats : les chiffres de l’AS Monaco au même endroit",
 lead="Un site de statistiques sur les joueurs et les matchs de l’AS Monaco, mis à jour chaque jour.",
 desc="Projet personnel : Monaco Stats, un site de statistiques sur l’AS Monaco avec fiches joueurs, matchs, xG, comparateur et centre de formation, mis à jour chaque jour.",
 cover=("asm-stats.jpg","Accueil de Monaco Stats : prochain match, classement, buts marqués et meilleurs buteurs"),
 link=("https://massfr.github.io/monaco-stats/","Ouvrir Monaco Stats"),
 meta=[("Rôle","Conception et développement"),("Client","Projet personnel"),("Outil","HTML, CSS, JavaScript, Python"),("Public","Supporters de l’AS Monaco")],
 ctx=("Suivre mon club sans ouvrir dix sites",["L’AS Monaco est mon club favori, et ses statistiques sont dispersées entre plusieurs sites. J’ai voulu les réunir au même endroit : celles des joueurs professionnels, mais aussi celles du centre de formation.","Le site est écrit en HTML, CSS et JavaScript, sans framework. Il existe en français et en anglais, avec un mode sombre et un affichage mobile."]),
 steps=("Comment le site fonctionne",[("Récupérer les données","Des scripts Python lisent les statistiques officielles, les effectifs, le calendrier et le classement sur asmonaco.com, ainsi que les positions de tirs et les xG sur Understat."),("Mettre à jour tout seul","Un workflow GitHub Actions relance la collecte chaque matin, pour que les chiffres restent à jour sans intervention."),("Afficher les chiffres","Fiche joueur avec carte de chaleur des tirs et radar, comparateur de deux joueurs, calendrier exportable, équipe de la saison en 4-3-3 et page dédiée aux jeunes.")]),
 shots=[],
 res=("Monaco Stats en chiffres",[("1×/jour","mise à jour automatique des données"),("2","saisons couvertes : 2025/26 et 2026/27"),("2","langues : français et anglais")]),
 quote=False, nxt="punchline")

A["atlas-totalenergies"] = dict(
 kicker="Projet personnel · TotalEnergies", title="Atlas des projets TotalEnergies : 58 projets expliqués",
 lead="Un site indépendant qui explique 58 projets de TotalEnergies à partir de deux documents publics, avec une carte du monde interactive.",
 desc="Projet personnel : un atlas non officiel de 58 projets TotalEnergies, expliqués à partir du Document d’enregistrement universel 2025, avec carte, fiches et chiffres.",
 cover=("atlas-total.jpg","Accueil de l’Atlas des projets TotalEnergies : courbes de niveau colorées sur fond bleu nuit"),
 link=("https://massfr.github.io/atlas-totalenergies/","Voir l’atlas"),
 meta=[("Rôle","Rédaction, conception et développement"),("Client","Projet personnel, non officiel"),("Outil","HTML, CSS, JavaScript"),("Public","Curieux, étudiants, candidats")],
 ctx=("Rendre un document officiel lisible",["J’ai travaillé chez TotalEnergies. Ses documents officiels sont très longs et se lisent mal quand on n’est pas du métier. Je suis parti du Document d’enregistrement universel 2025 et du rapport Sustainability & Climate 2026 pour expliquer des projets concrets.","Le site est indépendant : il n’est ni édité ni validé par TotalEnergies. Tous les chiffres viennent des deux documents, avec la page citée sur chaque fiche."]),
 steps=("Comment je l’ai construit",[("Sélectionner 58 projets","Du champ gazier de la mer du Nord à la centrale solaire du Texas : des projets réels, présentés avec les chiffres publiés."),("Expliquer chaque projet","Une fiche par projet, en français et en anglais, avec la source et une carte de localisation. Les positions sont approximatives."),("Vérifier avant de publier","Des tests automatiques contrôlent l’affichage sur 11 tailles d’écran, les contrastes, les titres, les descriptions et les liens.")]),
 shots=[],
 res=("L’atlas en chiffres",[("58","projets expliqués"),("2","documents publics comme seules sources"),("2","langues : français et anglais, en thème clair ou sombre")]),
 quote=False, nxt="punchline")

LIST += [
 ("appli-revision","appli-revision.jpg","Écran d’accueil de l’application Mes révisions : progression du DAEU B et cinq matières","Mes révisions","Appli de révision DAEU B · 2026","web"),
 ("punchline","punchline.jpg","Accueil du site Punchline : titre en grand sur fond bleu et pochettes d’albums","Punchline","Blindtests et mini-jeux musicaux · 2026","web"),
 ("asm-stats","asm-stats.jpg","Accueil de Monaco Stats : prochain match, classement, buts marqués et meilleurs buteurs","Monaco Stats","Statistiques de l’AS Monaco · 2026","web"),
 ("atlas-totalenergies","atlas-total.jpg","Accueil de l’Atlas des projets TotalEnergies : courbes de niveau colorées sur fond bleu nuit","Atlas TotalEnergies","58 projets expliqués · 2026","web red"),
]
ORDER += ["appli-revision","punchline","asm-stats","atlas-totalenergies"]
SHORT.update({"appli-revision":"Mes révisions : l’appli du DAEU B","punchline":"Punchline : blindtests et mini-jeux","asm-stats":"Monaco Stats : statistiques de l’AS Monaco","atlas-totalenergies":"Atlas TotalEnergies : 58 projets expliqués"})
for i, s in enumerate(ORDER):
    A[s]["nxt"] = ORDER[(i+1) % len(ORDER)]

# retirés du portfolio (illustrations provisoires, pas de vrai projet à montrer)
for _s in ("intermarche", "totalenergies", "thinkdeep"):
    ORDER.remove(_s); A.pop(_s, None); SHORT.pop(_s, None)
for i, s in enumerate(ORDER):
    A[s]["nxt"] = ORDER[(i+1) % len(ORDER)]

A["bureau-3d"] = dict(
 kicker="Projet personnel · portfolio en 3D", title="Le bureau de Massimo : un portfolio en 3D sur une île flottante",
 lead="Un petit bureau posé sur une île dans les nuages. On tourne autour, et chaque objet que l’on clique ouvre une partie de mon parcours.",
 desc="Projet personnel : un portfolio interactif en 3D, un bureau sur une île flottante où chaque objet ouvre une partie du parcours, modélisé dans Blender et affiché avec Three.js.",
 cover=("bureau-3d.jpg","Le bureau de Massimo en 3D : une pièce meublée posée sur une île flottante, avec une cascade et des nuages"),
 link=("https://massfr.github.io/Bureau-3d-Massimo/","Visiter le bureau"),
 meta=[("Rôle","Modélisation 3D et développement"),("Client","Projet personnel"),("Outil","Blender, Three.js, GSAP"),("Public","Recruteurs et curieux")],
 ctx=("Présenter mon parcours autrement",["Un CV se lit en trente secondes. Je voulais qu’on puisse aussi découvrir mon profil en se promenant : j’ai reproduit mon bureau en 3D, avec ce qui me ressemble, du maillot de l’AS Monaco à la console de jeux.","Le maillot et les fanions ouvrent la partie foot, la télé et la manette celle des jeux vidéo, le robot celle sur la tech et l’IA, la chaise la présentation. Le bouton « Mon CV » télécharge le CV en PDF."]),
 steps=("Comment je l’ai construit",[("Modéliser la scène dans Blender","Des scripts Python construisent la pièce, les meubles et l’île dans Blender. Les lumières sont calculées à l’avance (baking) dans des textures, une version de jour et une de nuit, pour que le site reste fluide sur un téléphone."),("Animer la page avec Three.js","Le modèle est affiché avec Three.js, et les animations avec GSAP. Le robot se déplace en contournant les meubles, la cascade coule, des oiseaux et des papillons passent, et un bouton fait passer du jour à la nuit. La musique et les bruitages sont générés dans le navigateur.")]),
 shots=[],
 res=("Le bureau en chiffres",[("51","objets à cliquer, dont 14 qui ouvrent une partie du parcours"),("2","ambiances : de jour et de nuit, avec des lucioles")]),
 quote=False, nxt="punchline")

LIST.insert(0, ("bureau-3d","bureau-3d.jpg","Le bureau de Massimo en 3D : une pièce meublée posée sur une île flottante, avec une cascade et des nuages","Le bureau en 3D","Portfolio interactif · 2026","web"))
ORDER.insert(0, "bureau-3d")
SHORT["bureau-3d"] = "Le bureau en 3D : un portfolio sur une île"
for i, s in enumerate(ORDER):
    A[s]["nxt"] = ORDER[(i+1) % len(ORDER)]

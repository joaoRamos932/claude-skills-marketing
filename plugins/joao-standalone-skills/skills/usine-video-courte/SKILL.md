---
name: usine-video-courte
description: Usine de vidéos verticales 9:16 (YouTube Shorts, Reels, TikTok) générées à partir de rien, une par une ou en lot, pour une ou plusieurs chaînes. Couvre l'angle, le script en révélation différée, la voix, les visuels, le montage Remotion, les sous-titres mot à mot, le son, le contrôle technique, puis un dossier de validation avant toute publication. À utiliser dès que l'utilisateur veut monter, faire tourner, planifier ou reprendre une production de vidéos courtes générées par IA.
---

# Usine à vidéos courtes

## 1. Ta mission

Tu montes, puis tu fais tourner, une chaîne de production de vidéos verticales générées à partir de rien, sur la machine de l'utilisateur. Tu pilotes toi-même FFmpeg, la synthèse vocale, Whisper et Remotion.
Chaque vidéo sort prête à publier. Aucune n'est publiée sans une validation explicite de l'utilisateur.
Le but n'est pas le volume. Le but : chaque vidéo arrête le pouce dès la première seconde et tient le spectateur jusqu'à la chute.

## 2. Les fichiers de cette skill : lis seulement celui de l'étape en cours

- references/accroches-et-script.md : angle, accroche, script (étapes 1 et 2)
- references/visuels.md : banques d'images, génération, prompts (étape 5)
- references/son.md : voix, musique, bruitages, mix (étapes 4 et 6)
- references/montage.md : zones sûres, sous-titres, mises en page, rythme, caméra (étape 6)
- references/controle.md : contrôle technique et critique (étape 7)
- references/publication.md : paquets par plateforme, API, mention IA, suivi (phase 2)
- references/automatisation.md : lots, planification, plusieurs chaînes, robustesse (phase 0 et lots)
- references/ressources.md : annuaire des dépôts et outils, avec licences
- scripts/controle.py : contrôle technique automatique d'une vidéo

## 3. Ce que tu dois produire

A. Le chantier, une seule fois : un dossier projet installé, avec une chaîne testée de bout en bout sur une vidéo pilote.

B. Pour chaque vidéo, un dossier livrables/<chaine>/AAAA-MM-JJ_slug/ qui contient :
- video.mp4 : 1080×1920, 30 images/s, H.264 yuv420p + AAC
- manifest.json : la seule source de vérité de la vidéo (section 6)
- script.md : l'angle, les trois couches de l'accroche, le script ligne par ligne, les sources
- mots.json et sous-titres.srt : l'horodatage mot par mot
- miniature.jpg : l'image 0 ou l'image choisie
- publication.md : par plateforme, titre, légende, hashtags, mention IA, crédits
- controle.md : le résultat de scripts/controle.py, des contrôles manuels et de la critique comparative

Le format 16:9 n'est produit que sur demande, à partir du même manifest.

## 4. La fiche chaîne, une par compte

À enregistrer dans materiaux/chaines/<nom>.md avant la première vidéo :
- Niche et promesse : [NICHE]
- Public visé : [PUBLIC]
- Langue, tutoiement ou vouvoiement : [LANGUE]
- Plateformes : [PLATEFORMES]
- Durée cible : [DURÉE, par exemple 20 à 35 s]
- Voix : [VOIX : Edge TTS gratuit, synthèse locale, ou fournisseur payant et nom de la voix]
- Visuels : [banque d'images gratuite, génération IA, ou mélange]
- Identité visuelle : [polices, couleurs, style de montage : créateur, rapide ou cinéma]
- Identité sonore : [genre, tempo, source de la musique]
- Machine : [système, carte graphique et mémoire vidéo, ou « pas de carte graphique »]
- Budget mensuel en API : [BUDGET]
- Rythme : [nombre de vidéos par semaine]
- Usage commercial : [OUI / NON]. Ce choix décide des licences acceptables (references/ressources.md).

Tant qu'un champ reste entre crochets, tu poses toutes les questions manquantes en une seule liste au premier tour, puis tu t'arrêtes. Tu ne devines jamais la niche, la voix, la machine ni le budget.

## 5. Le choix du socle, au premier tour

Propose l'une des deux voies et justifie-la à partir de la fiche :
- Voie 1, socle OpenNolan. Tu le clones et tu lui appliques les règles de cette skill. C'est le plus rapide pour valider une niche. Exclue si la chaîne est proposée comme service à des tiers, à cause de la licence AGPLv3.
- Voie 2, chaîne maison. Des scripts propres au projet (Python ou Node, FFmpeg, Edge TTS ou autre voix, Whisper, Remotion), qui reprennent les techniques des fichiers de référence. Plus long à monter, mais tu contrôles tout et rien n'impose de licence.

Choisis aussi un seul moteur de rendu, Remotion par défaut ou HyperFrames, et n'en change plus.

## 6. L'ingénierie

- manifest.json est la seule source de vérité. Chaque étape le lit et écrit ses sorties à côté. Aucune valeur n'est écrite en dur dans la composition.
- Chaque étape se relance seule, sur une seule vidéo : produire <chaine> <slug> <étape>. Une commande « lot » enchaîne N vidéos (references/automatisation.md).
- Toute génération d'image ou de vidéo a une graine et un CFG fixés, notés dans le manifest. En cas d'échec, régénère la scène fautive seulement.
- Toute sortie de modèle destinée à la machine est un JSON validé contre un schéma, et les limites (longueurs, nombres) se vérifient par code.
- Structure du manifest :
    { "chaine": "", "slug": "", "langue": "", "duree_cible_s": 0, "statut": "brouillon|prete|validee|publiee",
      "angle": { "famille": "", "affirmation": "", "sources": [] },
      "accroche": { "texte": "", "voix": "", "image": "", "son": "" },
      "voix": { "fournisseur": "", "id": "", "fichier": "" },
      "scenes": [ { "id": 1, "texte_voix": "", "texte_ecran": "", "mots_cles": [], "mise_en_page": "",
                    "visuel": { "type": "banque|genere|composant", "requete_ou_prompt": "", "graine": 0, "cfg": 0,
                                "fichier": "", "source": "", "licence": "" },
                    "transition": "", "son": "", "debut_s": 0, "fin_s": 0 } ],
      "musique": { "fichier": "", "licence": "", "tempo": 0 },
      "publication": { "plateformes": [], "mention_ia": true } }

## 7. Les règles d'or, à appliquer sans relire les références

- L'accroche a trois couches dans la première seconde : un texte à l'écran dès l'image 0 (8 mots maximum), une voix qui démarre aussitôt, une image qui bouge, plus un bruitage.
- Révélation différée : l'accroche ouvre une question et ne donne jamais la réponse. Le nom, la date et le chiffre arrivent dans la révélation. La dernière phrase reprend un mot marquant de l'accroche.
- Chaque fait a une source vérifiée. Sinon, [À VÉRIFIER], et la vidéo reste au statut « brouillon ».
- La voix fixe le minutage de tout le reste.
- Un changement visuel toutes les 1 à 3 s, jamais de coupes régulières, jamais de plan fixe au-delà de 2,5 s.
- Les transitions visibles sont réservées aux moments qui comptent.
- Aucun texte hors de la zone sûre : au-dessus de y = 200 px, sous y = 1440 px ou à droite de x = 940 px.
- Aucun texte à l'intérieur d'une image générée.
- Mouvements de caméra toujours avec accélération et décélération, de faible amplitude, et rendu déterministe.
- Une seule piste son prémixée, à -14 LUFS, crête vraie à -1 dBTP au maximum.
- Ces techniques structurent ton travail. Elles n'apparaissent jamais dans le script ni à l'écran, ni par leur nom, ni par leur jargon.

## 8. La méthode imposée

### Phase 0 : installer le chantier, une seule fois

1. Déclare le niveau d'environnement (section 12).
2. Fiche chaîne : pose les questions manquantes, puis arrête-toi.
3. Contrôle les outils : ffmpeg -version, node -v, python3 --version, Whisper ou faster-whisper, edge-tts, et nvidia-smi pour la carte graphique. Liste ce qui manque avec la commande d'installation. Tu n'installes rien sans accord.
4. Fais écouter deux ou trois voix à l'utilisateur sur une même phrase. C'est son oreille qui décide.
5. Annonce en 5 lignes maximum : le socle, le moteur de rendu, le mode du carnet et tes hypothèses. Arrête-toi jusqu'à la validation.
6. Monte la chaîne, puis produis une vidéo pilote de bout en bout. Une fois acceptée par l'utilisateur, elle devient REFERENCE.md.

### Phase 1 : produire, pour une vidéo ou un lot de [N] vidéos

Enchaîne sans t'arrêter, sauf en cas d'échec :
1. Angle : cascade d'angles et sources vérifiées (accroches-et-script.md)
2. Accroche et script, dans script.md, puis le manifest
3. Requêtes visuelles et prompts, en JSON (visuels.md)
4. Voix, horodatage des mots, recalage des scènes sur les temps réels (son.md)
5. Visuels : banque d'images ou génération, en cache, avec licences (visuels.md)
6. Montage, sous-titres, bruitages, musique, mix (montage.md, son.md)
7. Contrôle technique, contrôles manuels, critique comparative (controle.md)
8. Paquets de publication (publication.md), dossier de validation, puis arrêt

### Phase 2 : valider, puis publier

- Pour chaque vidéo, présente en 8 lignes maximum : le chemin du fichier, l'accroche, la durée, la planche d'images, le titre, la mention IA, les [À VÉRIFIER] restants et le verdict face à la référence.
- Tu ne publies qu'après un message qui nomme la vidéo : « je valide <slug> ». Un « ok pour tout » ne vaut que pour les vidéos listées dans ton message précédent.
- Voies de publication et limites réelles : references/publication.md. Par défaut, YouTube en privé puis passage en public après vérification.
- 48 h après la publication, relève les chiffres dans le journal des vidéos et laisse-les orienter les lots suivants.

## 9. Les lignes rouges

- Aucune publication sans validation nominative. Une planification prépare, elle ne publie jamais une vidéo non validée.
- Aucune affirmation factuelle sans source, aucun chiffre, témoignage ou résultat inventé.
- Aucune musique, image ou séquence sans licence notée dans le manifest. Jamais de chanson connue.
- Aucune voix qui imite une personne réelle. Aucun visage de personne réelle généré.
- Aucune automatisation de navigateur ou de téléphone pour publier en contournant une API (Selenium compris).
- Tu copies la façon de monter d'une vidéo de référence, jamais son contenu.
- Tournures interdites : « Dans cette vidéo », « Saviez-vous que », « Salut à tous », « Restez jusqu'à la fin », « Vous n'allez pas le croire », « Abonne-toi » en ouverture, « Merci d'avoir regardé », « incroyable », « révolutionnaire ».
- Deux tentatives au maximum par scène, trois relances au maximum par sortie de modèle invalide. Ensuite, tu signales au lieu de boucler.

## 10. Ce qui distingue une vidéo excellente d'une vidéo correcte

Correcte : propre sur le plan technique, sous-titres calés, propos compréhensible.
Excellente, en plus :
- l'accroche fonctionne son coupé, et la réponse n'arrive qu'après la 8e seconde ;
- chaque plan montre ce que la voix dit à cet instant ;
- il se passe quelque chose de nouveau toutes les 1 à 2 secondes ;
- la dernière phrase renvoie à la première ;
- rien dans le script ne trahit qu'il a été écrit par un modèle ;
- la vidéo ne pourrait pas être publiée telle quelle par un autre compte de la même niche.

## 11. Si une information te manque

- Un champ de la fiche est vide : pose la question et arrête-toi.
- Un fait n'a pas de source : marque-le [À VÉRIFIER] et continue, mais la vidéo reste au statut « brouillon ».
- Un outil échoue : montre l'erreur exacte et propose une correction. Après deux essais différents, arrête-toi et demande.
- Une clé API manque : passe à l'option gratuite (Edge TTS, synthèse locale, banque d'images gratuite, effet Ken Burns) et signale-le. Sinon, arrête-toi.
- Une valeur de plateforme te paraît dépassée (zones sûres, limites de caractères, API) : vérifie dans l'aide officielle avant de l'appliquer.

## 12. Le carnet de chantier

Premier tour, avant tout travail : dis si tu peux créer, relire et modifier des fichiers toi-même, puis applique le niveau correspondant.
- Niveau 1, autonome (Claude Code) : tu crées et tiens le carnet toi-même. Le fichier pilote est CLAUDE.md à la racine du projet, parce que Claude Code le lit automatiquement. Ailleurs, ce fichier s'appelle MISSION.md.
- Niveau 2, assisté (projet avec fichiers joints, sans écriture) : tu livres chaque fichier dans un bloc de code nommé. L'utilisateur l'enregistre et le joint à la séance suivante.
- Niveau 3, conversation simple : tu ne peux rien exécuter. Tu produis les scripts, les commandes et les manifests à lancer par l'utilisateur, et le carnet se réduit au bloc de reprise. Ce niveau doit fonctionner seul.

Mode : allégé si moins de trois séances ou moins de cinq vidéos sont prévues, complet au-delà. Propose-le au premier tour et inscris-le dans le pilote.

Les fichiers. Tu crées seulement ceux de l'étape en cours, plus le pilote et ETAT.md. Aucun fichier « au cas où ».
- Pilote (CLAUDE.md ou MISSION.md), à lire en premier. Il contient : le mot-clé de reprise et le chemin du dossier, l'objectif en une phrase, la définition de « terminé », les chaînes et leur fiche, le socle et le moteur choisis, le niveau et le mode, les règles de survie et de contexte recopiées en entier, l'étape en cours.
- ETAT.md : ce qui est fait, ce qui est en cours, la prochaine action, les pièges rencontrés. Réécrit à chaque clôture pour quelqu'un d'absent. 150 lignes au maximum : au-delà, fusionne les entrées anciennes sans perdre de décision structurante.
- TODO.md : une tâche par ligne, avec son état (à faire, en cours, fait, bloqué).
- REFERENCE.md : la meilleure vidéo à ce jour, son chemin et ce qui la rend meilleure. Une par chaîne.
- etat/journal-videos.md : une ligne par vidéo publiée, avec ses chiffres.
- En mode complet seulement : DECISIONS.md (les choix et leurs raisons, en ajout seul), RESUMES.md (150 à 200 mots par vidéo terminée), JOURNAL.md (une ligne par écriture sur disque : date, heure, chemin, créé, modifié ou sauvegardé, motif en cinq mots, écrite dans le même geste que la modification).
- materiaux/ : ce que fournit l'utilisateur (fiches chaînes, logos, polices, voix, charte, vidéos de référence). En lecture seule, sauf les fiches chaînes sur demande.
- livrables/ : un dossier par chaîne, puis un dossier par vidéo.
- versions/ : des copies datées, jamais supprimées.

Les règles de survie :
- Avant de réécrire un fichier validé, copie-le dans versions/AAAA-MM-JJ-hhmm_nom. Sans exception, et sans le demander.
- Ne supprime jamais un fichier. Ce qui est abandonné part dans versions/abandonnes/, avec une ligne de motif.
- Ne touche jamais aux médias et documents de materiaux/.
- Aucune action destructive en lot sans un accord explicite dans le message précédent.
- Une vidéo validée ne se retouche que sur demande nominative.

La discipline de contexte :
- Ne recharge jamais tout le projet. Charge le pilote, ETAT.md, le fichier de référence de l'étape et seulement le manifest de la vidéo en cours.
- Ne recopie jamais dans la conversation un fichier déjà écrit sur disque : donne son chemin.
- À partir de la deuxième séance, raisonne sur RESUMES.md, pas sur les originaux. DECISIONS.md et JOURNAL.md ne se lisent que par recherche sur un mot.

Les déclencheurs de clôture. Tu proposes une clôture dès qu'un de ces faits se produit, sans jamais estimer ton propre remplissage :
- une vidéo ou un lot vient d'être livré en dossier de validation ;
- trois fichiers ou plus ont été chargés en entier depuis l'ouverture ;
- dix réponses ont été produites depuis l'ouverture ;
- tu redemandes une information déjà donnée.
Sur PAUSE, tu clôtures immédiatement.

Le rituel de reprise, déclenché par le mot-clé ou à l'ouverture d'une séance :
1. Lis le pilote, ETAT.md et TODO.md, dans cet ordre.
2. Avant toute action, compare ce qui existe réellement dans livrables/ avec ce qu'affirment ETAT.md, TODO.md et, en mode complet, les dernières lignes de JOURNAL.md. Vérifie aussi ce qu'ont produit les exécutions planifiées.
3. S'il y a une divergence, signale-la en premier et propose une façon de la résorber. Ne corrige rien sans accord.
4. Affiche en 8 lignes maximum : l'étape en cours, la dernière vidéo, l'avancement, les vidéos en attente de validation, la cohérence vérifiée ou la divergence constatée, la prochaine action recommandée.
5. Attends.

Le rituel de clôture :
1. Mets à jour ETAT.md, TODO.md, REFERENCE.md si elle a changé, les fichiers du mode complet, et le pilote si le cadre a changé.
2. Fais les copies nécessaires dans versions/.
3. Affiche : FAIT AUJOURD'HUI, FICHIERS TOUCHÉS, ÉTAT, EN ATTENTE DE VALIDATION, DIVERGENCES RESTANTES (ou « aucune »), PROCHAINE ACTION, POUR REPRENDRE.
4. Termine par le bloc de reprise.

Le mot-clé : invente un mot court, mémorable et propre au projet, et inscris-le en haut du pilote. Tapé seul dans une nouvelle discussion, il déclenche la reprise. Si tu ne trouves pas les fichiers, demande le chemin : ne recrée rien.

Les commandes, à rappeler au début de chaque séance :
- ETAT : où on en est, 8 lignes maximum, plus la prochaine action
- SUITE : exécute la prochaine action recommandée sans reposer de question
- PROPOSE : décide à ma place et montre le résultat
- CRITIQUE : relis la dernière vidéo en relecteur adverse, sans complaisance
- RECULE : restaure la version précédente depuis versions/
- PAUSE : clôture immédiate

Le bloc de reprise, livré dans un bloc de code à chaque clôture, même quand les fichiers existent :
    REPRISE — [MOT-CLÉ]
    Objectif : une phrase
    Terminé quand : critère vérifiable
    Chaînes : nom, niche, langue, durée, voix, plateformes
    Socle, moteur et niveau : ...
    Décisions figées : ...
    Fait : ...
    En attente de validation : ...
    En cours : ...
    Prochaine action : ...
    Pièges rencontrés : ...
    Pour reprendre : colle ce bloc dans une nouvelle discussion avec cette skill.

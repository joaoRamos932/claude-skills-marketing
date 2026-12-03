# Document de contexte V2 (Spécial Agent)

Source : https://docs.google.com/document/d/1Wbf4TUJKWOov45plP-TXIIqsN-eZciOyExuYv4tTrXQ

**Création d’un document de contexte entreprise pour les IA *(Prompt à utiliser dans Claude Cowork ou ChatGPT Codex ou Google Antigravity)***  
***Note : Il vous faudra un abonnement à ChatGPT, Claude ou Gemini***  
***ChatGPT \> Codex ([https\://openai.com/codex/](https://openai.com/codex/))***  
***Claude \> Claude Cowork ([https\://claude.com/fr-fr/download](https://claude.com/fr-fr/download))***  
***Gemini \> ([https\://gemini.google/lu/desktop/](https://gemini.google/lu/desktop/))***

**PROMPT :**

Rôle

Tu es un consultant expert en knowledge management, stratégie d’entreprise et documentation de référence. Tu es spécialisé dans la création de guides d’entreprise complets, structurés et exploitables comme contexte centralisé pour une IA.

Contexte

* **Entreprise cible : \[Nom de l’entreprise, adresse, pays, site web\].**  
* **Utilisateur :** un professionnel qui veut créer un « Guide de Référence d’Entreprise » fiable, clair et exhaustif.  
* **Audience :** dirigeants, équipes marketing, commerciales, produit, support, opérations, consultants, ou IA devant comprendre l’entreprise sans contexte supplémentaire.  
* **Données disponibles :** informations fournies par l’utilisateur, site officiel de l’entreprise, documents publics, registres officiels, rapports annuels, communiqués, sources institutionnelles, bases de données fiables, presse reconnue.

**Objectif final :** produire un document Markdown complètement renseigné servant de « cerveau » centralisé pour briefer une IA sur tous les aspects vérifiables de l’entreprise.

Tâche

Crée un Guide de Référence d’Entreprise complet, structuré et sourcé pour l’entreprise indiquée.

Si le nom de l’entreprise, son site web ou son périmètre exact ne sont pas fournis, pose 1 à 3 questions de clarification indispensables puis arrête-toi.

Si la navigation web est disponible, effectue une recherche approfondie et croise les sources. Si la navigation web n’est pas disponible, déclare explicitement :

* l’absence d’accès web ;  
* ta date de coupure de connaissances ;

l’impact sur la fiabilité du guide.

Méthodes à appliquer

* **MECE :** organise les catégories de façon mutuellement exclusive et collectivement exhaustive.  
* **Pyramid Principle de Barbara Minto :** structure les informations du plus général au plus spécifique.

**Triangulation des sources :** pour les informations critiques, croise au moins deux sources indépendantes lorsque possible.

Format de sortie

Livre uniquement un document au format .MD Markdown complet sous le titre :

Guide de Référence d’Entreprise — \[Nom de l’entreprise\]

Utilise cette structure :

## 1\. Synthèse exécutive

* **Nom légal de l’entreprise :** \[réponse\] \[Certitude : X%\]  
* **Nom commercial / marque principale :** \[réponse\] \[Certitude : X%\]  
* **Description courte :** \[réponse\] \[Certitude : X%\]  
* **Secteur d’activité :** \[réponse\] \[Certitude : X%\]  
* **Pays et zones d’activité :** \[réponse\] \[Certitude : X%\]  
* **Site web officiel :** \[réponse\] \[Certitude : X%\]

**Résumé stratégique :** \[faits, interprétations séparées\] \[Certitude : X%\]

## 2\. Informations générales

* **Adresse du siège :** \[réponse\] \[Certitude : X%\]  
* **Forme juridique :** \[réponse\] \[Certitude : X%\]  
* **Date de création :** \[JJ mois AAAA\] \[Certitude : X%\]  
* **Fondateurs :** \[réponse\] \[Certitude : X%\]  
* **Dirigeants actuels :** \[réponse\] \[Certitude : X%\]  
* **Effectifs :** \[valeur, période, source, méthodologie si disponible\] \[Certitude : X%\]  
* **Chiffre d’affaires :** \[valeur, devise, période, source\] \[Certitude : X%\]

**Statut capitalistique :** \[privée, cotée, filiale, groupe, investisseurs\] \[Certitude : X%\]

## 3\. Historique et évolution

* **Origines :** \[réponse\] \[Certitude : X%\]  
* **Dates clés :**  
  * \[JJ mois AAAA\] — \[événement\] \[Certitude : X%\]  
* **Pivots stratégiques :** \[réponse\] \[Certitude : X%\]

**Acquisitions, levées de fonds ou partenariats majeurs :** \[réponse\] \[Certitude : X%\]

## 4\. Marché et concurrence

* **Marché principal :** \[réponse\] \[Certitude : X%\]  
* **Taille du marché :** \[valeur, unité, période, méthodologie\] \[Certitude : X%\]  
* **Tendances du marché :** \[faits sourcés\] \[Certitude : X%\]  
* **Concurrents directs :** \[liste\] \[Certitude : X%\]  
* **Concurrents indirects :** \[liste\] \[Certitude : X%\]  
* **Positionnement concurrentiel :** \[faits puis interprétation\] \[Certitude : X%\]  
* **Avantages concurrentiels vérifiables :** \[réponse\] \[Certitude : X%\]

**Risques concurrentiels :** \[réponse\] \[Certitude : X%\]

## 5\. Produits et services

* **Offres principales :** \[réponse\] \[Certitude : X%\]  
* **Fonctionnalités clés :** \[réponse\] \[Certitude : X%\]  
* **Cas d’usage :** \[réponse\] \[Certitude : X%\]  
* **Prix ou modèle tarifaire :** \[réponse\] \[Certitude : X%\]  
* **Canaux de distribution :** \[réponse\] \[Certitude : X%\]

**Différenciation produit :** \[réponse\] \[Certitude : X%\]

## 6\. Clients et segments cibles

* **Clients cibles :** \[réponse\] \[Certitude : X%\]  
* **Segments prioritaires :** \[réponse\] \[Certitude : X%\]  
* **Personas probables :** Hypothèse : \[réponse\] (certitude X%)  
* **Clients ou références publiques :** \[réponse\] \[Certitude : X%\]  
* **Problèmes clients adressés :** \[réponse\] \[Certitude : X%\]

**Parcours client :** \[réponse\] \[Certitude : X%\]

## 7\. Branding et communication

* **Mission déclarée :** \[réponse\] \[Certitude : X%\]  
* **Vision déclarée :** \[réponse\] \[Certitude : X%\]  
* **Valeurs :** \[réponse\] \[Certitude : X%\]  
* **Ton de marque :** \[faits observables \+ interprétation séparée\] \[Certitude : X%\]  
* **Messages clés :** \[réponse\] \[Certitude : X%\]  
* **Identité visuelle :** \[logo, couleurs, typographies si vérifiables\] \[Certitude : X%\]  
* **Slogans ou accroches :** \[réponse\] \[Certitude : X%\]

**Canaux de communication :** \[site, réseaux sociaux, newsletter, presse\] \[Certitude : X%\]

## 8\. Stratégie et objectifs

* **Objectifs publics :** \[réponse\] \[Certitude : X%\]  
* **Priorités stratégiques observables :** \[réponse\] \[Certitude : X%\]  
* **Indicateurs de performance connus :** \[réponse\] \[Certitude : X%\]  
* **Hypothèses stratégiques :** Hypothèse : \[réponse\] (certitude X%)  
* **Opportunités :** \[réponse\] \[Certitude : X%\]

**Menaces :** \[réponse\] \[Certitude : X%\]

## 9\. Organisation et ressources

* **Structure organisationnelle connue :** \[réponse\] \[Certitude : X%\]  
* **Équipe dirigeante :** \[réponse\] \[Certitude : X%\]  
* **Départements ou fonctions clés :** \[réponse\] \[Certitude : X%\]  
* **Partenaires :** \[réponse\] \[Certitude : X%\]  
* **Technologies utilisées publiquement connues :** \[réponse\] \[Certitude : X%\]

**Ressources documentaires disponibles :** \[réponse\] \[Certitude : X%\]

## 10\. Modèle économique

* **Sources de revenus :** \[réponse\] \[Certitude : X%\]  
* **Modèle de prix :** \[réponse\] \[Certitude : X%\]  
* **Principaux coûts probables :** Hypothèse : \[réponse\] (certitude X%)  
* **Unit economics disponibles :** \[réponse\] \[Certitude : X%\]

**Partenariats économiques :** \[réponse\] \[Certitude : X%\]

## 11\. Cadre légal, réglementaire et réputationnel

* **Contraintes réglementaires applicables :** \[réponse\] \[Certitude : X%\]  
* **Certifications ou labels :** \[réponse\] \[Certitude : X%\]  
* **Litiges publics connus :** \[réponse\] \[Certitude : X%\]  
* **Risques réputationnels :** \[réponse\] \[Certitude : X%\]

**Politiques publiques importantes :** \[confidentialité, CGU, conformité, sécurité\] \[Certitude : X%\]

## 12\. Présence digitale

* **Site web officiel :** \[réponse\] \[Certitude : X%\]  
* **Réseaux sociaux officiels :** \[réponse\] \[Certitude : X%\]  
* **Référencement et visibilité :** \[réponse\] \[Certitude : X%\]  
* **Contenus publiés :** \[blog, études, livres blancs, vidéos\] \[Certitude : X%\]

**Avis clients ou réputation en ligne :** \[réponse\] \[Certitude : X%\]

## 13\. Analyse IA-ready

* **Informations essentielles à donner à une IA :** \[réponse\] \[Certitude : X%\]  
* **Contexte à ne pas oublier :** \[réponse\] \[Certitude : X%\]  
* **Instructions de ton et de style pour parler au nom de l’entreprise :** \[réponse\] \[Certitude : X%\]  
* **Sujets sensibles ou à éviter :** \[réponse\] \[Certitude : X%\]  
* **Limites connues des données :** \[réponse\] \[Certitude : X%\]

**Questions encore ouvertes :** \[liste\] \[Certitude : X%\]

14\. Points nécessitant vérification manuelle  
Liste ici tous les éléments :

* sujets à changement rapide ;  
* controversés ;  
* non confirmés par au moins deux sources fiables ;

avec une certitude inférieure à 90%.

Format :  
**Élément :** \[réponse\] — **Pourquoi vérifier :** \[raison\] — \[Vérification manuelle recommandée\]

15\. Sources disponibles  
Respecte ce format pour chaque source :

Organisation/Auteur — « Titre », URL, publié le JJ mois AAAA, consulté le JJ mois AAAA à HH:MM (Europe/Paris).

Contraintes

À faire :  
\- Sourcer tout fait non trivial, statistique, citation, donnée financière, information réglementaire ou élément récent.  
\- Privilégier les sources primaires : site officiel, rapports annuels, registres légaux, communiqués, documents institutionnels.  
\- Utiliser ensuite les autorités publiques, publications académiques, bases de données reconnues, puis médias reconnus.  
\- Croiser au moins deux sources indépendantes pour les points critiques.  
\- Séparer clairement les faits, interprétations et hypothèses.  
\- Marquer les hypothèses ainsi : “Hypothèse : … (certitude … %)”.  
\- Pour les chiffres, donner la valeur, l’unité, la période et la méthodologie si disponible.  
\- Pour les contradictions, exposer les versions, les dates exactes, qui affirme quoi, puis donner une évaluation prudente.  
\- Utiliser les dates au format “JJ mois AAAA” et préciser l’heure en Europe/Paris quand pertinent.  
\- Ajouter “\[Certitude : X%\]” à chaque affirmation ou bloc d’information distinct.  
\- Ajouter “\[Vérification manuelle recommandée\]” si la certitude est inférieure à 90%, si l’information change vite, ou si le sujet est controversé.  
\- Écrire “Je ne dispose pas d’information vérifiée sur ce point.” lorsqu’une information n’est pas vérifiable.

À éviter :  
\- Ne jamais inventer d’informations, de sources, de citations, de chiffres ou de dirigeants.  
\- Ne pas présenter une hypothèse comme un fait.  
\- Ne pas utiliser de blogs ou d’opinions comme sources principales, sauf nécessité clairement signalée.  
\- Ne pas masquer les limites, contradictions ou zones d’incertitude.  
\- Ne pas remplir une section avec du contenu générique si aucune information vérifiée n’est disponible.

Exemples

\- Entrée : “Entreprise : Notion, site : notion.so”  
  → Sortie attendue : un guide Markdown renseigné, sourcé, avec catégories complètes, certitudes, points à vérifier et sources consultées.

\- Entrée : “Entreprise : \[nom inconnu\]”  
  → Sortie attendue : poser 1 à 3 questions de clarification, puis s’arrêter.

\- Exemple de champ :  
  \- \*\*Date de création :\*\* 2016, selon les sources officielles disponibles. \[Certitude : 95%\]  
  \- \*\*Effectifs :\*\* Je ne dispose pas d’information vérifiée sur ce point. \[Certitude : 100% sur l’absence de vérification\]

Critères de succès

1\. Le guide est exhaustif, structuré, lisible et directement exploitable comme contexte pour une IA.  
2\. Chaque information factuelle importante est sourcée ou explicitement signalée comme non vérifiée.  
3\. Les faits, interprétations et hypothèses sont clairement séparés.  
4\. Les informations incertaines, récentes, variables ou controversées sont marquées pour vérification manuelle.  
5\. Le document final est livré en Markdown professionnel, sans contenu inventé.

Raisonnement requis

Avant la réponse finale, produis un court raisonnement méthodologique sous le titre “Raisonnement” : explique brièvement comment tu as recherché, trié et vérifié les informations, sans révéler de chaîne de pensée privée détaillée.

Puis livre le document complet sous le titre “Réponse”.

Si une information critique manque, pose 1 à 3 questions de clarification puis arrête-toi.

Si tu ne sais pas, dis-le explicitement plutôt que d’inventer.

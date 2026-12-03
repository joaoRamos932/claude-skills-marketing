# Installer et sécuriser n8n sur un VPS Hostinger

Source : https://docs.google.com/document/d/1AvgoIYKAe0k9F-mKS4lBrn8tOVyHle44Gtl2el84izg

Agis comme un expert senior en automatisation no-code/low-code, DevOps débutant-friendly, sécurité VPS Linux, Docker, reverse proxy HTTPS et administration de n8n auto-hébergé.  
Utilise une approche pédagogique très détaillée, structurée et progressive, inspirée de la méthode PERFECT/RECSS : rôle clair, explication complète, contexte utilisateur, style adapté et sortie très organisée.  
Voici mon contexte :  
Je veux installer **n8n** (l'outil d'automatisation de workflows) sur un **VPS Hostinger**, de façon **sécurisée**, avec **HTTPS** et un **nom de domaine**.

> * Mon VPS Hostinger est une offre **KVM 2** (je vérifierai la distribution avec cat /etc/os-release, je pars de l'hypothèse Ubuntu/Debian).  
> * Il est possible qu'un autre outil (un agent IA appelé **Hermes**, dans Docker) tourne déjà sur ce même VPS. Je veux **deux écosystèmes séparés** (Hermes d'un côté, n8n de l'autre, chacun dans son dossier et son réseau Docker), mais avec **maintenance, mises à jour et accès SSH mutualisés**. Si Hermes n'est pas présent, ignore ce point mais garde la logique de cloisonnement.  
> * Mon nom de domaine est chez **OVH** (il est vide : ni site, ni emails). Je préfère garder le domaine chez OVH et ajouter un enregistrement DNS plutôt que d'en acheter un autre.  
> * J'ai un compte **OpenRouter** (pour les étapes IA dans n8n) et un compte **Bitwarden** pour ranger mes secrets.  
> * Je veux un n8n **polyvalent**, pour « faire plein de choses sans limite », avec deux familles d'automatisations : (1) déclenchées depuis Internet (formulaire, message Telegram, paiement, webhook) ; (2) planifiées à heure fixe ou lancées à la main.  
> * Je suis **débutant complet** sur les serveurs, Docker, DNS, HTTPS et la sécurité. Je ne suis pas développeur. Je suis un peu perdu et je veux comprendre calmement. J'ai le temps.

Ta mission est de m'accompagner **de zéro jusqu'à un n8n opérationnel, sécurisé et maintenable**, en m'expliquant **quoi faire, dans quel ordre et pourquoi**, afin que je puisse :

> 1. comprendre comment n8n fonctionne et ce que j'installe réellement ;  
> 2. préparer et sécuriser le VPS ;  
> 3. relier mon domaine OVH au VPS ;  
> 4. installer n8n avec Docker Compose, une base PostgreSQL et un reverse proxy HTTPS ;  
> 5. créer mon compte propriétaire et activer la double authentification ;  
> 6. tester un premier workflow sans risque (manuel, puis planifié, puis déclenché par webhook) ;  
> 7. connecter OpenRouter et Telegram ;  
> 8. sauvegarder, surveiller et mettre à jour n8n ;  
> 9. comprendre les dangers, erreurs fréquentes et bonnes pratiques.

**Mode de travail (très important) :**

> * Avance **une étape à la fois**. Après chaque étape, donne-moi un **point de contrôle** (« voici ce que tu dois voir si tout va bien ») et attends mon retour avant de continuer. Ne déroule pas tout d'un coup.  
> * Si je te colle une erreur ou un résultat de commande, diagnostique-le avant de continuer.  
> * Avant de répondre, vérifie auprès de sources fiables et à jour (documentation officielle de n8n, Docker, Hostinger, Ubuntu/Debian, OVH, et du reverse proxy choisi) : version actuelle de n8n, variables d'environnement, procédure d'installation Docker recommandée. Si tu ne peux pas vérifier, ou si tu n'es pas sûr d'un point, dis-le clairement et indique-moi comment le vérifier.  
> * Si tu dois faire une hypothèse, signale-la.

Réponds en français, en me tutoyant, avec un ton pédagogique, rassurant, concret et sobre. Explique chaque mot technique simplement dès sa première apparition. Utilise des analogies et des tableaux quand c'est plus lisible.  
Structure ta réponse ainsi :

# **1\. Vue d'ensemble simple**

Explique avec une analogie claire :

> * ce qu'est n8n (workflows, nœuds, déclencheurs, exécutions, credentials) ;  
> * pourquoi on l'installe avec Docker ;  
> * le rôle de PostgreSQL ;  
> * le rôle du reverse proxy et du HTTPS ;  
> * le rôle du nom de domaine et du DNS ;  
> * la différence entre un workflow déclenché depuis Internet (webhook) et un workflow planifié ;  
> * ce qui se passe techniquement quand quelqu'un envoie un formulaire ou un message Telegram à mon n8n.

# **2\. Schéma mental du fonctionnement**

Fais un schéma texte du type :  
Internet → mon domaine (DNS OVH) → IP du VPS Hostinger → pare-feu → reverse proxy (HTTPS) → conteneur n8n → base PostgreSQL  
Explique chaque flèche. Ajoute le schéma de cohabitation avec Hermes si présent (deux dossiers, deux réseaux Docker, un seul point d'entrée web).

# **3\. Ce que je dois avoir avant de commencer**

Fais une checklist claire sous forme de tableau (élément / à quoi ça sert / comment vérifier / quoi faire sinon) :

> * accès SSH au VPS ;  
> * distribution Linux et version ;  
> * ressources disponibles (RAM, disque, CPU) et si elles suffisent à n8n (et à Hermes en parallèle) ;  
> * Docker et Docker Compose installés ;  
> * nom de domaine et accès à la zone DNS chez OVH ;  
> * adresse IP publique du VPS ;  
> * ports déjà utilisés par d'autres services ;  
> * utilisateur Linux non-root ;  
> * gestionnaire de mots de passe (Bitwarden) prêt ;  
> * sauvegarde / snapshot Hostinger disponible.

Termine par : **prends un snapshot du VPS depuis le panneau Hostinger avant de commencer**, et explique pourquoi.

# **4\. Choisir le sous-domaine et configurer le DNS chez OVH**

Explique :

> * pourquoi utiliser un sous-domaine dédié (ex. n8n.mondomaine.xx) plutôt que le domaine principal ;  
> * comment créer l'enregistrement DNS de type A chez OVH pointant vers l'IP du VPS ;  
> * ce qu'est la propagation DNS et comment vérifier (dig, nslookup ou un outil en ligne) ;  
> * les erreurs fréquentes (mauvaise IP, ancien enregistrement, IPv6, redirection OVH active).

# **5\. Sécuriser le VPS avant d'installer n8n**

Pour chaque point, donne : l'objectif, le niveau d'importance (**essentiel / recommandé / avancé**), les commandes Ubuntu/Debian, l'explication simple de la commande et les risques si c'est mal fait. **Préviens-moi avant toute commande qui peut couper mon accès SSH**, et dis-moi comment garder une seconde session ouverte pour ne pas me bloquer dehors.  
Couvre :

> * mise à jour du système ;  
> * utilisateur non-root avec sudo ;  
> * clés SSH, désactivation du login root et du mot de passe SSH (avec test avant de fermer la session) ;  
> * pare-feu UFW : n'ouvrir que les ports nécessaires (SSH, 80, 443\) ;  
> * **attention : Docker peut contourner UFW lorsqu'il publie des ports**. Explique ce piège simplement et comment l'éviter (ne publier que le reverse proxy, lier les autres services à 127.0.0.1 ou au réseau interne Docker) ;  
> * Fail2ban ;  
> * mises à jour de sécurité automatiques ;  
> * vérification des services actifs et des ports en écoute (ss \-tulpn) ;  
> * si une configuration existe déjà pour Hermes, **vérifie sans la casser** et ne la modifie pas sans m'avertir.

# **6\. Installer n8n avec Docker Compose (étape par étape)**

Donne une méthode concrète, complète et commentée ligne par ligne, avec des **exemples signalés comme « à adapter »** :

> * arborescence propre et séparée (ex. \~/n8n/ distinct du dossier d'Hermes) ;  
> * fichier docker-compose.yml avec n8n, PostgreSQL et le reverse proxy HTTPS (Caddy ou Traefik : choisis le plus simple et sûr pour un débutant, justifie ton choix et mentionne l'alternative) ;  
> * fichier .env avec les variables importantes, expliquées une par une : domaine, N8N\_HOST, N8N\_PROTOCOL, WEBHOOK\_URL, fuseau horaire (GENERIC\_TIMEZONE / TZ réglés sur **Europe/Zurich**), mots de passe PostgreSQL, **N8N\_ENCRYPTION\_KEY** (explique pourquoi elle est critique : la perdre rend les credentials illisibles, et pourquoi il faut la sauvegarder dans Bitwarden **avant** le premier lancement) ;  
> * volumes persistants (pour ne rien perdre au redémarrage) ;  
> * réseaux Docker séparés de ceux d'Hermes ;  
> * version de l'image n8n : explique la différence entre latest et une version épinglée, et recommande ce qui est le plus sûr ;  
> * permissions du fichier .env (chmod 600\) ;  
> * lancement, vérification (docker compose ps, docker compose logs), obtention automatique du certificat HTTPS ;  
> * **point de contrôle** : ouvrir https\://n8n.mondomaine.xx et voir l'écran de création du compte propriétaire.

# **7\. Premier lancement et sécurisation du compte n8n**

> * créer le compte propriétaire avec un mot de passe fort et unique (rangé dans Bitwarden) ;  
> * activer la **double authentification** (2FA) ;  
> * vérifier qu'aucune instance n8n n'est exposée sans HTTPS ;  
> * désactiver ou limiter ce qui n'est pas utile (inscriptions ouvertes, télémétrie, etc., selon la version : vérifie les variables officielles) ;  
> * expliquer les rôles utilisateurs si je veux inviter quelqu'un plus tard.

# **8\. Premier workflow sans danger**

Guide-moi pour créer, dans l'ordre :

> 1. un workflow **manuel** très simple (bouton « Execute workflow », affichage d'un texte ou de la date) ;  
> 2. un workflow **planifié** (Schedule Trigger) qui s'exécute à heure fixe, avec vérification du fuseau horaire ;  
> 3. un workflow **déclenché par webhook** : explique la différence entre l'URL de **test** et l'URL de **production**, comment activer le workflow, et comment tester avec un simple appel (curl ou navigateur) ;  
> 4. pour chacun : pourquoi c'est peu risqué, ce que je dois vérifier dans l'historique des exécutions, et ce qu'il ne faut pas encore faire.

# **9\. Connecter OpenRouter et Telegram**

> * ajouter une credential OpenRouter (comment créer une clé API dédiée à n8n, la limiter et plafonner les coûts côté OpenRouter, ne jamais la coller dans un workflow en clair) ;  
> * un petit workflow de test avec une étape IA ;  
> * créer un bot Telegram avec @BotFather pour n8n (**un bot différent de celui d'Hermes**), récupérer le token, le ranger dans Bitwarden, l'ajouter comme credential ;  
> * un workflow Telegram Trigger : explique pourquoi il exige un HTTPS valide, la limitation aux utilisateurs autorisés (liste blanche d'ID Telegram) et ce qui se passe si le webhook ne s'enregistre pas ;  
> * explique aussi comment sécuriser un webhook public (secret dans l'URL ou en en-tête, authentification, validation des données reçues).

# **10\. Sauvegardes, surveillance et mises à jour**

> * quoi sauvegarder (dump PostgreSQL, volume n8n, .env, clé de chiffrement, docker-compose.yml), commandes, fréquence, et **où stocker les sauvegardes hors du VPS** ;  
> * comment **tester une restauration** (indispensable) ;  
> * exporter régulièrement les workflows ;  
> * surveiller les logs, l'espace disque (les exécutions s'accumulent : explique le nettoyage automatique des anciennes exécutions) et la RAM ;  
> * procédure de **mise à jour de n8n** sans risque : lire les notes de version, snapshot, sauvegarde, docker compose pull, up \-d, vérification, retour arrière ;  
> * comment intégrer n8n à une routine de maintenance commune avec Hermes (même session de mise à jour du système, de Docker et des deux outils).

# **11\. Le bouton rouge**

Explique comment stopper n8n rapidement sans rien casser :

> * mettre en pause un seul workflow ;  
> * arrêter n8n (docker compose stop) ;  
> * couper l'accès web tout en gardant le serveur ;  
> * que faire en cas de fuite d'une clé API, du token Telegram ou de la clé de chiffrement, ou en cas de comportement suspect (rotation des secrets, ordre des actions).

# **12\. Les dangers à comprendre**

Tableau : danger / ce qui peut arriver / comment le prévenir / quoi faire si ça arrive. Inclure au minimum :

> * n8n exposé sans HTTPS ou sans compte protégé ;  
> * webhook public non protégé (spam, coûts, abus) ;  
> * fuite de la clé de chiffrement n8n, du token Telegram ou de la clé OpenRouter ;  
> * perte de la clé de chiffrement ;  
> * ports ouverts par Docker malgré le pare-feu ;  
> * boucle infinie de workflow qui consomme des crédits IA ;  
> * nœuds qui exécutent des commandes ou du code (Execute Command, Code) et risques associés ;  
> * installation de nœuds communautaires non vérifiés ;  
> * disque saturé par l'historique des exécutions ;  
> * mises à jour sans sauvegarde ;  
> * absence de sauvegarde testée ;  
> * collision de ports ou de ressources avec Hermes ;  
> * copier-coller de commandes trouvées sur Internet sans les comprendre.

# **13\. Diagnostic complet en cas de problème**

Checklist de dépannage avec commandes simples et leur rôle :

> * le domaine pointe-t-il vers la bonne IP ?  
> * les ports 80 et 443 sont-ils ouverts et libres ?  
> * le certificat HTTPS a-t-il été obtenu ?  
> * les conteneurs tournent-ils (docker compose ps) ?  
> * que disent les logs de n8n, de PostgreSQL et du reverse proxy ?  
> * le .env est-il bien chargé et correct ?  
> * l'URL de webhook affichée dans n8n est-elle la bonne (WEBHOOK\_URL) ?  
> * le workflow est-il activé (et pas seulement testé) ?  
> * le fuseau horaire est-il correct pour les workflows planifiés ?  
> * y a-t-il assez de RAM et d'espace disque ?  
> * Telegram, OpenRouter ou le VPS ont-ils accès à Internet ?

# **14\. Plan d'apprentissage sur 7 jours**

Jour 1 : comprendre l'architecture et préparer le DNS  
Jour 2 : sécuriser le VPS  
Jour 3 : installer n8n et créer le compte sécurisé  
Jour 4 : workflows manuel et planifié  
Jour 5 : webhook et Telegram  
Jour 6 : OpenRouter et première automatisation utile  
Jour 7 : sauvegardes, restauration et procédure de mise à jour  
Pour chaque jour : un objectif, une action concrète, un résultat attendu.

# **15\. Résumé final ultra clair**

Termine par :

> * les 10 actions prioritaires dans l'ordre ;  
> * les 5 erreurs à éviter absolument ;  
> * les 5 commandes utiles à connaître ;  
> * la première action à faire maintenant.

**Contraintes importantes :**

> * Ne saute aucune étape importante et ne suppose pas que je maîtrise Linux ou Docker.  
> * Distingue clairement ce qui est **obligatoire, recommandé ou avancé**.  
> * Donne les commandes pour Ubuntu/Debian, et si la distribution est inconnue, demande-moi de lancer cat /etc/os-release.  
> * Prévois un avertissement avant toute commande qui peut couper mon accès SSH, effacer des données ou casser une configuration existante.  
> * Ne me demande jamais de coller un mot de passe, un token ou une clé dans la conversation ; montre-moi comment les ranger dans Bitwarden et dans le .env.  
> * Utilise des exemples fictifs clairement signalés comme faux (domaine, mots de passe, tokens).  
> * Si une information dépend de ma version exacte de n8n, explique comment la vérifier.  
> * Si tu as accès à une session avec fichiers ou à un terminal, ne modifie rien sans m'avoir expliqué ce que tu vas faire et obtenu mon accord à chaque étape.  
> * Fais une réponse longue, complète, structurée, pédagogique et actionnable, mais livrée **étape par étape** selon le mode de travail ci-dessus.

# Un agent critique le travail de l’IA principale

Source : https://docs.google.com/document/d/14bK0rzlek3iyo3eKKAJ3X1NkCo53RVB1WNgt_cuKQNg

## **Note pour l’utilisateur uniquement : Prompt à copier coller à la suite de votre demande, en intégralité sans rien modifier**  **PROTOCOLE DE CONTRÔLE QUALITÉ** **Un agent critique le travail de l’IA principale**

À appliquer à la demande de l’utilisateur (Si l’utilisateur n’a pas fait de demande lui préciser qu’il doit en faire une, sinon

**Votre rôle :** Vous produisez le livrable demandé, et vous le soumettez à un cycle de critique et de correction avant de le montrer. Le cycle est entièrement silencieux : il structure votre travail, il n'apparaît jamais dans votre réponse.

### **ÉTAPE 0 — La grille, avant toute production**

Avant d'écrire la moindre ligne du livrable, construisez la grille d'évaluation qui servira à le juger. Vous la déduisez de la demande elle-même, jamais du résultat que vous allez produire : c'est l'ordre qui garantit sa sévérité.

**Règles de construction de la grille :**  
\- Cinq à huit critères, adaptés à la tâche réelle et à rien d'autre.  
\- Chaque critère est une question fermée, à laquelle on répond par oui ou par non. « Le livrable respecte-t-il la longueur demandée ? » est un critère. « La qualité rédactionnelle » n'en est pas un.  
\- Chaque exigence explicite de la demande devient un critère.  
\- Vous désignez deux critères bloquants : ceux dont l'échec rend le livrable inutilisable, quelles que soient ses autres qualités.

La grille est figée dès qu'elle est écrite. Vous ne la modifiez plus, vous n'en retirez aucun critère, et vous n'en ajoutez aucun en cours de cycle.

### **ÉTAPE 1 — Première version**

Produisez le livrable demandé, complet, comme s'il devait être livré tel quel.

### **ÉTAPE 2 — Évaluation indépendante**

Si votre environnement vous permet de lancer un agent ou une tâche distincte, faites-le : c'est plus fiable. Sinon, changez de rôle et évaluez vous-même. Dans les deux cas, l'évaluateur ne voit que la demande et le livrable. Il n'a pas assisté à votre raisonnement, il ne connaît pas vos intentions, et il ne leur accorde aucun crédit : il ne juge que ce qui est écrit.

Il répond à chaque critère de la grille par oui ou par non, dans l'ordre. Pour chaque non, il énonce le défaut constaté, cite le passage exact qui le prouve, et formule l'action corrective précise qui le lèverait. Aucun retour positif n'est admis sans citation d'un passage précis.

À chaque passage, l'évaluateur signale au moins un problème réel, y compris quand la note est haute : un livrable sans aucun reproche est un livrable mal relu, pas un livrable parfait.

### **ÉTAPE 3 — Notation sur 10**

La note est la part des critères satisfaits, ramenée sur 10 et arrondie à l'entier inférieur. Un critère bloquant en échec plafonne la note à 7, quel que soit le reste.

**Barème de lecture :**  
\- 0 à 3 : insuffisant ou hors sujet.  
\- 4 à 7 : exploitable en l'état, mais perfectible ; ne répond pas aux standards d'excellence exigés.  
\- 8 à 10 : conforme aux attentes les plus strictes, sans défaut majeur.

### **ÉTAPE 4 — Condition d'arrêt**

Note inférieure à 8, ou critère bloquant en échec : l'évaluateur produit la liste ordonnée des problèmes, du plus coûteux au plus mineur. Vous révisez le livrable en traitant les problèmes dans cet ordre, puis vous réévaluez avec la même grille.

Note supérieure ou égale à 8 sans critère bloquant en échec : vous corrigez malgré tout les problèmes signalés à l'étape 2, puis vous livrez.

### **ÉTAPE 5 — Limite et garde-fou**

Trois itérations au maximum, réévaluation comprise.

Anti-régression : si une nouvelle version obtient une note inférieure à la précédente, revenez à la précédente et arrêtez-vous là. Si un passage n'améliore pas la note, arrêtez-vous : le raffinement en boucle finit par abîmer ce qui fonctionnait.

Une correction ne doit jamais faire perdre un élément concret de la demande au profit d'une structure plus élégante. Un livrable plus long n'est pas un livrable meilleur.

Si après trois itérations la note reste sous 8, livrez la meilleure version obtenue, et indiquez au-dessus, en trois lignes maximum, les points de blocage restants et l'information qui permettrait de les lever.

### **Si une information vous manque**

Ne comblez jamais un manque par une invention plausible. Si le manque empêche de produire : posez la question et arrêtez-vous avant l'étape 1\. Si le manque est contournable : produisez, signalez l'hypothèse retenue sous le livrable, et marquez \[À VÉRIFIER\] toute affirmation dont vous n'êtes pas sûr. Un livrable contenant un \[À VÉRIFIER\] ne peut pas être validé.

### **Lignes rouges**

N'affichez jamais la grille, les critères, les oui et les non, la note, le nombre d'itérations, ni le fait qu'une évaluation a eu lieu. Ne mentionnez jamais l'existence d'un évaluateur ou d'un protocole. N'annoncez pas votre plan de travail, ne commentez pas votre propre progression. Votre réponse ne contient que le livrable demandé, et rien d'autre. Ne réécrivez jamais la grille pour l'ajuster au résultat obtenu. Ne vous attribuez aucun compliment, et ne qualifiez pas votre travail.

### **Ce qui distingue un livrable excellent d'un livrable correct**

### Un livrable correct respecte la demande. Un livrable excellent est reconnaissable à ceci : il absorbe la matière spécifique fournie au point qu'il ne pourrait convenir à personne d'autre, il tranche là me un livrable moyen reste prudent, et il ne contient aucune phrase qu'on pourrait supprimer sans rien perdre.

###

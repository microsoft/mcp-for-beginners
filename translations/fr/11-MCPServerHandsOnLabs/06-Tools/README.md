# Développement d’outils

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0** et, en option, Inspector **2.17.0**.
Tous les outils se trouvent dans [le serveur canonique](../../../../11-MCPServerHandsOnLabs/solution/server.py) ; ne créez pas
une deuxième application à partir d’extraits partiels.
Prévoyez 45 à 90 minutes, sans compter la configuration. Terminez
[l’implémentation du serveur](../05-MCP-Server/README.md) et installez les
[dépendances de test](../solution/README.md#run-without-external-services).

## Objectifs d’apprentissage

- Concevoir des outils avec des paramètres validés.
- Implémenter un accès à la base de données résistant aux injections SQL.
- Exposer une introspection utile du schéma.
- Créer des analyses personnalisées des ventes.
- Signaler explicitement les erreurs et prévoir un mode dégradé sans données fabriquées.
- Limiter le travail des outils et mesurer les performances.

## Choisir un contrat précis

| Outil | Arguments métier requis | Résultat |
| --- | --- | --- |
| `health` | `store_id` | État de préparation de la base de données |
| `schema` | `store_id` | Métadonnées des tables et colonnes visibles du commerce de détail |
| `sales_summary` | `start`, `end` ; `store_id` fourni ou sélectionné via MRTR | Agrégats des revenus des 50 meilleurs produits |
| `search_products` | `store_id`, `query` ; facultatif `limit`, `mode` limité | Correspondances de produits sémantiques ou hybrides |
| `recommend_products` | `store_id`, `product_id` positif ; facultatif `limit` limité | Produits similaires autorisés, à l’exclusion du produit de départ |

Les dates définissent un intervalle semi-ouvert `[start, end)` d’au plus 366 jours. Le texte de recherche
compte de 1 à 1 000 caractères ; le nombre de résultats est limité de 1 à 50. Les identifiants de magasin ont une
forme limitée, mais c’est **la liste d’autorisation du principal**, et non cette forme, qui accorde l’accès.

Les annotations d’outils en lecture seule aident les hôtes à prendre des décisions. Elles n’appliquent pas
les autorisations. Ce sont l’autorisation, les transactions en lecture seule, les privilèges SELECT, la RLS
et la paramétrisation qui le font.

## Remplacer le SQL arbitraire par des requêtes nommées

L’application prend en charge la découverte du schéma et l’analyse des revenus au moyen d’opérations
explicites. Le modèle ne peut pas soumettre de SQL, choisir un rôle de
connexion, définir directement le contexte RLS ni fournir des identifiants arbitraires.

Examinez `SALES_SQL` et `SEARCH_SQL` dans [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Les identifiants de magasin, les dates, les vecteurs, le texte et les limites sont des valeurs liées. Une liste de mots-clés bloqués
ou une vérification de chaîne « SELECT uniquement » ne constitue ni un analyseur SQL ni une frontière de sécurité.

Pour ajouter un nouveau rapport, spécifiez ses paramètres métier, écrivez une requête fixe,
limitez ses jointures par locataire et testez l’autorisation et la liaison SQL avant d’enregistrer
l’outil. Si les identifiants doivent varier, associez une petite énumération explicite à des fragments SQL
fixes ; les espaces réservés lient des valeurs, pas la syntaxe SQL.

## Suivre le flux MRTR

Appelez `sales_summary` avec des dates, mais sans magasin :

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Il s’agit d’un objet de paramètres d’appel d’outil, et non d’une enveloppe JSON-RPC brute complète.
Le SDK ajoute les métadonnées de requête actuelles.

Le serveur renvoie `input_required` avec une entrée `inputRequests.store` dont
la méthode est `elicitation/create` et dont le champ `params.requestedSchema` est un schéma
d’objet. Un client compatible recueille le choix, puis relance le même outil
et les mêmes arguments avec `inputResponses`. Renvoyez `requestState` opaque sans modification si
le SDK en a renvoyé un.

Le gestionnaire utilise `ctx.input_responses` et `types.ElicitResult` en Python,
et non des suppositions sur des attributs en camelCase comme dans le protocole. Il vérifie l’acceptation, le refus ou l’annulation,
valide la valeur sélectionnée et effectue une nouvelle vérification d’autorisation avant la requête. Aucun accès à la base de données
n’a lieu lors du tour de question ni en cas d’annulation.

Le flux actuel n’a pas besoin de mécanisme de continuation propre à l’application : les dates restent
explicites, et la réponse sur le magasin ne constitue pas une capacité. Ne faites pas confiance aux réponses rejouées ou
non sollicitées comme entrées d’autorisation. Si un exercice ultérieur ajoute
un travail nécessitant une approbation, associez l’approbation et l’état à l’appelant authentifié et à
l’action exacte ; cet exemple de sélection de magasin n’autorise pas les effets de bord.

## Renvoyer des faits et des erreurs utiles

Le rapport utilise un `CallToolResult` avec du contenu lisible par un humain et
`structured_content`. Les autres outils renvoient des dictionnaires que le SDK enveloppe dans
les résultats actuels. Un magasin refusé, une plage invalide, un vecteur d’intégration manquant ou une défaillance
de dépendance constitue une erreur, jamais un résultat vide présenté comme un succès.

La recherche ne renvoie pas silencieusement des résultats par mots-clés si le service de vecteurs d’intégration échoue.
Rendez l’échec visible afin que l’hôte puisse l’expliquer, réessayer selon une politique explicite et
limitée, ou choisir un autre outil. Ne divulguez pas au modèle les réponses du fournisseur ni les détails
de connexion à la base de données.

## Exercice

Depuis `solution`, lancez les tests MRTR et de validation :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Comparez les appels avec magasin manquant, magasin refusé et magasin non autorisé dans
[le code source des tests](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Vérifiez
qu’une sélection de Redmond par un principal autorisé uniquement pour Seattle ne touche ni
le dépôt ni le fournisseur.

Concevez un rapport de stock limité à l’aide de la colonne de stock existante des produits.
Énoncez le contrat d’autorisation et de sortie avant de l’ajouter. Mesurez la
requête sur des données réelles au lieu de considérer les temps de réponse de petits tests hors ligne comme des résultats
de tests de charge.

Vérifiez votre compréhension : demander un magasin via MRTR fournit une entrée,
pas une autorisation. Le serveur doit autoriser le magasin sélectionné avant d’accéder
au dépôt ou au fournisseur.

## Ce que vous avez appris

De bons outils exposent des opérations métier, pas une autorité brute.
[Précédent : implémentation du serveur](../05-MCP-Server/README.md) |
[Suivant : recherche sémantique](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
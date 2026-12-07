# Preuves de migration du module 02

Observé le **3 décembre 2026 (UTC)**. Ce rapport couvre les leçons
du module 02 en anglais et `samples/cimd-dcr-auth`, pas l'ensemble du programme.
La migration s'appuie sur la mise à jour distincte des dépendances dans
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Elle ne fusionne pas cette pull request, ne la modifie pas et ne la remplace pas.

## Cible et provenance

- Protocole : [MCP `2026-07-28`][spec], la dernière révision stable officielle
  observée à la date de validation.
- Environnement d'exécution : Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript officiel : serveur/client/core **2.4.0**, adaptateur Node
  **2.1.2**, adaptateur Express **2.0.2**.
- Inspector : **2.17.0**, compilé à partir du code source de la version officielle au commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Le `--version` du CLI compilé renvoie `2.17.0`.

L'exemple suit les déclarations du SDK vérifiées et les sources amont suivantes :

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fabrique de serveur moderne][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([enregistrement des primitives et défis de portée][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orchestration OAuth et liaison de l'émetteur][oauth]).

Il s'agit de références aux sources, et non d'affirmations selon lesquelles l'exemple du cours serait copié
d'un exemple amont. Les tests du cours sont du code d'intégration original.

## Résultats des commandes natives

Exécution depuis `02-Security/samples/cimd-dcr-auth` avec l'environnement d'exécution ci-dessus :

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Vérification | Résultat observé |
| --- | --- |
| Installation propre à partir du fichier de verrouillage | Réussie |
| Compilation TypeScript stricte | Réussie |
| Tests natifs | 21 réussis, y compris les 12 tests originaux |
| Intégration réelle avec le CLI Inspector | 1 réussite : lister les outils, appeler les deux outils |
| Audit npm natif antérieur | Code de sortie 0 ; aucun résultat détecté |
| Actualisation finale de l'audit | NON VÉRIFIÉ : HTTP 429 ; échec TLS direct du registre |

`test:inspector` nécessite que `INSPECTOR_CLI` désigne le point d'entrée du CLI
2.17.0 installé ou compilé depuis les sources. Il exécute ce fichier avec le même exécutable Node
que le lanceur de tests. Il n'installe pas Inspector globalement et
n'utilise pas les identifiants OAuth enregistrés d'une personne.

L'artefact npm d'Inspector n'a pas été validé : le registre configuré
n'a pas fourni l'artefact 2.17.0 pendant la préparation de l'audit. La réussite
de l'exécution ici constitue une preuve de la **compilation depuis les sources** officielle, et non la preuve
que `npx` résout cette version dans tous les registres.

L'actualisation finale des avis de sécurité auprès du registre configuré a renvoyé HTTP
`429 Too Many Requests`. Une requête distincte à `registry.npmjs.org` a échoué
lors de la négociation TLS ; la vérification TLS n'a pas été désactivée. Un audit antérieur réussi
n'a détecté aucun résultat, mais aucune de ces deux actualisations ayant échoué ne constitue un audit vierge.

## Ce que les tests couvrent

Le serveur de ressources utilise la même fabrique d'application et le même vérificateur JWT dans
les tests et au démarrage normal. L'authentification de production n'est jamais contournée.
L'émetteur isolé existe uniquement sous `test/` et génère de nouvelles clés de signature
pour chaque fixture.

- Véritables opérations HTTP `server/discover`, `tools/list` et les deux `tools/call` ;
  métadonnées de requête modernes et en-têtes répliqués.
- `resultType: "complete"`, indications de cache privées pour la découverte et les listes, version
  non prise en charge `-32022`, rejet de l'initialisation héritée et `405` pour
  les opérations GET/DELETE de type session.
- Vérification JWT, autorisation manquante ou mal formée, expiration, émetteur,
  audience, identité du client, portées, comportement de Host et Origin.
- `403 insufficient_scope` avec un défi de portée détectable avant l'exécution de
  `greet` ; `registration-info` reste disponible pour les appelants vérifiés.
- Échange de code d'autorisation S256 du SDK officiel avec des indicateurs de ressource.
  L'émetteur de test lie le code à son défi, son client, son URI de redirection
  et sa ressource, puis émet un véritable JWT accepté par le serveur de ressources.
- Vérifications de l'émetteur RFC 9207 avant l'échange, comparaison exacte de l'émetteur et
  enregistrement indexé par émetteur lors de la sélection d'un autre serveur d'autorisation.
- Compatibilité des requêtes/réponses DCR, forme de l'identifiant/document CIMD et
  conservation des défaillances du service sous forme d'erreurs, plutôt qu'en tant que
  réussite d'authentification ou solution de repli pour jeton utilisateur invalide.

Cet exemple ne publie aucune ressource, invite, abonnement, poignée d'état d'application ni interaction MRTR.
Leurs exigences de sécurité sont expliquées dans les leçons et ne sont pas présentées comme une couverture de test implémentée.


## Limites de la documentation et de la couverture

Les six leçons de sécurité en anglais et le README de l'exemple indiquent la révision cible
et les sources actuelles sur l'autorisation et la sécurité. Les corrections des liens de référence fournis
sont incluses. Les traductions et les images traduites restent inchangées ;
le flux de traduction doit les régénérer à partir de ces sources anglaises.

Sources de traduction, relatives à `02-Security/` :

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

La vérification Markdown standard et ciblée **échoue toujours** à cause de problèmes de mise en forme préexistants :
659 signalements, contre 666 pour la base de référence de sécurité inchangée, dans les
sept documents d'origine. Une comparaison distincte excluant la longueur des lignes
relève 272 signalements contre 278. La migration ne prétend pas obtenir une vérification sans erreur
et ne désactive pas les règles de vérification à l'échelle du dépôt.

L'audit ciblé des liens Markdown a validé les 37 liens vers des fichiers locaux et vérifié
les nouvelles ancres du modèle de requête. Sur 77 URL externes distinctes, 75 ont répondu
avec succès. La page ISO 27001 a renvoyé HTTP 403 et l'article Microsoft
Tech Community sur la gestion des API auquel le lien renvoie a renvoyé HTTP 400 ; les deux sont
**non vérifiés**, et non confirmés comme cassés ou tacitement comptés comme réussis.
Les liens HTML bruts, les URL dans les blocs de code et les ancres sans rapport n'ont pas
été inclus dans cette vérification.

Les tests OAuth simulent le consentement et les redirections avec un émetteur en boucle locale.
Il ne s'agit pas d'un test réel avec un fournisseur d'identité et un navigateur. L'hébergement et la récupération CIMD
sur HTTPS public, le consentement réel de l'utilisateur, les paramètres du tableau de bord du fournisseur,
la politique de jetons d'actualisation, le déploiement dans le cloud et l'application
des règles SSRF/de sortie réseau en production restent **non vérifiés**. Utilisez un fournisseur d'autorisation maintenu
et appliquez les [directives actuelles sur l'autorisation][auth] et les [conseils de sécurité][security]
avant le déploiement.

L'audit des dépendances est le résultat ponctuel d'un gestionnaire de paquets, et non une
attestation de sécurité, une résolution des alertes GitHub ou un audit du comportement de chaque
outil. Les enregistrements bruts des alertes et les données d'audit privées ne sont pas inclus
dans ce rapport public.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
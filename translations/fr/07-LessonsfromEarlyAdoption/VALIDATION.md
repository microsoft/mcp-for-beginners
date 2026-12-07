# Preuves de validation du module 07

**Vérifié le :** 2026-12-03. **Portée :** source anglaise et nouvel échantillon Python local
sous `07-LessonsfromEarlyAdoption` uniquement. Ce rapport ne certifie pas
les autres modules, les copies traduites, les serveurs externes ou les déploiements en production.

## Résultat

Le serveur et le client Python de remplacement fonctionnent avec le package officiel
`mcp==2.3.0`. **Neuf tests d’intégration ont réussi** après la restauration des
dépendances directes épinglées dans un environnement vierge. Ils exercent de véritables
sous-processus stdio et des requêtes modernes brutes, et non un SDK simulé.

Les trois scénarios métier sont illustratifs. Les résultats client précédemment
avancés et les garanties de conformité n’étaient étayés par aucune preuve dans les
articles et ont été supprimés. Les résultats réels pour les clients restent **NON VÉRIFIÉS**.

## Preuves à l’appui des constats et des remplacements

Les liens vers les sources originales ci-dessous sont épinglés sur la référence examinée,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, et non sur une branche susceptible d’évoluer.

| Constat | Preuves de la source originale | Résolution et preuves |
| --- | --- | --- |
| 07-01 : Adoption et résultats chiffrés sans source | [Résultat du support](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) affirme une réduction des coûts de 30 % et une amélioration de la cohérence de 45 % ; [résultat financier](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) affirme des déploiements 40 % plus rapides. Aucun de ces chiffres n’est accompagné d’une étude, d’une attribution à un client, d’un jeu de données ou d’une méthode de mesure. | **NON VÉRIFIÉS**, il ne s’agit pas de résultats mesurés. [README.md](README.md) désigne désormais les scénarios comme inventés, conserve les enseignements propres à leur domaine et précise comment les résultats pourraient être mesurés. Aucun chiffre de performance de substitution n’est avancé. |
| 07-02 : L’extrait Python ne constitue pas un exemple exécutable utilisant le SDK officiel | [Les imports et gestionnaires d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) utilisent `modelcontextprotocol.create_server`, `ServerConfig` et des gestionnaires d’application non définis. Dans l’environnement vierge du SDK officiel, `find_spec("modelcontextprotocol")` a renvoyé `None` ; `mcp.server.mcpserver.MCPServer` s’est importé correctement. | Remplacé par [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) et [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), fondés sur [l’exemple officiel d’enregistrement](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), ainsi que par de véritables tests stdio. |
| 07-03 : L’extrait médical et l’assurance de conformité ne reposent sur aucune base exécutable | [L’extrait C# d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) utilise `MCPHostClient`, `EncryptionLevel.Medical` et `HIPAACompliantAuthProvider` sans implémentation de package/projet, puis affirme une conformité totale à HIPAA. | Remplacé par un outil exécuté de référence en santé utilisant des données synthétiques. L’utilité clinique et la conformité restent **NON VÉRIFIÉES** ; aucune évaluation clinique ou juridique n’a été effectuée. Rien n’affirme que l’extrait supprimé a été compilé. |
| 07-04 : L’extrait financier ne dispose pas d’implémentation exécutable | [L’extrait Java d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) fait référence à `org.mcp`, `SOCCompliantAccessControl` et à des fournisseurs propres à l’application, sans code source ni manifeste de compilation. | Remplacé par de l’arithmétique décimale bornée via MCP. Les tests couvrent un résultat connu, les probabilités nulles/totales et la récupération, l’exposition maximale, l’arrondi à un demi-cent et les entrées non valides. La compilation Java de l’ancien extrait est **NON VÉRIFIÉE** ; aucun projet Java complet n’existait dans ce module. |
| 07-05 : Les exemples Playwright et Azure reconstruits ne sont pas des implémentations exécutables des éditeurs | [Le code de navigateur d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) utilise `createServer` depuis `modelcontextprotocol` ; [la section Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) présente l’hébergement géré et une ressource personnalisée `mcp.microsoft.com/v1` sans implémentation. | Remplacés par des liens vers les sources des éditeurs et des limites d’expérimentation concrètes. [La source Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifie son véritable package. [La source Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) distingue les outils de service de l’hébergement distant. Aucune des deux implémentations externes n’a été exécutée. |
| 07-06 : Les instructions d’installation présentent des packages incohérents et des recommandations obsolètes concernant les hôtes | [Le guide original du fournisseur](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) dirige la configuration de VS Code vers `settings.json` ; les lignes 278, 319 et 338 intègrent d’anciens noms de packages MarkItDown, Playwright et Dev Box. | [Le guide révisé](microsoft-mcp-servers.md) renvoie aux recommandations actuelles concernant les hôtes et aux preuves épinglées des éditeurs. Les identifiants documentés corrects sont Python `markitdown-mcp`, npm `@playwright/mcp` et `@microsoft/devbox-mcp` répertorié dans le répertoire. L’installation reste **NON VÉRIFIÉE** ; les commandes en un clic non épinglées ont été supprimées plutôt que remplacées silencieusement. |
| 07-07 : L’ancienne commande Foundry ne reflète pas les recommandations actuelles du service | [La configuration Foundry d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installe l’implémentation expérimentale basée sur Git. | [L’avis de l’éditeur](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) indique explicitement que ces informations sont obsolètes et dirige les lecteurs vers un aperçu distant. Le guide conserve désormais cette distinction. La disponibilité de l’aperçu et la prise en charge du protocole restent **NON VÉRIFIÉES**. |
| 07-08 : Les descriptions des serveurs externes exagèrent la compatibilité et les résultats | [La présentation d’origine](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) affirme un impact réel sans mesures ; [l’anecdote sur le navigateur](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) affirme qu’un test généré a réussi dès sa première exécution sans artefact exécutable. | Chaque intégration externe comporte désormais une limite explicite **NON VÉRIFIÉE** concernant le protocole et l’exécution. Les descriptions des sources ne constituent ni des résultats de découverte, ni des certifications de sécurité, ni des preuves mesurées de productivité. L’attribution indisponible au blog SQL et les anecdotes non étayées ont été supprimées. |

Il s’agit de constats portant sur la documentation et la reproductibilité des exemples. Ce rapport
ne publie pas d’informations privées sur les vulnérabilités et ne prétend pas fournir une
évaluation exhaustive de la sécurité.

## Sources et vérifications des versions

L’[URL de la spécification la plus récente](https://modelcontextprotocol.io/specification/latest)
a redirigé vers `2026-07-28.md` pendant cette vérification. Le
[journal des modifications versionné](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
définit les requêtes sans état, la découverte, les métadonnées de résultat, les champs de cache et
les modifications des codes d’erreur utilisés par les tests.

L’étiquette `v2.3.0` du SDK Python officiel a été résolue, via l’API de référence Git de GitHub,
en commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Le package installé indiquait la version `2.3.0`. Les liens vers les sources concernant l’enregistrement, les prompts,
la découverte et l’adoption figurent dans le [README de l’exemple](samples/python/README.md).
Les données de test du domaine et la formule sont du code pédagogique original.

Les descriptions des fonctionnalités externes ont été vérifiées à partir des sources des éditeurs suivantes :

| Dépôt de l’éditeur | Révision examinée | Source |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Répertoire](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) et [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Avis de dépréciation](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Les descriptions de Dev Box, SQL et Microsoft 365 Agents Toolkit sont attribuées au
répertoire Microsoft et ne résultent pas d’un examen de leurs implémentations.
Rien n’affirme que l’une des dix intégrations externes a été exécutée.

## Reproduire les vérifications locales

Depuis la racine du dépôt dans PowerShell :

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Lors de l’exécution consignée, l’environnement virtuel a été placé dans le stockage
des artefacts de session plutôt que dans le dépôt. Les commandes utilisaient le chemin absolu de
l’exécutable Python de cet environnement ; la version à chemin relatif ci-dessus correspond au
flux de travail équivalent pour les contributeurs.

| Vérification | Résultat observé |
| --- | --- |
| Environnement d’exécution | Windows x64, CPython `3.13.17` |
| Restauration de dépendances vierge | Code de sortie 0 ; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Code de sortie 0 ; `No broken requirements found.` |
| Compilation Python | Code de sortie 0 |
| Pytest | Code de sortie 0 ; `9 passed` |
| Client documenté | Code de sortie 0 ; champs observés ci-dessous |
| Lint Markdown | Code de sortie 0 ; CLI `0.24.2`, moteur `0.42.2` |

Champs observés du client (extrait, sortie non complète) :

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Les [tests d’intégration](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) établissent :

- Une véritable découverte auprès du serveur avec la mise en cache désactivée, suivie de vérifications typées
  des fonctionnalités, des outils, des ressources et des prompts.
- Les deux sujets de support et les marqueurs d’examen humain, le jeu de données médical fixe,
  ainsi que le résultat de perte attendue `"12.00"`.
- Cinq cas limites financiers, dont les bornes de perte nulle/totale, l’exposition maximale
  et l’arrondi à l’unité supérieure à un demi-cent.
- Des erreurs explicites pour les arguments de jeu de données inconnus/manquants et quatorze
  valeurs financières non valides, notamment non finies, négatives, hors plage,
  de précision excessive, de type incorrect, en notation scientifique et avec une nouvelle ligne finale.
- L’erreur JSON-RPC `-32602` pour ressource manquante.
- Le client documenté complet exécuté dans un processus distinct.
- La découverte et les listes stdio brutes **sans initialisation**, les champs de résultat
  et de cache requis, les métadonnées d’identité du serveur et l’`-32022` de version non prise en charge.

Les requêtes brutes sont indépendantes de la sérialisation du client de haut niveau.
Il ne s’agit pas d’un test exhaustif de conformité au protocole.

## Vérification indépendante avec l’interface CLI Inspector

Le 2026-12-03, l’interface CLI Inspector officielle a indiqué la version `2.17.0` et
a correctement listé et appelé les outils du nouveau serveur en mode **moderne**.
Le dépôt source en lecture seule a été vérifié à la révision
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js a indiqué `v26.14.0`. Cela constitue une preuve pour cette **CLI compilée depuis les sources**,
et non pour le package npm publié, l’interface utilisateur du navigateur ou un audit de l’arborescence d’Inspector.

Les deux invocations se sont terminées avec un code de sortie nul. `tools/list` a renvoyé trois outils :
`lookup_support_article`, `get_training_case` et `estimate_demo_expected_loss`.
L’appel à `estimate_demo_expected_loss` a renvoyé `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true` et `formula_version="demo-el-v1"`.

Les commandes ci-dessous utilisent le même environnement Python que précédemment. Définissez `$node` sur l’exécutable
Node, `$inspector` sur le
`clients\cli\build\index.js` de la compilation source et `$artifacts` sur un répertoire temporaire privé existant
contenant `inspector-client.json` avec `{}`. La configuration et l’état restent
dans ce répertoire temporaire, et non dans la configuration Inspector d’un autre utilisateur.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` conserve les entrées décimales sous forme de chaînes au lieu de s’appuyer sur
la coercition des clés/valeurs. Chaque commande lance son propre processus serveur stdio.
L’exécution consignée a enregistré les fichiers JSON de résultat complets ainsi que les fichiers correspondants
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log` et
`module07-inspector-loss.stderr.log` dans le stockage des artefacts de session. Les résultats analysés
ont été vérifiés : ils contiennent exactement trois outils et un résultat de perte attendue
synthétique concluant de `"12.00"`.

Cela apporte des preuves de compatibilité croisée entre clients pour le seul serveur local. Cela ne vérifie pas
les intégrations externes, HTTP, les flux de travail de l’interface utilisateur ou la conformité complète au protocole.

## Limites et validation continue

**NON VÉRIFIÉS :** le transport HTTP et les en-têtes, OAuth/l’autorisation à distance, le déploiement
dans le cloud, les flux de travail du navigateur, les intégrations aux DSE/bases de données, les appels aux fournisseurs,
l’efficacité clinique, la validité des modèles de risque, la conformité, les révisions des serveurs externes,
l’exécution hors Windows et les versions d’exécution autres que CPython
`3.13.17`. Aucun de ces éléments n’était requis ni exercé par les tests locaux sur les données de test.

Les dépendances sont épinglées en versions directes et ne constituent pas un fichier de verrouillage transitif complet.
La disponibilité future des packages et les futures restaurations dans un environnement vierge nécessiteront de nouvelles preuves.
La réussite de ces vérifications n’établit ni l’actualité future ni la sécurité.

Le contrat de validation comprend `requirements-test.txt`, la commande pytest
ci-dessus et la commande du client documenté. Il a été transmis au
responsable de la CI racine qui coordonne les travaux ; cette modification limitée au module ne modifie pas les workflows racine
et ne prétend pas que ces workflows ont été exécutés.

Modifications anglaises nécessitant une retraduction automatisée normale :
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md` et
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Aucun fichier sous `translations/` ou `translated_images/` n’a été modifié.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
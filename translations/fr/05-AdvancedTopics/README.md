# Sujets avancés sur MCP

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les exemples Python utilisent **3.13.17** et le SDK officiel `mcp` **2.3.0**.
L’exemple OAuth utilise Java **25.0.5.1+2**, Spring AI **2.1.0** et le SDK
MCP Java **2.2.0**. Consultez les [exemples exécutables](./samples/README.md) pour connaître toutes les versions des fournisseurs
et la [configuration OAuth](./mcp-oauth2-demo/README.md) pour les versions de Maven et Spring Boot.

[![MCP avancé : agents IA sécurisés, évolutifs et multimodaux](../../../translated_images/fr/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Sélectionnez l’image pour regarder la vidéo de la leçon.

Découvrez l’intégration multimodale, l’évolutivité, la sécurité et l’intégration
d’entreprise dans les applications Model Context Protocol (MCP).

## Où se situe ce module

La numérotation des modules n’indique pas l’ordre dans lequel lire chaque leçon. Revenez à cet
index à deux moments du parcours guidé :

1. **Étape 3 : autorisation.** Terminez [le module 02 sur la sécurité](../02-Security/README.md)
   et [l’authentification simple](../03-GettingStarted/11-simple-auth/README.md).
   Ensuite, suivez les leçons sur [OAuth](./mcp-oauth2-demo/README.md) et
   [Microsoft Entra ID](./mcp-security-entra/README.md), dans cet ordre. Revenez
   ensuite aux leçons sur les [tests](../03-GettingStarted/08-testing/README.md) et le déploiement.
2. **Étape 5 : sujets avancés.** Après le [module 09](../09-CaseStudy/README.md),
   revenez ici et choisissez les autres leçons en fonction de vos objectifs. Commencez par
   [l’intégration](./mcp-integration/README.md), ou choisissez un sujet dans le tableau.

Les leçons sur OAuth et Entra sont de niveau intermédiaire ; les autres sont avancées.
Prévoyez **60 à 120 minutes par leçon**, sans compter la configuration, les téléchargements
et le provisionnement du cloud. L’index sert à la navigation, ce n’est pas une leçon chronométrée.

## Vue d’ensemble

Utilisez les exemples locaux pour découvrir le comportement du protocole, puis évaluez séparément l’identité,
la disponibilité du service et la capacité avant le déploiement.

Les leçons exécutables utilisent la découverte moderne et les métadonnées par requête, sans
échange d’initialisation ni session de protocole. Les exemples obsolètes de Roots et Sampling
ont été remplacés par un contexte explicite et des appels directs au fournisseur.
Les tâches sont une extension facultative, et non une fonctionnalité expérimentale du cœur.
Une requête à plusieurs allers-retours (MRTR) permet à un serveur de demander des informations supplémentaires et
au client de réessayer l’opération avec la réponse.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Implémenter des capacités multimodales dans des frameworks MCP
- Concevoir des architectures MCP évolutives pour les scénarios à forte demande
- Appliquer les bonnes pratiques de sécurité conformes aux principes de sécurité de MCP
- Intégrer MCP à des systèmes et frameworks d’IA d’entreprise
- Optimiser les performances et la fiabilité dans les environnements de production

## Leçons et projets d’exemple

| Lien | Titre | Description |
| ------ | ------- | ------------- |
| [5.1 Intégration avec Azure](./mcp-integration/README.md) | Intégration avec Azure | Découvrez comment intégrer votre serveur MCP sur Azure |
| [5.2 Exemple multimodal](./mcp-multi-modality/README.md) | Exemples multimodaux MCP | Exemples pour l’audio, les images et les réponses multimodales |
| [5.3 Exemple MCP OAuth2](./mcp-oauth2-demo/README.md) | Démonstration OAuth2 | Autorisation locale liée aux ressources et véritables outils MCP ; le déploiement sur Azure nécessite une configuration et une validation distinctes. |
| [5.4 Contexte explicite](./mcp-root-contexts/README.md) | Contexte explicite | Transmettez le contexte par le biais d’arguments, d’URI de ressources et de handles autorisés créés par le serveur |
| [5.5 Routage](./mcp-routing/README.md) | Routage | Découvrez différents types de routage |
| [5.6 Appeler directement un modèle](./mcp-sampling/README.md) | Appeler directement un modèle | Remplacez Sampling, devenu obsolète, par des appels au fournisseur limités et explicitement configurés |
| [5.7 Mise à l’échelle](./mcp-scaling/README.md) | Mise à l’échelle | Découvrez la mise à l’échelle |
| [5.8 Sécurité](./mcp-security/README.md) | Sécurité | Sécurisez votre serveur MCP |
| [5.9 Exemple de recherche sur le Web](./web-search-mcp/README.md) | Recherche Web MCP | Serveur et client MCP Python intégrant SerpAPI pour la recherche en temps réel sur le Web, l’actualité et les produits, ainsi que pour les questions-réponses. Montre l’orchestration de plusieurs outils, l’intégration d’API externes et une gestion robuste des erreurs. |
| [5.10 Diffusion en continu en temps réel](./mcp-realtimestreaming/README.md) | Diffusion en continu | La diffusion en continu de données en temps réel est devenue essentielle dans le monde actuel axé sur les données, où les entreprises et les applications ont besoin d’accéder immédiatement à l’information pour prendre des décisions en temps opportun. |
| [5.11 Recherche Web en temps réel](./mcp-realtimesearch/README.md) | Recherche Web | Découvrez comment MCP transforme la recherche Web en temps réel en proposant une approche standardisée de la gestion du contexte entre les modèles d’IA, les moteurs de recherche et les applications. |
| [5.12 Authentification Entra ID pour les serveurs Model Context Protocol](./mcp-security-entra/README.md) | Authentification Entra ID | Microsoft Entra ID fournit une solution robuste de gestion des identités et des accès dans le cloud, contribuant à garantir que seuls les utilisateurs et applications autorisés peuvent interagir avec votre serveur MCP. |
| [5.13 Intégration d’agents Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Intégration Microsoft Foundry | Découvrez comment intégrer des serveurs Model Context Protocol aux agents Microsoft Foundry, pour permettre une orchestration puissante des outils et des fonctionnalités d’IA d’entreprise grâce à des connexions standardisées aux sources de données externes. |
| [5.14 Ingénierie du contexte](./mcp-contextengineering/README.md) | Ingénierie du contexte | Découvrez les possibilités futures des techniques d’ingénierie du contexte pour les serveurs MCP, notamment l’optimisation du contexte, sa gestion dynamique et les stratégies d’ingénierie des invites dans les frameworks MCP. |
| [5.15 Transport personnalisé MCP](./mcp-transport/README.md) | Transport personnalisé | Découvrez comment implémenter des mécanismes de transport personnalisés pour des scénarios de communication MCP spécialisés. |
| [5.16 Présentation approfondie des fonctionnalités du protocole](./mcp-protocol-features/README.md) | Fonctionnalités du protocole | Maîtrisez les fonctionnalités avancées du protocole, notamment les notifications de progression, l’annulation des requêtes, les modèles de ressources et les modèles de gestion des erreurs. |
| [5.17 Raisonnement contradictoire multi-agent](./mcp-adversarial-agents/README.md) | Agents contradictoires | Utilisez deux agents aux positions opposées partageant un même ensemble d’outils MCP pour détecter les hallucinations, faire ressortir les cas limites et produire des résultats mieux calibrés grâce à un débat structuré. |
| [5.18 Agent hébergé avec Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Facultatif – cloud requis.** Créez un agent hébergé Python ou .NET qui obtient ses outils depuis une boîte à outils Microsoft Foundry, demandez confirmation à l’utilisateur avant d’utiliser les outils qui nécessitent une approbation, épinglez les versions de la boîte à outils et utilisez la recherche d’outils. Nécessite Azure (ressources payantes). |
| [5.19 Extensions bêta](./mcp-beta-extensions/README.md) | Extensions | **Au choix.** Comparez Skills, Server Cards et Events selon l’étape de leur cycle de vie et leur date, puis exécutez un exemple local d’Events en mode interrogation. Aucun de ces éléments n’est obligatoire pour le cœur. |
| [5.20 Extension Tasks : renvoyer une tâche, pas une promesse](./mcp-tasks/README.md) | Extensions | Négociez l’extension bêta Tasks, renvoyez un handle de tâche durable pour un appel d’outil de longue durée, puis interrogez l’état, fournissez une entrée avec `tasks/update`, annulez et reprenez après un redémarrage. Tasks reste inutilisé sans activation explicite. |
| [5.21 Stratégie de passerelle : autoriser la requête réellement transférée par une passerelle](./mcp-gateway-policy/README.md) | Passerelles | Vérifiez le routage et les en-têtes `Mcp-Param-*` par rapport au corps de la requête, autorisez à partir du jeton, renforcez les portées, propagez le contexte de trace W3C et réessayez les écritures perdues en toute sécurité. Python et TypeScript, avec une stratégie APIM facultative. |
| [5.22 Authentification d’entreprise : qui a émis ce jeton, et pour qui ?](./mcp-enterprise-auth/README.md) | Autorisation d’entreprise (au choix) | Comparez la délégation utilisateur, les identifiants client et l’échange Enterprise-Managed Authorization ID-JAG par émetteur et audience, en utilisant uniquement des émetteurs locaux. Python, TypeScript. |
## Exécuter et valider

Pour les exemples Python locaux, ouvrez PowerShell dans `05-AdvancedTopics` et
créez et activez un environnement virtuel :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Le client affiche le protocole sélectionné, les outils, une ressource et un
résultat d’observation limité. La commande de test indique un résumé de réussite/d’échec. Si une
stratégie PowerShell empêche l’activation, utilisez `.\.venv\Scripts\python.exe`
à la place de `python` dans chaque commande. Si une dépendance ne peut pas être installée,
vérifiez votre version de Python et l’erreur du paquet avant de réessayer.

Sous Windows avec Python 3.13.14, le client stdio et le notebook hors ligne ont expiré
pendant la découverte sans `PYTHONUNBUFFERED=1` ; son paramétrage comme indiqué a permis
aux deux de fonctionner. La cause sous-jacente est inconnue, et la solution de contournement peut se comporter
différemment avec Python 3.13.17. Si la découverte expire toujours, utilisez l’exercice de file d’attente
en processus et signalez l’échec au lieu de le considérer comme une exécution
réussie.

L’[index des exemples](./samples/README.md) associe chaque leçon au code source exécutable.
Les tests utilisent de véritables clients MCP officiels avec des limites cloud/fournisseur simulées.
Le [notebook hors ligne](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
ne nécessite aucun identifiant cloud. Pour l’intégration d’agents, utilisez le pont Python
et l’exercice de protocole hors ligne.

**NON VÉRIFIÉ :** Azure/Foundry en direct, les fournisseurs d’identité externes, SerpAPI
et le déploiement du courtier n’ont pas été testés ici, car les ressources et
identifiants requis n’étaient pas disponibles. Les caractéristiques de charge n’ont pas été mesurées ;
mesurez-les dans votre déploiement.
Les données locales synthétiques sont explicitement signalées et ne
constituent jamais une solution de repli en production. Les exemples HTTP arithmétiques locaux ne sont pas des déploiements sécurisés ;
utilisez l’exemple OAuth pour un transport protégé et consultez les exigences
actuelles en matière d’[autorisation](./mcp-security/README.md).

## Références supplémentaires

Pour obtenir les informations les plus récentes sur les sujets avancés liés à MCP, consultez :

- [Documentation MCP](https://modelcontextprotocol.io/)
- [Spécification MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Dépôt GitHub](https://github.com/modelcontextprotocol)
- [Projet pour la sécurité des applications Web à l’échelle mondiale (OWASP)][owasp] -
  Risques de sécurité et mesures d’atténuation
- [Atelier de sécurité Sherpa](https://azure-samples.github.io/sherpa/) -
  Formation pratique à la sécurité

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Points clés à retenir

- Les implémentations MCP multimodales étendent les capacités de l’IA au-delà du traitement de texte
- Faites évoluer les déploiements d’entreprise grâce à une mise à l’échelle horizontale et verticale mesurée
- Des mesures de sécurité complètes protègent les données et assurent un contrôle d’accès adéquat
- Intégrez Azure OpenAI et Microsoft Foundry au moyen de limites explicites
- Optimisez l’architecture et gérez les ressources de manière réfléchie

## Exercice

Concevez une implémentation MCP de niveau entreprise pour un cas d’utilisation spécifique :

1. Identifiez les exigences multimodales de votre cas d’utilisation
2. Décrivez les contrôles de sécurité nécessaires pour protéger les données sensibles
3. Concevez une architecture évolutive capable de gérer une charge variable
4. Planifiez les points d’intégration avec les systèmes d’IA d’entreprise
5. Documentez les goulots d’étranglement potentiels en matière de performances et les stratégies d’atténuation

## Ressources supplémentaires

- [Documentation Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Documentation Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Et ensuite

À l’étape 3, commencez par [OAuth](./mcp-oauth2-demo/README.md). À l’étape 5,
commencez par [l’intégration](./mcp-integration/README.md) ou utilisez le tableau des leçons
pour choisir un sujet avancé. Après avoir terminé les sujets de votre choix, passez aux
[contributions de la communauté](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
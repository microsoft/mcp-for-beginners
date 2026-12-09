# Retourner du contenu MCP multimodal

Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17** et `mcp` **2.3.0**, épinglés dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et approvisionnement du cloud. Terminez le [Module 09](../../09-CaseStudy/README.md),
puis préparez l’[environnement de test local](../README.md#run-and-validate).
Le contenu multimodal combine des formats tels que le texte, les images et l’audio.
Un type MIME identifie un format de contenu, tel que `image/png`.
La falsification de requête côté serveur (SSRF) amène un serveur à contacter une
destination réseau non prévue.
La modulation par impulsions et codage (MIC) représente le son sous forme d’une série d’échantillons numériques.

## Objectifs d’apprentissage

- Distinguer le transport d’images/audio de leur analyse ou génération par un modèle.
- Renvoyer plusieurs blocs de contenu typés à partir d’un seul outil.
- Préserver les types MIME et valider la taille et la provenance des charges utiles.
- Concevoir une alternative textuelle accessible pour les sorties non textuelles.

## Exécuter l’exemple

L’outil `media_preview` dans [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
renvoie un véritable `CallToolResult` contenant du texte, un PNG encodé en base64 et
un court fichier WAV PCM. Le SDK sérialise `mimeType` et le champ
`resultType: "complete"` requis.

Le média est explicitement **synthétique** : une image d’un pixel et 0,1 seconde de
silence. Il ne prétend pas démontrer une compréhension d’image, une reconnaissance vocale ou une génération
en direct par un fournisseur. Le texte qui l’accompagne décrit exactement ce qui a été renvoyé.

Depuis `05-AdvancedTopics`, exécutez :

```powershell
python -m pytest tests\test_advanced.py -q
```

Le client officiel du SDK appelle l’outil ; le test décode l’image et le WAV renvoyés,
vérifie la signature PNG et lit le nombre d’images audio. Pour explorer
le serveur de façon interactive, configurez votre hôte MCP pour lancer
`samples\advanced_server.py` avec le même environnement Python.
Attendez-vous au résumé de réussite/échec de pytest ; un test réussi confirme les charges utiles
de ce fixture, et non qu’un modèle les comprend. Si `mcp` ne peut pas être importé,
activez l’environnement dans la [configuration du module](../README.md#run-and-validate).

## Limites entre analyse et génération

Les blocs de contenu MCP transportent des données typées. Un fournisseur doit tout de même effectuer
l’analyse d’image, la transcription ou la synthèse. Utilisez un déploiement configuré qui
prend en charge la modalité et son API documentée. Ne supposez pas que n’importe quel modèle de chat ou
Responses prend en charge la génération audio ou d’images.

La [leçon sur les fournisseurs directs](../mcp-sampling/README.md) illustre l’isolation des identifiants
et l’injection de fournisseur avec un outil de génération de texte testé. Appliquez
ces limites lors de l’ajout d’un fournisseur de médias : testez la forme exacte de la requête,
les capacités du modèle/déploiement, la conversion de la réponse et le chemin d’erreur. L’exemple local
ne teste pas l’analyse ni la génération en direct d’images ou d’audio ; celles-ci
nécessitent un fournisseur configuré.

## Sécurité et facilité d’utilisation

Autorisez uniquement les types MIME pris en charge et décodez/validez les charges utiles avant traitement.
Fixez des limites pour la taille encodée, les dimensions décodées, la durée audio et le coût du fournisseur.
Ne chargez pas de chemins arbitraires et ne suivez pas d’URL de médias fournies par un modèle sans
autorisation ni mesures de contrôle SSRF. Analysez les codecs non fiables ou isolez-les selon les exigences
de votre déploiement.

Considérez le texte intégré et la parole transcrite comme des entrées non fiables. Ils peuvent contenir
des instructions, mais celles-ci ne prévalent pas sur les règles de l’application.
Évitez de consigner des médias sensibles dans les journaux et obtenez le consentement avant de les envoyer à un
fournisseur externe. Renvoyez une alternative textuelle pertinente et préservez l’attribution de la source
et les horodatages, le cas échéant.

## Exercice

Remplacez l’image synthétique par un fichier de test local figurant sur une liste d’autorisation. Ajoutez une limite
de taille et des tests pour une charge utile et un type MIME non valides. Concevez ensuite un outil de transcription
s’appuyant sur un fournisseur, avec des exigences explicites de conservation des données et d’approbation ;
ne le qualifiez pas de vérifié avant d’avoir testé l’API en direct.

## Vérification et récapitulatif

Le fait de recevoir un bloc de contenu PNG signifie-t-il qu’un modèle a interprété l’image ? Non.
MCP transporte le contenu typé ; un modèle ou fournisseur distinct effectue
l’analyse. Le fixture contient un pixel synthétique, du silence et une alternative
textuelle qui les décrit.

## Étape suivante

**Précédent :** [intégration](../mcp-integration/README.md) ·
**Suivant :** [contexte explicite](../mcp-root-contexts/README.md).
Pour réviser l’autorisation, consultez à nouveau la [leçon OAuth de l’étape 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
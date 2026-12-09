# Découvrir les revendications JWT signées

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Signez et vérifiez un jeton pédagogique local sans démarrer de serveur MCP.

## Ce que vous allez apprendre

Identifiez les revendications JWT courantes et expliquez ce qu'une signature vérifie.

## Prérequis

Utilisez CPython **3.13.17** et **PyJWT[crypto]==2.15.1**.
Les exemples MCP environnants utilisent **mcp==2.3.0** ; ce TP préalable ne
fournit pas de point de terminaison MCP.

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Sur macOS ou Linux, activez-le avec `source .venv/bin/activate`.
Le programme génère une clé RSA éphémère, signe un JWT RS256 valide cinq minutes,
puis vérifie la signature, l'émetteur, l'audience et l'expiration avant d'afficher les revendications.
La clé et le jeton ne sont pas enregistrés sur le disque.

La sortie est un dictionnaire Python contenant `iss` (émetteur), `aud` (audience
visée), `sub` (sujet), `client_id`, `scope`, `iat` (heure d'émission), et
`exp` (expiration). Les heures changent à chaque exécution.

## Ce que vous apprenez

Les jetons Web JSON (JWT) transportent des revendications : des déclarations indiquant, par exemple, qui a émis un jeton et
à qui il est destiné. RS256 est un algorithme de signature qui utilise une clé privée
pour signer et une clé publique pour vérifier. JWKS est un ensemble publié de clés publiques qu'un
vérificateur peut utiliser pour contrôler les signatures.

La signature d'un JWT démontre l'intégrité, et non une connexion OAuth ni un serveur
d'autorisation. La clé générée par l'exemple sert uniquement à l'apprentissage ; n'utilisez pas ce TP
pour créer des jetons destinés au serveur protégé.
Le [serveur MCP de base](../../basic/python/README.md) fait plutôt confiance au JWKS d'un
émetteur externe et exige un jeton d'accès lié à une ressource.

Exécutez les [tests Python partagés](../../../../tests/python/README.md) depuis la
racine du dépôt pour le TP et les cas d'échec du vérificateur HTTP réel.
La connexion interactive et PKCE ne sont pas implémentés dans ce TP.

Référence : [Utilisation de PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Dépannage

Si Python ne peut pas importer `jwt` ou `cryptography`, activez l'environnement virtuel
et relancez `python -m pip install -r requirements.txt` depuis ce répertoire.

## Vérifiez votre compréhension

La signature d'un JWT met-elle en œuvre une connexion OAuth ? Non. La signature démontre l'intégrité ;
la connexion et l'autorisation nécessitent des mécanismes supplémentaires.

## Résumé

Une signature JWT protège les revendications contre toute modification non détectée ; elle ne
met pas en œuvre la connexion.

## Et ensuite

Continuez avec le [serveur MCP de base](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
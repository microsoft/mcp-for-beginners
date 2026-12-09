# Exécuter cet exemple

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un client qui démarre et communique avec un serveur MCP local.

## Ce que vous allez apprendre

Obtenir un prompt, lire une ressource et appeler un outil.

## Prérequis

Vous avez besoin de [Node.js](https://nodejs.org/) 26.14.0 LTS. Utilisez une version LTS prise en charge.
Cet exemple accompagne la [leçon sur les clients](../../README.md).
Exécutez les commandes ci-dessous depuis ce répertoire.

## -1- Installer les dépendances

```bash
npm ci
```

## -2- Compiler l'exemple

```bash
npm run build
```

Cela compile le serveur (`src/index.ts`) et le client (`src/client.ts`)
dans `build/`.

## -3- Exécuter le client

```sh
npm run client
```

Le client démarre le serveur via l'entrée et la sortie standard (stdio), vous
n'avez donc pas besoin d'un terminal distinct pour le serveur. Il obtient un prompt (un message réutilisable),
répertorie les modèles de ressources (des modèles d'adresses de ressources), lit la
ressource `greeting://hello`, appelle l'outil `add`, puis se ferme.

Vous devriez obtenir un résultat semblable à :

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Le résultat de l'outil peut inclure des métadonnées supplémentaires.

## Dépannage

Si le client ne trouve pas le serveur, exécutez d'abord `npm ci` et `npm run build` dans ce
répertoire. Le client lance lui-même `build/index.js`.

## Vérifiez votre compréhension

Avez-vous besoin d'un terminal distinct pour le serveur ? Non. Le client démarre le serveur stdio.

## Résumé

Le client démarre un serveur, utilise son prompt, sa ressource et son outil, puis le ferme.

## Et ensuite

Continuez avec la [leçon sur le client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
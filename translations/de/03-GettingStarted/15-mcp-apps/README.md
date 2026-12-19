# MCP Apps

Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Fortgeschritten; optional. **Geschätzter Zeitaufwand:** 60–120 Minuten, ohne
Einrichtung. **Voraussetzung:** Erstellen und testen Sie einen Server im
[Core-Lernpfad](../README.md#your-learning-path).

**Optionaler Pfad:** Entdecken
[MRTR-Erhebung](../../05-AdvancedTopics/mcp-protocol-features/README.md) oder
zurück zum [Lernpfad](../README.md#your-learning-path).

MCP Apps ermöglicht einem Server, eine interaktive Benutzeroberfläche neben einem Tool-
Ergebnis bereitzustellen. Ein kompatibler Host kann diese Benutzeroberfläche anzeigen, sodass Lernende mit dem Ergebnis arbeiten können
ohne ein separates Frontend zu erstellen.

## Überblick

Diese Lektion stellt die MCP-Apps-Erweiterung vor und zeigt, wie das Erstellen und
Ausprobieren einer einfachen App in einem kompatiblen Host funktioniert.

## Lernziele

Das vollständige TypeScript-Beispiel in `code/typescript/my-app`, führen Sie
`npm ci` gefolgt von `npm test` aus diesem Verzeichnis aus. Der Test erstellt die UI
und verwendet einen offiziellen SDK-Client über stdio, um jedes Tool aufzurufen und jede
Ressource. Die Beispiele verwenden das modulare SDK 2.4.0, die MCP Apps-Erweiterung 2.0.4,
und das Protokoll `2026-07-28`.

Am Ende dieser Lektion werden Sie in der Lage sein:

- Zu erklären, was MCP Apps sind.
- Wann man MCP Apps verwendet.
- Eigene MCP Apps zu erstellen und zu integrieren.

## MCP Apps – wie funktioniert das

Die Idee hinter MCP Apps ist, eine Antwort bereitzustellen, die im Wesentlichen eine darzustellende Komponente ist. Eine solche Komponente kann sowohl visuelle Elemente als auch Interaktivität bieten, z. B. Klicks auf Schaltflächen, Benutzereingaben und mehr. Beginnen wir mit der Serverseite und unserem MCP Server. Um eine MCP-App-Komponente zu erstellen, musst du ein Tool und auch die Anwendungsressource erstellen. Diese beiden Teile sind über eine resourceUri miteinander verbunden. 
Die folgenden Fragmente veranschaulichen die einzelnen Bestandteile; verwende das
[vollständige Beispiel](./code/typescript/README.md) für alle Importe, Ressourcen-
registrierungen und Anweisungen zum Starten.

Hier ist ein Beispiel. Versuchen wir zu visualisieren, was involviert ist und welche Teile welche Aufgaben übernehmen:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Diese Visualisierung beschreibt die Architektur zum Erstellen einer Komponente und ihrer Logik.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Werkzeuge registrieren: registerAppTool()"]
    C["Komponentenressource registrieren: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Eltern-Webseite]
    H[Host-Anwendung]
    IFRAME[IFrame-Container]
    H -->|MCP-App-Benutzeroberfläche einfügen| IFRAME
  end

  subgraph Frontend[Frontend: MCP-App innerhalb des IFrame]
    UI["Benutzeroberfläche: mcp-app.html"]
    EH["Ereignis-Handler: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Klick löst Server-Werkzeugaufruf aus| T
  T -->|Werkzeug-Ergebnisdaten| EH
  EH -->|Nachricht an Elterneite senden| H
```

Beschreiben wir als Nächstes die Verantwortlichkeiten für Backend und Frontend jeweils.

### Das Backend

Es gibt zwei Dinge, die wir hier erledigen müssen:

- Registrierung der Tools, mit denen wir interagieren wollen.
- Definition der Komponente.

**Tool registrieren**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Der obige Code beschreibt das Verhalten, wobei ein Tool namens `get-time` bereitgestellt wird. Es nimmt keine Eingaben entgegen, liefert aber die aktuelle Zeit. Wir haben die Möglichkeit, ein `inputSchema` für Tools zu definieren, bei denen Benutzereingaben akzeptiert werden müssen.

**Komponente registrieren**

In derselben Datei müssen wir auch die Komponente registrieren:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Registrieren Sie die Ressource, die das gebündelte HTML/JavaScript für die Benutzeroberfläche zurückgibt.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Beachten Sie, wie wir `resourceUri` erwähnen, um die Komponente mit ihren Tools zu verbinden. Interessant ist auch der Callback, bei dem die UI-Datei geladen und die Komponente zurückgegeben wird.

### Das Frontend der Komponente

Wie beim Backend gibt es hier zwei Teile:

- Ein Frontend, geschrieben in reinem HTML.
- Code, der Ereignisse behandelt und definiert, was bei deren Auslösung passiert, z.B. Tools aufrufen oder Nachrichten an das übergeordnete Fenster senden.

**Benutzeroberfläche**

Werfen wir einen Blick auf die Benutzeroberfläche.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Ereignisbindung**

Der letzte Teil ist die Ereignisbindung. Das bedeutet, wir identifizieren, welcher Teil unserer UI Event-Handler benötigt und was zu tun ist, wenn Ereignisse ausgelöst werden:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Elemente referenzieren
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Erstelle App-Instanz
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Verarbeite Tool-Ergebnisse vom Server. Vor `app.connect()` setzen, um zu vermeiden
// das Verpassen des initialen Tool-Ergebnisses.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Button-Klick verbinden
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` ermöglicht es der UI, frische Daten vom Server anzufordern
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Mit Host verbinden
app.connect();
```

Wie Sie oben sehen können, ist dies normaler Code, um DOM-Elemente mit Ereignissen zu verbinden. Besonders hervorzuheben ist der Aufruf von `callServerTool`, der letztlich ein Tool auf dem Backend aufruft.

## Hosts mit und ohne MCP-Apps-Unterstützung

MCP Apps ist eine optionale, stabile Erweiterung mit dem Namen `io.modelcontextprotocol/ui`.
Ein Host, der dies unterstützt, gibt die Erweiterung in
`io.modelcontextprotocol/clientCapabilities` bei jeder Anfrage an. Die
[Übersicht zu Erweiterungen](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
besagt, dass eine nicht angegebene Erweiterung als nicht unterstützt zu behandeln ist und dass ein Server, der
Tools mit erweiterter Benutzeroberfläche anbietet, dennoch aussagekräftige Textinhalte für Clients zurückgeben sollte, die
die UI-Erweiterung nicht unterstützen.

| Schritt | Host, der die Erweiterung ankündigt `io.modelcontextprotocol/ui` | Host ohne Erweiterung |
| --- | --- | --- |
| Tools auflisten | Liest `_meta.ui.resourceUri` und kann außerdem die `ui://` Ressource vorab laden. | Sieht ein gewöhnliches Tool und kann mit den UI-Metadaten nichts anfangen. |
| Ein Tool aufrufen | Rendert die UI-Ressource, üblicherweise in einem Sandbox-iframe, das `_meta.ui.csp`, und übergibt das Ergebnis an sie. | Zeigt nur das vom Tool zurückgegebene `content`, etwa die Zeitangabe aus `get-time`. |
| Folgeaktionen | Die App ruft `callServerTool()` über den Host auf. | Das Modell oder der Benutzer ruft Tools direkt auf. |
| Was der Server annehmen kann | Nur, dass die Erweiterung angekündigt wurde. Der Host kann sich trotzdem gegen das Rendern entscheiden. | Nichts über das Rendern. Das Textergebnis muss für sich allein stehen. |

Jedes Tool im Beispiel dieser Lektion gibt ein Textergebnis zurück, sodass es weiterhin in
einem Host funktioniert, der die Benutzeroberfläche nicht darstellen kann. Der Beispiel-
[Servertest](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) verwendet einen einfachen SDK-Client
der die UI-Erweiterung nicht ankündigt, jedes Tool aufruft und den Text
in jedem Ergebnis überprüft. Als Übung solltest du keine Informationen ausschließlich in der Benutzeroberfläche unterbringen und
die Unterstützung für das Protokoll `2026-07-28` nicht als Unterstützung für MCP Apps behandeln; prüfe stattdessen die
angekündigte Erweiterung.

## Umgehen mit Benutzereingaben

Bis jetzt haben wir eine Komponente gesehen, die einen Button hat, der beim Klicken ein Tool aufruft. Sehen wir, ob wir weitere UI-Elemente wie ein Eingabefeld hinzufügen und Argumente an ein Tool senden können. Implementieren wir eine FAQ-Funktionalität. So sollte sie funktionieren:

- Es sollte einen Button und ein Eingabeelement geben, in das der Benutzer ein Schlüsselwort eingibt, z.B. "Versand". Dies sollte ein Tool auf dem Backend aufrufen, das in den FAQ-Daten sucht.
- Ein Tool, das die erwähnte FAQ-Suche unterstützt.

Fügen wir zunächst die benötigte Unterstützung zum Backend hinzu:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Was wir hier sehen, ist, wie wir `inputSchema` befüllen und ihm ein `zod`-Schema zuweisen, wie folgt:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Im obigen Schema erklären wir, dass wir einen Eingabeparameter namens `query` haben, der optional ist und einen Standardwert von "shipping" besitzt.

Ok, gehen wir zu *mcp-app.html* weiter, um zu sehen, welche UI wir dafür erstellen müssen:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Die sichtbare Bezeichnung kennzeichnet die Eingabe. Verbinden Sie als Nächstes die Ereignisse in
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Im obigen Code tun wir Folgendes:

- Referenzen zu den interaktiven UI-Elementen erstellen.
- Einen Button-Klick behandeln, um den Wert des Eingabeelements zu parsen, und wir rufen auch `app.callServerTool()` mit `name` und `arguments` auf, wobei letzteres `query` als Wert übergibt.

Was tatsächlich passiert, wenn Sie `callServerTool` aufrufen, ist, dass es eine Nachricht an das übergeordnete Fenster sendet und dieses Fenster ruft den MCP Server auf.

### Probieren Sie es aus

Wenn wir das ausprobieren, sollten wir nun Folgendes sehen:
Diese Bilder veranschaulichen das Beispiel; Host-Schnittstellen können unterschiedlich aussehen.

![FAQ-Abfragefeld mit Ladeanzeige und Schaltfläche „FAQ-Antwort abrufen“](../../../../translated_images/de/faq.f78abe6b2cc68c83.webp)

und hier versuchen wir es mit einer Eingabe wie „warranty“:

![Garantieanfrage mit einer Antwort zu einer einjährigen Garantie und der Serverzeit](../../../../translated_images/de/faq-input.3e276f1c3d7e061e.webp)

Um diesen Code auszuführen, gehen Sie zum [Code-Abschnitt](./code/README.md)

## Testen in Visual Studio Code

Wenn der Beispielserver läuft, wählen Sie **Copilot** als Ziel der VS Code-Sitzung
aus. Führen Sie **MCP: Add Server**, wählen Sie **HTTP**, und geben Sie
`http://127.0.0.1:3001/mcp`. Benennen Sie den Server und wählen Sie **Global** >
**Copilot Global**. Überprüfen Sie alle Vertrauensabfragen, bevor Sie sie bestätigen. Weitere Informationen finden Sie in der
[Konfigurationsreferenz](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
für andere Konfigurationsziele.

Bitte den Host darum, `get-faq` zu verwenden und die Details des Tool-Aufrufs zu prüfen. Die vom Modell getroffene
Wahl und die Host-Schnittstelle können variieren:

![VS Code bittet um die Berechtigung, das Search-FAQ-Tool auszuführen.](../../../../translated_images/de/vscode-run.16cbab9436499f32.webp)

Zum Beispiel kann der Host die FAQ-Oberfläche rendern:

![FAQ-Oberfläche in VS Code mit einer Antwort zur Garantie.](../../../../translated_images/de/vscode-ui.f2771dcfce25ca0f.webp)

## Aufgabe

Erstellen Sie ein Schere-Stein-Papier-Spiel. Es sollte Folgendes umfassen:

UI:

- Eine Dropdown-Liste mit Optionen
- Einen Button zum Abschicken einer Auswahl
- Ein Label, das zeigt, wer was gewählt hat und wer gewonnen hat

Server:

- Sollte ein Schere-Stein-Papier-Tool haben, das „choice“ als Eingabe nimmt. Es soll auch eine Computer-Wahl darstellen und den Gewinner bestimmen.

## Lösung

[Lösung](./assignment/README.md)

## Zusammenfassung

MCP Apps ermöglicht einem Server, zusammen mit seinen Daten eine Benutzeroberfläche anzubieten. Ein Host kann
die Benutzeroberfläche in einem iframe anzeigen und ihre Nachrichten an den Server weiterleiten.
Bibliotheken für JavaScript und React helfen dabei, diese Kommunikation zu verwalten.

## Wichtigste Erkenntnisse

Das haben Sie gelernt:

- MCP Apps ist ein neuer Standard, der nützlich sein kann, wenn Sie sowohl Daten- als auch UI-Funktionen bereitstellen möchten.
- Hosts können App-Oberflächen in einem iframe isolieren. Die Isolation allein ersetzt nicht
  die Überprüfung der App, ihrer Berechtigungen und der Sicherheitskontrollen des Hosts.

## Überprüfen Sie Ihr Verständnis

Macht es eine App allein dadurch vertrauenswürdig, dass sie in einem iframe platziert wird? Nein. Überprüfen Sie
auch die App, Berechtigungen, Nachrichtenverarbeitung und Sicherheitskontrollen des Hosts.

## Was kommt als Nächstes

Zurück zu [dem Lernpfad](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
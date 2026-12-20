# Primer konfiguracije za VS Code

Ta lekcija je namenjena [specifikaciji MCP z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nastavite lokalni strežnik za Copilot v VS Code, nato primerjajte zastarelo
obliko konfiguracije, ki jo upravlja urejevalnik.

## Kaj se boste naučili

Dodajte strežnik stdio in preverite rezultat klica orodja.

## Predpogoji

Uporabljajte VS Code s Copilotom in [prvim strežnikom TypeScript](../../01-first-server/solution/typescript/README.md)
v celotnem klonu repozitorija.

## Trenutna nastavitev Copilota

Zgradite [prvi strežnik TypeScript](../../01-first-server/solution/typescript/README.md).
V seji Copilota zaženite **MCP: Add Server**, izberite **Command (stdio)**,
in vnesite `node` ter nato še absolutno pot do zgrajenega `build/index.js`.
Poimenujte ga `hello-mcp` in izberite **Global** > **Copilot Global**. Prosite Copilot
naj uporabi svoje `add` orodje in preverite rezultat. Celoten postopek si oglejte v [lekciji](../README.md)
za celotna navodila.

## Primer zastarele konfiguracije

Spodnja konfiguracija je starejši primer, ki ga upravlja urejevalnik, za opuščeni
Local harness. Ustrezne vnose je mogoče posredovati Copilotu, vendar vnosa za poziv, specifičnega za Local, v primeru .NET ni mogoče posredovati. Oglejte si
sklic na konfiguracijo
[preden jo znova uporabite.](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
Zastareli mcp.json, ki ga upravlja urejevalnik

### Tukaj je datoteka za referenco,

mcp.json [. Kopirajte jo v](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)mapo v delovnem prostoru, ki ga odprete v VS Code. `.vscode` Po potrebi spremenite vnos strežnika, da kaže na vaš strežnik, vključno s celotnim ukazom za njegov zagon. Uporabite absolutno pot ali

: relativna pot, kot je `${workspaceFolder}`deluje samo, če je odprti delovni prostor mapa samega strežnika. `build/index.js` V zgoraj navedeni vzorčni datoteki je vnos strežnika videti takole. Predpostavlja, da ste ta repozitorij odprli kot delovni prostor, in zažene strežnik TypeScript iz

01-first-server [, zato najprej zgradite ta strežnik:](../../../../../03-GettingStarted/01-first-server/solution/typescript)node.js

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>.NET</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>Morda boste morali vnesti korensko mapo repozitorija GitHub, ki jo lahko pridobite z ukazom</summary>

Vnos node.js ustreza zagonu `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

. Vnos .NET deluje tudi z `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`namesto `${workspaceFolder}` če ste repozitorij odprli kot delovni prostor. `${input:repository-root}` Ta vnos strežnika prilagodite mestu, kjer je datoteka strežnika, oziroma temu, kar je potrebno za zagon strežnika glede na izbrano izvajalno okolje in lokacijo strežnika.

- Uporaba funkcij zastarelega strežnika

## Kliknite ikono

- ko dodate `play` mcp.json *v mapo* vscode, *.Opazujte, kako se spremeni ikona orodij, kar pomeni, da je na voljo več orodij. Ikona orodij je tik nad poljem za klepet v GitHub Copilotu.* Zagon orodja v zastarelem vmesniku

    V okno za klepet vnesite poziv, ki ustreza opisu vašega orodja. Če želite na primer sprožiti orodje

## vnesite nekaj takega kot »prištej 3 k 20«.

- Nad poljem za vnos besedila klepeta bi se moralo prikazati orodje, ki ga lahko izberete in zaženete, kot je prikazano tukaj: `add` Prejšnji vmesnik za klepet, ki zahteva odobritev zagona orodja za seštevanje.

    Če izberete orodje, bi moral biti rezultat število »23«, če je bil vaš poziv tak, kot smo omenili prej.

    ![Odpravljanje težav](../../../../../translated_images/sl/vscode-agent.d5a0e0b897331060.webp)

    Če Copilot ne more zagnati strežnika, preverite, ali je bil strežnik zgrajen in ali

## konfigurirana absolutna pot kaže na

Preverite svoje razumevanje
Na kaj se nanaša `build/index.js`.

## v primeru konfiguracije, ki jo upravlja urejevalnik? To je

mapa, ki ste jo odprli v VS Code, zato mora biti pot do strežnika relativna na to `${workspaceFolder}` mapo. Izvorna konfiguracija Copilota uporablja drugačno obliko.
Povzetek
Trenutna nastavitev Copilota in zastarela konfiguracija, ki jo upravlja urejevalnik, za registracijo strežnika uporabljata različni

## obliki.

Kaj sledi
Nadaljujte z

## transportom stdio.

transportom stdio [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Zagon tega primera

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta odjemalec uporablja veliki jezikovni model (LLM) ponudnika: izpiše
orodja strežnika MCP, jih posreduje modelu in pokliče orodje, ki ga model izbere.

## Kaj se boste naučili

Modelu posredujte definicije orodij MCP in izvedite izbrano orodje.

## Predpogoji

Potrebujete [Node.js](https://nodejs.org/) 26.14.0 LTS in uvedbo modela v
Microsoft Foundry (Azure OpenAI). Uporabite podprto izdajo Node.js LTS.
Spodnje ukaze zaženite iz tega imenika. Uporaba ponudnikovih storitev lahko povzroči stroške.

## -1- Namestitev odvisnosti

```bash
npm ci
```

## -2- Konfiguracija Microsoft Foundry

Za preverjanje brez povezave zaženite `npm test`. Zgradi vzorec, simulira končno točko modela
na localhostu ter preizkusi odobritev in zavrnitev v neinteraktivnem načinu. To
ne preveri delujoče uvedbe Microsoft Foundry.

Uvedite aktiven model, na primer `gpt-5.1` v Microsoft Foundry, nato nastavite:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

V PowerShellu nastavite iste vrednosti z ukazom:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Nadomestne vrednosti zamenjajte s svojimi. `AZURE_OPENAI_DEPLOYMENT` je
ime uvedbe, ki se lahko razlikuje od imena modela. Ključev ne objavljajte.
Ponudnik prejme poziv in opise orodij. Uporabljajte primere brez občutljivih podatkov
in preglejte pravilnike ponudnika glede ravnanja s podatki.

## -3- Izgradnja vzorca

```bash
npm run build
```

## -4- Zagon odjemalca

```sh
npm run client
```

Odjemalec zažene strežnik (`build/index.js`) prek standardnega vhoda in
izhoda (stdio) ter se po koncu zaustavi. Prikazati bi se moral podoben rezultat:
Če model izbere orodje, preverite njegovo ime in argumente ter vnesite `y` da ga
odobrite. Ob zavrnitvi ali neinteraktivnem vnosu se izvedba varno prekine. Model lahko
odgovori, ne da bi izbral orodje.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Ta vzorec izpiše rezultat orodja, vendar ga ne pošlje nazaj modelu za pripravo
končnega odgovora. Dnevniki vključujejo argumente in rezultate orodij, zato uporabljajte
vnose brez občutljivih podatkov in pred deljenjem preglejte dnevnike.

## Odpravljanje težav

Če odjemalec javi, da sta `AZURE_OPENAI_ENDPOINT` in
`AZURE_OPENAI_API_KEY` obvezni, obe nastavite v terminalu, v katerem zaženete
odjemalca. Če uvedbe ni mogoče najti, preverite končno točko in
`AZURE_OPENAI_DEPLOYMENT` glede na svojo uvedbo Foundry.

## Preverjanje razumevanja

Ali preizkus brez povezave dokazuje, da vaša uvedba Foundry deluje? Ne. Simulira
končno točko modela in ne preverja avtorizacije v oblaku.

## Povzetek

Model izbere orodje, odjemalec MCP pa ga izvede.

## Naslednji koraki

Nadaljujte z [uporabo strežnika v VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
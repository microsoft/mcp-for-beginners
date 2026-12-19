# Optionele oefening: lokaal code opzoeken via stdio

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik CPython **3.13.17** en **mcp==2.3.0**, zoals in de
[Python-clientinstellingen](../README.md). Je hebt ook Git nodig.

Maak een tijdelijke Git-repository, selecteer deze expliciet en gebruik een MCP-
client om een lokale opzoektool te ontdekken en aan te roepen. Een cloudaccount is niet nodig.
Na het installeren van de vastgepinde afhankelijkheid heeft deze oefening geen netwerktoegang nodig.

## Een tijdelijke repository voorbereiden

Kies vanuit deze map een **nieuwe, lege** map. Deze voorbeelden maken een
map met de naam `lookup-fixture` in de tijdelijke map van je systeem en kopiëren
alleen het meegeleverde voorbeeld ernaartoe. Als dat pad al bestaat, kies dan een ander.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS of Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

De client start `server.py` met de geselecteerde map, stuurt een echte
`server/discover`aan, geeft `find_symbol`weer en roept deze aan voor `parse_config`. Het
resultaat vermeldt de definitie op regel 1 en een aanroep op regel 6 in
`load_config`. Probeer de tijdelijke `example.py` te bewerken en voer de client opnieuw uit.
Verwijder na afloop alleen de tijdelijke map die je hebt aangemaakt.

## De grenzen begrijpen

- Een map selecteren is geen sandboxing. Het serverproces heeft dezelfde rechten op het
  besturingssysteem als de gebruiker die het heeft gestart. Gebruik een tijdelijke map,
  inspecteer elke server voordat je deze uitvoert en pas zo nodig isolatie op OS-niveau toe.
- Deze testopstelling leest alleen `example.py` en maakt geen index of cache aan.
  Andere lokale code-opzoekservers kunnen indexen of caches schrijven. `git init`
  schrijft zelf een `.git` map.
- Deze client maakt geen verbinding met een model. Een client die met een model is verbonden, kan
  geretourneerde broncoderegels naar zijn provider sturen. Controleer gegevens en machtigingen voordat je
  zo'n integratie inschakelt; verstuur geen geheimen.
- De tool ontleedt de syntaxis van Python zonder het bestand uit te voeren. De tool rapporteert directe
  aanroepen op naam, geen volledige of geverifieerde aanroepgrafiek: aliassen, methoden,
  dynamische aanroepen, imports en runtimegedrag vereisen afzonderlijke analyse.
  Aanroepen in functiedecorators en standaardwaarden worden toegeschreven aan de omvattende
  functie, of aan de module-scope als er geen functie is. De tool leest maximaal 64 KiB
  en weigert een symbolische link naar `example.py`.

Voer de [gedeelde Python-tests van module 03](../../../../tests/python/README.md)
uit om het ontdekken van tools, aanroepen en foutafhandeling te testen. Als gemeenschapsvoorbeeld
[Sem](https://github.com/Ataraxy-Labs/sem) is een opensourcecode-opzoekserver
die verwante ideeën toepast op echte repositories. Deze is niet vereist en wordt niet
aanbevolen door deze oefening.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
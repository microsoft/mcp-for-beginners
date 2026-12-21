# MCP-serverite juurutamine

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Hinnanguline ajakulu:** 60–120 minutit, seadistusaega arvestamata
ja ettevalmistamist. **Eeltingimus:** [Testimine](../08-testing/README.md) ja
õpiteekonnas kirjeldatud turbeetapp [õpiteekonnas](../README.md#your-learning-path).

**Teekond:** [Eelmine: testimine](../08-testing/README.md) |
[Järgmine: praktiline teostus](../../04-PracticalImplementation/README.md).

Pakenda ajakohane MCP-server enne hostimisplatvormi valimist. Pakendi
uuendamisest üksi ei piisa: juurutatud kliendid peavad kasutama nüüdisaegset avastamist ja
saatma igal päringul päringu metaandmeid ning HTTP marsruutimise päiseid.

## Õpieesmärgid

- Vali kohaliku alamprotsessi ja võrguteenuse vahel.
- Pakenda hoidlas olev ajakohane server konteinerisse.
- Tee kindlaks enne pilve juurutamist vajalikud autoriseerimis- ja võrgukontrollid.

## Kohalikud alamprotsessid

stdio-host käivitab serveri ise. Koosta
[TypeScripti esimene server](../01-first-server/solution/typescript/README.md)
versiooniga Node.js 26.14.0 LTS:
Käivita need käsud kataloogist `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Seadista host serverit käivitama `node` absoluutse teega `build/index.js`.
Kasuta hosti, mis toetab `2026-07-28`; kohandatud kliendid peavad selle revisjoni fikseerima.
Ära väljasta käivitamise diagnostikat stdout'i.

## Kohalikud HTTP-konteinerid

Kasuta hoidlasse lisatud [Java kalkulaatorit](../samples/java/calculator/README.md),
mis rakendab nüüdisaegset MCP-d, mitte mõnd seosetut pärand-ilmateateserverit.
Selle Dockerfile ehitab Java 25 ja Maven 3.9.16 põhjal.

Käivita kataloogist `03-GettingStarted/samples/java/calculator`, käivita:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Aadressi ülekirjutus võimaldab teenusel võtta vastu liiklust **konteineri sees**.
Hosti port jääb loopback-liidesele piiratuks. Ära muuda hosti pordisidumist väärtuseks
`0.0.0.0` ega avalda seda internetti: see kohalik kalkulaator pole
autenditud kaugteenus.

Ühenda Inspector 2.18.0-ga:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Nüüdisaegne Streamable HTTP kasutab iseseisvaid POST-päringuid, mitte `/sse`,
`initialize`, seansi ID-sid ega eraldiseisvat GET-teavituste voogu. SDK
määrab `MCP-Protocol-Version`, `Mcp-Method`ning nimega toimingute korral
`Mcp-Name`, kooskõlas JSON-RPC sisuga.

## Pilve juurutamine

Konteineriteenused, Kubernetes ja sobivad serverless-platvormid saavad majutada
sama protokolli. Enne selle kohaliku näite avalikustamist rakenda ja kontrolli järgmist:

1. HTTPS ja autoriseerimine vastavalt
   [kehtivatele autoriseerimisnõuetele](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Juurutatud lõpp-punkti täpsed usaldatud Host- ja Origin-reeglid.
1. Saladuste salvestamine, tokeni audience'i valideerimine ja autoriseerimine igal toimingul.
1. Päringupiirangud, tühistamine, ajalõpud, tervisekontrollid ning stderr- või telemeetriapõhine logimine.
1. Vajaduse korral püsiv jagatud salvestus selgesõnaliste rakendusekäepidemete jaoks, koos
   kutsuja sidumise, aegumise ja toimingupõhise autoriseerimisega.

Ära kasuta protokolli seansse identiteedi ega autoriseerimise alusena. Seadista
klient juurutatud `/mcp` lõpp-punkti jaoks ja kontrolli avastamist, kõiki avaldatud
tööriistu, marsruutimise päise tagasilükkamist ja toetamata versiooni tõrget `-32022`.

**Valideerimise piirangud:** kohaliku Java protokolli testid käivituvad pilveressursse kasutamata.
Docker image'i koostamine, platvormi ettevalmistamine, avalik ingress ja aktiivne pilve
autoriseerimine tuleb siiski sinu keskkonnas üle kontrollida.
See harjutus ei hõlma pilve juurutamist ega tasuliste ressursside loomist.

## Tõrkeotsing

Kui kohalikku konteinerit ei saa käivitada, vaata Dockeri väljundit ja kontrolli, kas port
8080 on juba kasutusel. Kui Inspector ei saa ühendust, kontrolli, kas konteiner
töötab ja kas hosti port on seotud loopback-liidesega.

## Kontrolli arusaamist

1. Miks seob konteineri näide hosti pordi aadressiga `127.0.0.1`?
2. Kas MCP-protokolli seanss on autentimismehhanism?

Loopback-seos piirab juurdepääsu teistest hostidest. Protokolli seansid pole
autentimismehhanism; rakenda selle asemel autoriseerimist igal toimingul.

## Kokkuvõte

Käivita kohalikke servereid piiratud kokkupuutega ning kontrolli transpordi- ja autoriseerimiskontrolle
enne serveri kaugjuurdepääsuks juurutamist.

## Lisamaterjalid

- [Azure Container Appsi ülevaade](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP transpordinõuded](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP turbe parimad tavad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Mis järgmiseks

Jätka teemaga [praktiline teostus](../../04-PracticalImplementation/README.md).
Soovi korral süvenemiseks tutvu [serveri täiustatud teemadega](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
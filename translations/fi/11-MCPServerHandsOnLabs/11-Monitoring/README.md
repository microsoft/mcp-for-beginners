# Valvonta ja havainnointi

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä versiota CPython **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspector-versiota **2.18.0**.
Aloita telemetriasta, jota jo tuottavat
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) ja [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Varaa 45–90 minuuttia ilman asennukseen ja käyttöönottoon kuluvaa aikaa. Suorita
[testit](../08-Testing/README.md); valinnainen pilviharjoitus edellyttää lisäksi
hyväksyttyä Azure Monitor -resurssia ja erikseen määritettyä viejää.

## Oppimistavoitteet

- Suunnittele Application Insights -integraatio.
- Suunnittele jäsennellyt ja yksityisyyttä kunnioittavat lokit.
- Kerää hyödyllisiä suorituskykymittareita.
- Määritä käyttökelpoiset hälytykset.
- Luo operatiivisia koontinäyttöjä.
- Laadi häiriötilanteiden vianmääritysohjeet.

## Tarkastele paikallista toteutettua polkua

Työkalutoiminnon kääre mittaa kuluneen ajan monotonisella kellolla ja
kirjaa vakaamuotoisen työkalun nimen sekä keston stderr-virtaan. Odotetut virheet kirjataan virheen
tyyppinä; tietokanta/- ja palveluntarjoajasovittimet poistavat yksityiset vastaustiedot
työkalulle näytettävästä virheestä. Prosessi ei koskaan tulosta diagnostiikkaa MCP:n stdout-kanavalle.
kanavalle.

`tool_finished` tarkoittaa, että toiminto päättyi, **ei** sitä, että se onnistui. Yhdistä tiedot
tapahtumaan `tool_failed` ja työkalun tulokseen; älä käytä päättyneiden tapahtumien määrää onnistumismittarina.
Tuotantokäyttöön tarkoitetun viejän tulisi kirjata selkeä, rajattu
tulosluokka ja pyyntöjen korrelaatiotiedot yhteen tapahtuma/väliin.

Raportointityökalu kirjoittaa myös puhdistetun rivimäärän (`sales_summary row_count=N`)
stderr-virtaan saman operaattorilokittimen kautta. Se ei lähetä protokollan loki-ilmoituksia,
koska MCP:n lokitusominaisuus on vanhentunut versiossa 2026-07-28.
Pyyntö, joka sisältää `io.modelcontextprotocol/logLevel` metadata-avaimen
ei silti saa niitä, eikä tämä muuta operaattorilokitusta tai luo
pysyvää lokitustilaa.

Suorita verkkotesti ja tarkkaile tätä toimintaa. Testi kaappaa palvelimen stderr-virran
ja tarkistaa, että stdout sisältää vain JSON-RPC:tä:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Nämä ovat operatiivisia signaaleja, eivät auditointitasoinen pysyvä tapahtumavarasto tai
riippumaton todiste valtuutuksesta. Älä koskaan sisällytä telemetriaan SQL-arvoja, raakoja kehotteita,
vektoreita, tunnisteita, DSN-merkkijonoja, asiakastietoja tai arkaluonteisia työkalutuloksia.

## Lisää Application Insights erillisenä harjoituksena

Viejä **lähettää** sovelluksen telemetriaa havainnointipalveluun.
Application Insights on Azure-palvelu, jota käytetään tässä valinnaisessa harjoituksessa.
Histogrammi **ryhmittelee** mittaukset vaihteluväleihin, mikä auttaa hahmottamaan niiden jakaumaa.

Jos käytössäsi on hyväksytty Azure-ympäristö, noudata ajantasaisia
[Azure Monitor OpenTelemetry Python -ohjeita](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Valitse yhteensopiva Azure Monitor -jakeluversio ja kiinnitä sen versio erillisessä tarkistetussa
riippuvuusmuutoksessa. Määritä se sitten kerran prosessin käynnistyessä. Tämä paikallinen sovellus
ei asenna pilviviejää eikä väitä lähettäneensä telemetriaa.

1. Selvitä hyväksytyn Application Insights -resurssin tunnistetiedot ja säilytyksen/käyttöoikeus
   käytäntö. Anna viejän asetukset suojattujen prosessiasetusten kautta.
1. Instrumentoi työkalun kutsun/ja päättymisen, yhteyspoolista yhteyden hakemisen, SQL-suorituksen sekä palveluntarjoajan
   kutsut vanhempi- ja/lapsijänteinä. Älä kirjaa tietokantalausekkeita tai pyyntöjen
   arkaluonteisia arvoja sisältäviä runkoja.
1. Yhdistä paikalliset tulos- ja/kestotapahtumat laskureihin ja histogrammeihin, joiden luokittelussa on rajattu määrä
   työkalun/tilan mukaisia tunnisteita. Älä sisällytä tallennustilan,/asiakkaan tai/tuotteen tunnisteita mittaritunnisteisiin.
1. Varmista kontekstin välittyminen samanaikaisissa pyynnöissä ja peruutustilanteissa; mitään käyttäjän
   tai vuokraajan kontekstia ei saa jäädä uudelleenkäytettyyn yhteyteen/liittyvään tehtävään.
1. Luo synteettinen onnistuminen, estetty tallennustila, aikakatkaisu ja palveluntarjoajan virhe.
   Vahvista tapahtumien vastaanotto, tietojen peittäminen, otanta ja tyhjennyksen/toiminta sammutuksen yhteydessä.

Tässä harjoituksessa sinun on asennettava ja määritettävä viejä sekä varmistettava,
että Application Insights vastaanottaa tapahtumat. Noudata asennetun
SDK-viejän/ajantasaisia rajapintoja sen sijaan, että kopioisit spekulatiivisen instrumentoinnin.

## Valitse mittarit, jotka vastaavat operatiivisiin kysymyksiin

| Kysymys | Signaali | Tarkista ennen hälyttämistä |
| --- | --- | --- |
| Saavatko käyttäjät raportteja? | Kutsut työkalun/ja tuloksen mukaan sekä virhesuhde | Pyyntöjen vähimmäismäärä ja puuttuva telemetria |
| Onko tietokanta ylikuormittunut? | Yhteyspoolin odotusaika ja komentojen kesto | Replikoiden määrä, yhteyspoolin enimmäiskoko ja tietokannan yhteysraja |
| Hidastuuko haku? | Palveluntarjoajan viive/429-virheet ja kyselyn kesto | Kiintiö, vektorikorpuksen koko ja indeksisuunnitelma |
| Yritetäänkö rajaa tutkia? | Estetyn tallennustilan/tunniste- ja/alkuperätapahtumat | Korrelaatio ja väärät positiiviset paljastamatta salaisuuksia |
| Heikensikö julkaisu toimintaa? | Viiveen ja/virheiden vertailu version mukaan | Samankaltainen pyyntöjakauma, aikaväli ja otoskoko |

Koontinäytössä tulisi näkyä pyyntömäärät, virheet, viiveen persentiilit, tietokannan
odotusaika, palveluntarjoajan rajoittaminen sekä käyttöönoton versio. Erota nolla-aktiivisuus
puuttuvasta telemetriasta. Käytä mitattuja lähtötasoja ja palvelutasotavoitteita,
älä mielivaltaisia prosentuaalisia/viiverajoja, jotka on kopioitu esimerkistä.

## Laadi käytännöllinen toimintaohje

Kirjaa jokaisesta hälytyksestä vaikutuksen kohteena oleva palvelu, vakavuusaste, vastuuhenkilö, tutkintakysely,
turvallinen lievennystoimi, eskalointireitti ja palautumisen varmistus.

Jos työkalujen virheet lisääntyvät, vertaa työkalujen tuloksia yhteyspoolin ja/palveluntarjoajan virheisiin.
Jos vastaukset ovat hitaita, selvitä erikseen yhteyden haku yhteyspoolista, tietokanta-aika, upotuksen laskenta-aika
ja isäntäpalvelun/yhdyskäytävän aika. Jos epäilet eristämisen pettäneen, rajoita käyttöoikeuksia
hyväksytyn prosessin mukaisesti ja säilytä puhdistetut todisteet; älä koskaan poista RLS:ää käytöstä
käytettävyyden palauttamiseksi.

Viejän vika ei saa huomaamatta näyttää siltä, että toiminta on tervettä mutta hiljaista. Valvo
viennin/tyhjennysvirheitä erikseen ja määritä rajattu puskurin/hylkäyskäytäntö.
Auditointi- ja valvontatunnuksilla tulee olla vain vähimmät tarvittavat oikeudet ja rajattu säilytysaika.

## Harjoitus

Tallenna paikallinen onnistunut raportti, estetty tallennustila ja riippuvuuden virhe
kirjaamatta yksityisiä argumentteja. Laadi koontinäyttö ja hälytyssääntö näiden
tapahtumakenttien perusteella. Tarkastele pilviharjoituksessa samoja synteettisiä tapauksia
aiotussa resurssissa.

Tarkista, ymmärsitkö: `tool_finished` sisältää sekä onnistuneet että epäonnistuneet
toiminnot. Se ei yksinään voi toimia onnistumislaskurina.

## Mitä opit

Telemetriasta on hyötyä, kun se säilyttää pyyntöjen rajat, yksityisyyden ja tulosten
merkityksen. [Edellinen: käyttöönotto](../10-Deployment/README.md) |
[Seuraava: parhaat käytännöt](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
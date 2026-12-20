# Implementacija Azure Content Safety s MCP

Ova je lekcija usmjerena na [MCP specifikaciju 2026-07-28][mcp-spec].
Primijenite važeće [zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [službene najbolje sigurnosne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Opisuje obrazac integracije, a ne implementaciju Azure SDK-a koja se može pokrenuti.
Priloženi lokalni primjer autorizacije ne implementira Azure resurse.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Razina:** Referenca dizajna srednje razine. **Procijenjeno vrijeme:** 20 minuta,
ne uključujući pripremu.

**Preduvjeti:** Pročitajte [koncepte usluge Azure Content Safety](./azure-content-safety.md)
i dovršite [lekciju o sigurnosti](./README.md). **Međuprogramska podrška** je kod koji
se izvršava kao dio obrade zahtjeva; **klasifikator** analizira sadržaj radi otkrivanja
potencijalnih rizika. Rezultat klasifikatora ne daje ovlaštenje. Pogledajte
[napredne pojmove](./README.md#terms-for-the-advanced-references) za OAuth
pojmove zahtjeva. Ova stranica opisuje gdje treba provoditi provjere; ovo nije izvršiva
implementacija Azure SDK-a. Za postavljanje usluge upotrijebite povezani brzi vodič za Azure.

## Ciljevi učenja

Nakon čitanja ovog vodiča za dizajn moći ćete:

- Uključite pregled sadržaja i autorizaciju u tijek zahtjeva.
- Opišite što učiniti kada istekne vrijeme za obveznu provjeru sadržaja.

> **OWASP MCP Rizični Problem**: [MCP06 - Namjerno preusmjeravanje toka](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Kako bi se ojačala sigurnost MCP-a protiv prompt injection napada, trovanja alata i drugih AI-specifičnih ranjivosti, preporučuje se integracija Azure Content Safety. Ovaj vodič za implementaciju usklađen je s [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Kampom 3: I/O sigurnost.

## Integracija s MCP Serverom

Za integraciju Azure Content Safety sa svojim MCP serverom, dodajte content safety filter kao middleware u vaš pipeline obrade zahtjeva:

1. Inicijalizirajte filtar tijekom pokretanja poslužitelja.
2. Autentificirajte svaki zahtjev, provjerite opsege i argumente te provjerite njegove
   `Host`, `Origin`, rezervirane `_meta`, i zrcaljena HTTP zaglavlja.
3. Pregledajte nepouzdani sadržaj prije izvršavanja alata. Zadržite dopuštenja za operacije
   neovisnima o odluci klasifikatora sadržaja.
4. Pregledajte odlazni sadržaj prije nego što ga vratite, uključujući sadržaj dobiven
   iz nizvodnih alata. Očuvajte protokolsku `resultType` omotnicu.
5. Zabilježite redigirane sigurnosne događaje i upozorite na kršenja pravila bez
   bilježenja tokena, osobnih podataka ili sirovog osjetljivog sadržaja.
6. U slučaju neuspjele provjere zaustavite zaštićenu radnju i vratite jasnu
   pogrešku. Nikad ne nastavljajte kao da je sigurnosna provjera prošla.

MCP `2026-07-28` nema rukovanje inicijalizacijom ni protokolnu sesiju. Upotrijebite
`server/discover` i eksplicitne argumente ili ručke vezane uz identitet. Za
MRTR ponovno autorizirajte i pregledajte sadržaj pri svakom ponovnom pokušaju; provjerite zaštićeni
`requestState` prije upotrebe. Pogledajte
[kontrolni popis modela zahtjeva](./README.md#secure-the-current-request-model).

Pregled sadržaja može pomoći u prepoznavanju nesigurnog ili zlonamjernog teksta, ali ne može
jamčiti otkrivanje trovanja alata, eksfiltracije podataka ili štetnog sadržaja.
Koristite provjere integriteta alata, kontrole pristupa i obradu izlaza kao zasebne
obrane.

## Provjerite putanju neuspjeha

Pretpostavimo da istekne vrijeme servisa za provjeru prije nego što alat izvrši radnju
koju vaša pravila zahtijevaju da pregleda. Zaustavite tu radnju i vratite
izričitu pogrešku umjesto da istek vremena smatrate uspješnim rezultatom. Pokušajte ponovno samo
nakon što novi zahtjev bude odobren i provjera uspješno prođe.

## Najbolje prakse za integraciju Azure Content Safety

1. **Prilagođeni popisi blokiranih**: Izradite prilagođene popise blokiranih posebno za obrasce ubrizgavanja MCP-a
2. **Podešavanje ozbiljnosti**: Prilagodite pragove ozbiljnosti svojem konkretnom slučaju upotrebe i toleranciji na rizik
3. **Sveobuhvatna pokrivenost**: Primijenite provjere sigurnosti sadržaja na sve ulazne i izlazne podatke
4. **Predmemoriranje**: Uključite sadržaj i pravila u ključ rezultata provjere, kao i/verziju modela i
   granicu najmoprimca. Poštujte `ttlMs`/`cacheScope` za rezultate MCP-a; nemojte ponovno upotrebljavati
   predmemorirani sadržaj ili odluke o autorizaciji drugog subjekta.
5. **Ponašanje pri pogreškama**: Pri operacijama koje zahtijevaju provjeru postupajte prema načelu zatvorenog sustava
   ako usluga istekne ili nije dostupna; vratite izričitu pogrešku
6. **Povratne informacije korisnicima**: Jasno obavijestite korisnike kada je sadržaj blokiran zbog sigurnosnih razloga
7. **Stalno unaprjeđivanje**: Redovito ažurirajte popise blokiranih i obrasce na temelju novih prijetnji

Klasifikatori ne sprječavaju pouzdano svaki napad ubrizgavanjem prompta. Prihvaćeni
sadržaj tretirajte kao nepouzdan, primjenjujte načelo najmanjih ovlasti, ograničite pristup datotečnom sustavu nakon
razrješavanja simboličkih poveznica i zadržite ljudsko odobrenje za osjetljive radnje.

## Dodatni resursi

### OWASP MCP sigurnosne smjernice
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Opsežan OWASP MCP Top 10 s Azure implementacijom  
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detaljni obrasci ublažavanja prompt injectiona  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktični Kamp 3: I/O sigurnost pokriva content safety

### Azure dokumentacija
- [Pregled Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Prompt Shields dokumentacija](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Brzi početak s Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Zaključak

Pregledajte sadržaj kao zaseban sloj i zaustavite zaštićene radnje kada obavezni
pregled ne uspije. Nastavite autorizirati zahtjeve i ograničavati pristup alatima.

## Što slijedi

- Prethodno: [Koncepti usluge Azure Content Safety](./azure-content-safety.md)
- Povratak na: [Lekcija o sigurnosti](./README.md)
- Nastavite glavnim putem učenja: [Jednostavna provjera autentičnosti](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
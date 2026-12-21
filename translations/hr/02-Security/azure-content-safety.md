# Napredna MCP sigurnost s Azure Content Safety

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28][mcp-spec].
Primijenite važeće [zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [najbolje sigurnosne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
prije dodavanja pregleda sadržaja. Filtriranje sadržaja jedan je sloj obrane,
a ne dokaz da je operacija autorizirana ili da je izlaz alata siguran.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Razina:** Koncept za početnike do srednje razine. **Procijenjeno vrijeme:** 20 minuta,
ne računajući postavljanje.

**Preduvjeti:** Dovršite lekciju o [sigurnosti](./README.md) najprije. Pokušaj
**jailbreaka** nastoji navesti sustav umjetne inteligencije da zanemari svoje zaštitne mjere.
Provjera sadržaja analizira tekst radi otkrivanja rizika; ne utvrđuje ima li pozivatelj
dopuštenje. Za ovaj koncept nije potreban Azure račun ni implementacija.

## Ishodi učenja

Nakon što pročitate ovaj koncept, moći ćete:

- Opišite kako pregled sadržaja može pomoći u prepoznavanju rizičnog teksta.
- Objasnite zašto uspješan rezultat pregleda ne zamjenjuje autorizaciju.

Za JWT i MRTR pogledajte [napredne pojmove](./README.md#terms-for-the-advanced-references).

> **OWASP MCP Risiko kojeg se rješava**: [MCP06 - Namjenska manipulacija toka](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety pruža nekoliko moćnih alata koji mogu poboljšati sigurnost vaših MCP implementacija. Za praktično iskustvo implementacije, pogledajte [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Kamp 3: I/O sigurnost.

## Prompt Shields

Microsoftovi AI Prompt Shields pomažu u otkrivanju izravnih i neizravnih pokušaja ubrizgavanja prompta
putem:

1. **Napredno otkrivanje**: Koristi strojno učenje za prepoznavanje zlonamjernih uputa ugrađenih u sadržaj.
2. **Isticanje**: Transformira ulazni tekst kako bi AI sustavi lakše razlikovali valjane upute od vanjskih unosa.
3. **Ograničivači i označavanje podataka**: Označava granice između pouzdanih i nepouzdanih podataka.
4. **Integracija s Content Safety**: Radi s Azure AI Content Safety kako bi otkrio pokušaje zaobilaženja i štetni sadržaj.
5. **Kontinuirana ažuriranja**: Microsoft redovito ažurira mehanizme zaštite od novih prijetnji.

## Implementacija Azure Content Safety s MCP

Aplikacija može kombinirati više kontrola:
- Skeniranje unosa prije obrade
- Validacija izlaza prije vraćanja
- Korištenje blok-lista za poznate štetne obrasce
- Iskorištavanje stalno ažuriranih modela sadržajne sigurnosti Azurea

## Očuvajte granice zahtjeva i povjerenja

Autorizirajte svaki zahtjev zasebno. Provjerite obavezna `_meta` polja
i HTTP `MCP-Protocol-Version`, `Mcp-Method`, i odgovarajuća `Mcp-Name`
zaglavlja prije slanja. Nema MCP rukovanja ni sesije protokola.
Upotrijebite `server/discover`, eksplicitne argumente alata i uz principal vezane
ručke stanja kako je opisano u [kontrolnom popisu modula](./README.md#secure-the-current-request-model).

Tretirajte dohvaćene dokumente i izlaz alata kao nepouzdane podatke čak i nakon što ih
klasifikator prihvati. Ograničite dopuštenja alata, izolirajte pristup datotečnom sustavu,
i zahtijevajte odobrenje za osjetljive radnje. Detektor može propustiti pokušaj ubacivanja;
nikad ne smije dodijeliti nova dopuštenja niti zamijeniti JWT/provjeru opsega.
Ponovni pokušaji MRTR-a zahtijevaju obnovljenu autorizaciju i provjere sadržaja.

## Provjerite svoje razumijevanje

Ovlašteni pozivatelj zatraži sažetak dohvaćenog dokumenta. Usluga za pregled sadržaja
ne označi dokument, ali on sadrži uputu
da se druge datoteke pošalju na drugo mjesto. Treba li ih asistent poslati?

**Odgovor:** Ne. Detektor može propustiti napad, a rezultat koji je prošao provjeru ne
daje dopuštenje za slanje datoteka. Dokument smatrajte nepouzdanim i zasebno
odobrite i, gdje je primjereno, zatražite odobrenje za predloženu radnju.

## Resursi za Azure Content Safety

Za više informacija o implementaciji Azure Content Safety s vašim MCP serverima, pogledajte ove službene izvore:

1. [Dokumentacija za Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Službena dokumentacija za Azure Content Safety.
2. [Dokumentacija za Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Saznajte kako spriječiti napade ubrizgavanjem upita.
3. [Referenca za Content Safety API](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detaljna referenca za API za implementaciju Content Safetyja.
4. [Brzi početak: Azure Content Safety s C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Vodič za brzu implementaciju pomoću jezika C#.
5. [Klijentske biblioteke za Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Klijentske biblioteke za razne programske jezike.
6. [Otkrivanje pokušaja zaobilaženja sigurnosnih ograničenja](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Posebne smjernice za otkrivanje i sprječavanje pokušaja zaobilaženja sigurnosnih ograničenja.
7. [Najbolje prakse za sigurnost Azure AI-ja](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Smjernice za višeslojnu obranu, uključujući filtriranje sadržaja i Prompt Shields.

Za detaljniju implementaciju, pogledajte naš [Vodič za implementaciju Azure Content Safety](./azure-content-safety-implementation.md).

## Zaključak

Pregled sadržaja pomaže prepoznati rizičan tekst, ali ne pretvara nepouzdani sadržaj
u odobrenu uputu.

## Što slijedi

- Prethodno: [Sigurnosna lekcija](./README.md)
- Sljedeće po izboru: [Obrazac implementacije za Azure Content Safety](./azure-content-safety-implementation.md)
- Povratak na: [Pregled sigurnosnog modula](./README.md)
- Nastavite glavnim putem: [Jednostavna provjera autentičnosti](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
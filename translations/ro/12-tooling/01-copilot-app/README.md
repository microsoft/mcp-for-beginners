# Utilizarea serverelor MCP în aplicația GitHub Copilot

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Precedent:** [Prezentare generală a modulului 12](../README.md)

**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include instalarea,
descărcarea dependențelor și provisionarea resurselor în cloud.

Conectați un server de documentație și un calculator local la
[aplicația GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplicația este **gazda**: clientul său MCP se conectează la fiecare server și pune la dispoziție instrumentele selectate
agentului. Un **instrument** este o operațiune oferită de un server, precum
adunarea a două numere. Un prompt, de unul singur, nu dovedește că a fost executat un instrument; inspectați
apelul instrumentului și rezultatul acestuia.

Exercițiile folosesc două modalități de comunicare, numite **transporturi**. HTTP se conectează
la un endpoint de rețea sau URL. Cu **stdio**, aplicația pornește un proces de server local
și schimbă mesaje prin intrarea și ieșirea sa standard.

## Obiective de învățare

- Găsiți și gestionați serverele MCP în aplicație.
- Conectați un server de documentație găzduit și verificați rezultatele instrumentelor.
- Înregistrați un server stdio local cu un executabil și argumente.
- Distingeți setările de transport, autentificarea și compatibilitatea protocolului.

## Înainte să începi

Ai nevoie de [aplicația GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
un cont conectat, autorizat să o utilizeze, și permisiunea de a adăuga servere MCP.
Exercițiul Microsoft Learn necesită acces la internet. Exercițiul calculatorului
necesită o sesiune locală, o clonă a acestui depozit și CPython 3.13.17.
Resursele cloud și cheile API nu sunt necesare.

Pentru exercițiul local, creați un mediu virtual și instalați
[dependențele aplicației demonstrative de calculator](../../03-GettingStarted/samples/python/README.md).
Este posibil ca aplicația să nu moștenească mediul activat în terminal sau directorul de lucru
al acesteia, așadar notați căile absolute către executabilul Python al acesteia și către
`mcp_calculator_server.py`.

Pașii urmează [instrucțiunile de personalizare a aplicației](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Capturile de ecran prezintă un aspect mai vechi. Interfața actuală a aplicației și conexiunea sa
la aceste servere nu au fost testate aici, așa că etichetele și mesajele pot fi diferite.
Dacă politica organizației vă împiedică să continuați, cereți ajutorul administratorului.

## Pasul 1: Găsiți comenzile MCP

1. În bara laterală a aplicației, selectați **Personalizare**, apoi **MCP**.
2. Răsfoiți serverele disponibile sau alegeți opțiunea de a adăuga un server personalizat.
3. Pentru a gestiona un server deja instalat, deschideți **Instalate**.

Serverele MCP configurate la nivel de depozit și prin CLI sunt disponibile și aplicației,
conform instrucțiunilor oficiale. Verifică domeniul configurației înainte de
a o modifica: o instalare personală și un server definit la nivel de depozit nu reprezintă aceeași setare. Nu copia setările VS Code în aplicație și nu presupune că fiecare client
folosește aceeași schemă de configurare.
folosește aceeași schemă de configurare.

Verificați editorul serverului, sursa, accesul solicitat și comanda de lansare
înainte de instalare. Un server local execută cod pe mașina de pe care este lansat.
Activați numai instrumentele necesare exercițiului și verificați permisiunile acestora înainte de
a permite executarea. Nu presupuneți că adăugarea unui server acordă acces nerestricționat
sau că fiecare versiune a aplicației necesită o repornire; verificați starea acesteia și eventualele modalități de reîncărcare descrise în
instrucțiuni.

## Pasul 2: Conectați-vă la Microsoft Learn

Serverul [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
caută documentația oficială și preia articole și exemple de cod. Acesta
utilizează Streamable HTTP la punctul final publicat și nu necesită autentificare.
Streamable HTTP poate returna un răspuns sub forma unui flux de evenimente. Evenimentele trimise de server
(SSE) reprezintă formatul utilizat pentru un astfel de flux; transportul SSE mai vechi este o
opțiune separată.

1. În **Personalizare** > **MCP**, caută Microsoft Learn. Dacă este listat, selectează
   acesta și examinează solicitările de instalare. Dacă nu este listat, adaugă un
   server personalizat folosind aceste valori:

   | Setare | Valoare |
   | --- | --- |
   | Nume | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), nu transportul SSE moștenit |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentificare | Niciuna; nu adăuga acreditări |

2. Confirmă endpointul și finalizează instalarea. În **Instalate**, examinează
   starea conexiunii și orice eroare raportată.
3. Într-un chat în care serverul este disponibil, trimite:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Examinează invocarea instrumentului, argumentele sale și
   linkurile către documentație returnate. Un răspuns al modelului fără un rezultat al instrumentului nu este o dovadă că
   această conexiune a funcționat. Dacă instrumentul nu este disponibil, examinează starea serverului,
   restricțiile de politică și erorile, în loc să tratezi răspunsul drept succes.

Endpointul a returnat rezultate folosind vechea `2025-03-26` revizie.
Compatibilitatea sa cu `2026-07-28` nu a fost stabilită; o căutare reușită
nu stabilește ce revizie a folosit aplicația dvs.

Deschiderea endpointului într-un browser nu este un test MCP. Documentația Learn
menționează că accesarea din browser poate returna HTTP 405. O conexiune eșuată nu este un
motiv pentru a dezactiva verificarea TLS sau pentru a adăuga acreditări la acest endpoint public.

## Pasul 3: Conectați propriul server stdio

Folosiți [calculatorul Python](../../03-GettingStarted/samples/python/README.md).
Expune `add`, `subtract`, `multiply`, și `divide`, și nu necesită o cheie API
sau o bază de date.

1. Într-un terminal, navigați la `03-GettingStarted/samples/python` din clona dvs.,
   activați mediul virtual descris în README-ul exemplului și rulați:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Aceleași comenzi funcționează pe macOS și Linux după activarea mediului.
   Așteptați-vă la `1 passed`. Testul pornește calculatorul cu opțiunea Python `-u` pentru ieșire fără tamponare. Verifică calculatorul prin stdio, nu conexiunea acestuia
   cu aplicația. Rezolvați eventualele probleme de dependențe sau de testare înainte de a continua.
   În
2. Personalizați **MCP** > **adăugați un server personalizat cu următoarele setări.**, Denumirile exacte ale câmpurilor depind de versiunea aplicației; captura de ecran mai veche de mai jos
   numește transportul stdio
   Local **Setare**.

   | Valoare | Nume |
   | --- | --- |
   | Transport | `Calculator` |
   | stdio | Local (, nu HTTP sau SSE vechi)Comandă |
   | Calea absolută către executabilul Python din mediul virtual | Argumente |
   | , apoi calea absolută către | `-u`, ca două argumente `mcp_calculator_server.py`Variabile de mediu |
   | Niciuna necesară pentru acest exemplu | De exemplu, în Windows comanda ar putea fi |

   iar argumentul scriptului ar putea fi
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   Înlocuiți-le pe ambele cu căile dvs. reale. Dacă o cale conține spații, păstrați
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   executabilul separat de argumentele sale. Introduceți
   înaintea căii către script, `-u` și păstrați calea către script ca un singur argument, respectând regulile
   formularului pentru introducerea argumentelor. Aceasta configurează separat procesul serverului aplicației, nu testul.
   Captură de ecran a unui formular mai vechi pentru servere personalizate, care arată transportul Local, comanda, argumentele și variabilele de mediu.

   ![Substituenții pentru serverul de fișiere din captura de ecran nu sunt valori pentru acest](../../../../translated_images/ro/config-stdio.7f605ca4d41a23a1.webp)

   exercițiu cu calculatorul. Gazda pornește procesul stdio; nu porniți un
   ascultător HTTP separat și nu introduceți o adresă URL. În afara Windows, selectați executabilul Python din mediul virtual
   pentru sistemul de operare respectiv.
   Salvați configurația și verificați starea serverului și instrumentele expuse.

3. Într-un chat în care serverul este disponibil, trimiteți:
4. Confirmați că

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. invocarea a fost executată efectiv cu acele argumente și a `add` returnat
   . Opțional, repetați cu `8`, folosind `divide`și `a=10` , pentru a `b=0`inspecta eroarea instrumentului în loc să o interpretați ca pe un rezultat valid.
   inspectați eroarea instrumentului în loc să o interpretați ca pe un rezultat valid.

Pentru stdio, stdout transportă mesajele MCP. Mesajele de diagnostic ale serverului trebuie trimise pe stderr
în schimb. Faptul că un proces așteaptă intrări MCP într-un terminal nu dovedește nici eșecul, nici
succesul; folosiți un client MCP pentru a verifica descoperirea, listarea și invocarea.

Conexiunea dintre aplicație și calculator și modul de prezentare a erorilor nu au fost
testate aici. Testul independent nu stabilește ce revizie va folosi aplicația ta
instalată.

## Pasul 4: Configurarea autentificării și a variabilelor de mediu

Pentru un server HTTP care necesită autentificare, urmați
instrucțiunile furnizorului său. Preferați fluxul de autentificare OAuth acceptat de gazdă atunci când furnizorul
necesită OAuth, un protocol pentru acordarea accesului limitat la un serviciu. Un
ID de client OAuth identifică un client; acesta nu este un
token de acces, iar introducerea lui singură nu finalizează autorizarea.

Dacă un furnizor solicită explicit un antet pentru cheia API, introduceți-l numai în
configurația de server prevăzută și confirmați cum stochează gazda cheia. Nu lipiți
tokenuri în prompturi, capturi de ecran, cod sursă sau configurații partajate. Folosiți
HTTPS pentru endpointuri la distanță; mențineți orice listener HTTP de dezvoltare legat de
loopback pe mașina pe care rulează clientul.

![Captură de ecran a unui formular mai vechi de server HTTP care afișează URL-ul, antetele și un câmp opțional pentru ID-ul clientului OAuth.](../../../../translated_images/ro/config-http.b30537274d2c549a.webp)

Această formă mai veche ilustrează câmpuri specifice transportului, nu un suport verificat
pentru fluxul OAuth al fiecărui furnizor. Stocarea acreditărilor, înregistrarea OAuth,
reîmprospătarea tokenului și conexiunile autentificate nu au fost testate aici.

Pentru stdio, furnizați variabilele de mediu necesare procesului copil, mai degrabă
decât să puneți secretele în argumentele comenzii sale. Nu presupuneți că variabilele arbitrare
dintr-un shell interactiv sunt moștenite. Calculatorul nu necesită secrete.
Verificați permisiunile unui server chiar și atunci când nu sunt necesare date de autentificare.

## Verificați separat compatibilitatea protocolului

Această [specificație MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
este reperul de bază, nu o afirmație generală valabilă pentru fiecare gazdă și serviciu extern.

- [Versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  fiecare cerere modernă include metadate de protocol; nu există o `initialize`
  negociere inițială. Serverele implementează `server/discover`, pe care clienții îl pot folosi pentru a
  afla versiunile și capabilitățile acceptate.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  cererile folosesc POST, antete pentru versiune și metodă și metadate de solicitare corespunzătoare.
  `tools/call` necesită, de asemenea `Mcp-Name`. Sesiunile de protocol și vechiul flux GET SSE
  sunt eliminate. Răspunsul unei cereri poate fi totuși un flux SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  un proces copil local comunică prin stdin și stdout. Selectarea stdio
  nu selectează, prin ea însăși, protocolul modern.

Opțiunea **SSE** de transport veche nu este același lucru cu un răspuns SSE la o
cerere Streamable HTTP. Folosiți-o numai când vă conectați intenționat la un serviciu vechi
cu un client compatibil. Înregistrați orice conexiune veche ca fiind veche,
nu ca dovadă a compatibilității moderne.

Testul independent al calculatorului verifică descoperirea modernă și apelurile; nu
dovedește ce revizie a selectat aplicația. Pentru propria conexiune, înregistrează versiunea gazdei
pentru build, versiunea serverului, transportul, revizia de protocol observată, argumentele instrumentului,
și rezultatul sau eroarea. Versiunile SDK și un indicator verde de conexiune nu sunt date obținute prin fir care să servească drept
dovezi.

## Depanare

| Simptom | Ce trebuie verificat |
| --- | --- |
| Microsoft Learn nu este listat | Adăugați-l ca server HTTP personalizat folosind URL-ul de mai sus; verificați politica organizației și accesul la rețea. |
| Calculatorul nu pornește | Verificați căile absolute către Python și script, transportul stdio selectat și dacă dependențele sunt instalate în mediul Python respectiv. Rulați din nou comanda pytest. |
| Testul calculatorului expiră la `server/discover` | Verificați versiunile Python și SDK și repetați testul. Testul pornește serverul cu `-u`; dacă tot nu funcționează, înregistrați eroarea în loc să presupuneți că conexiunea funcționează. |
| Conexiunea aplicației la calculator expiră | Verificați dacă `-u` precedă calea scriptului în argumentele serverului aplicației. Dacă tot nu funcționează conexiunea, verificați starea și eroarea serverului. |
| Instrumentul nu este disponibil în chat | Verificați starea serverului și instrumentele activate în **Instalate**, apoi verificați orice solicitare de permisiune sau eroare. Confirmați că chatul folosește mediul în care serverul este disponibil. |
| Un răspuns nu conține un apel de instrument | Solicitați explicit instrumentul menționat și inspectați invocarea. Nu considerați un răspuns fără ajutorul instrumentului drept o conexiune reușită. |
| Împărțirea la zero returnează o eroare | Acest lucru este de așteptat: exemplul respinge un divizor zero. Încercați un divizor diferit de zero pentru a obține un rezultat reușit. |

Nu dezactivați verificarea TLS și nu partajați acreditările pentru a ocoli o eroare.

## Rezumat

Ați învățat cum să configurați un server HTTP găzduit și un server stdio local,
apoi să distingeți o invocare reală a unui instrument de un răspuns neverificat. Păstrați
autentificarea, permisiunile instrumentelor și compatibilitatea protocolului ca verificări separate
atunci când vă conectați propriile servicii.

Ca verificare finală, explică de ce un rezultat reușit obținut cu `add` nu dovedește că aplicația
a folosit `2026-07-28`: o conexiune veche compatibilă ar putea produce același rezultat.
Când ai terminat, dezactivează sau elimină serverul calculatorului din **Personalizare** >
**Instalate** dacă nu mai ai nevoie de el.

Reveniți la [prezentarea generală a modulului](../README.md#finish-the-journey) pentru a alege un
proiect următor sau pentru a împărtăși ceea ce ați învățat.

## Resurse suplimentare

- [Personalizați aplicația GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referință pentru configurarea depozitului aplicației](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Folosește `.github/github-app.yml` pentru setările depozitului aplicației; nu presupuneți că este
  o schemă de configurare a unui server MCP.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canale de comunicare ale comunității MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
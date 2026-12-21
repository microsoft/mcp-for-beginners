# Evidenze di convalida del modulo 07

**Verificato:** 2026-12-03. **Ambito:** sorgente inglese e il nuovo Python locale
campione solo in `07-LessonsfromEarlyAdoption` Questo documento non certifica
altri moduli, copie tradotte, server esterni o distribuzioni in produzione.

## Risultato

Il server e il client Python sostitutivi funzionano con il pacchetto ufficiale
`mcp==2.3.0` package. **Nove test di integrazione superati** dopo aver ripristinato le dipendenze dirette
fissate in un ambiente nuovo. Eseguono sottoprocessi
stdio reali e richieste moderne raw, non un SDK simulato.

I tre scenari aziendali sono illustrativi. I risultati dei clienti
precedentemente dichiarati e le assicurazioni di conformità non erano supportati da prove negli
articoli e sono stati rimossi. I risultati reali dei clienti restano **NON VERIFICATI**.

## Evidenze per i rilievi e le sostituzioni

I link alle fonti originali qui sotto sono fissati alla versione di riferimento esaminata,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`non a un ramo soggetto a modifiche.

| Rilievo | Evidenza originale | Risoluzione ed evidenza |
| --- | --- | --- |
| 07-01: adottanti e risultati numerici senza fonti | [Risultato del supporto](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) dichiara una riduzione dei costi del 30% e un miglioramento della coerenza del 45%; [risultato finanziario](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) dichiara distribuzioni più rapide del 40%. Queste cifre non sono accompagnate da studi, attribuzione ai clienti, set di dati o metodo di misurazione. | **NON VERIFICATI**, non sono risultati misurati. [README.md](README.md) ora identifica gli scenari inventati, mantiene gli insegnamenti del settore e specifica come si potrebbero misurare i risultati. Non vengono dichiarate cifre di prestazione sostitutive. |
| 07-02: il frammento Python non è un esempio eseguibile dell'SDK ufficiale | [Le importazioni e i gestori originali](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) usano `modelcontextprotocol.create_server`, `ServerConfig`e gestori applicativi non definiti. Nell'ambiente pulito con l'SDK ufficiale, `find_spec("modelcontextprotocol")` sono stati importati `None`; `mcp.server.mcpserver.MCPServer` correttamente. | Sostituiti con [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) e [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)basati sull' [esempio ufficiale di registrazione](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)oltre a test stdio reali. |
| 07-03: il frammento sanitario e l'assicurazione di conformità non hanno basi eseguibili | [Il frammento C# originale](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) usa `MCPHostClient`, `EncryptionLevel.Medical`e `HIPAACompliantAuthProvider` senza un'implementazione del progetto pacchetto, per poi dichiarare la piena conformità HIPAA./Sostituito con uno strumento di riferimento sanitario sintetico eseguito. L'utilità clinica e la conformità restano | NON VERIFICATE **non è stata effettuata alcuna valutazione clinica o legale. Non si afferma che il frammento rimosso sia stato compilato.**; 07-04: il frammento finanziario non ha un'implementazione eseguibile |
| Il frammento Java originale | [fa riferimento a](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) e provider specifici dell'applicazione senza sorgenti né manifest di compilazione. `org.mcp`, `SOCCompliantAccessControl`Sostituito con aritmetica decimale circoscritta tramite MCP. I test coprono un risultato noto, probabilità pari a zero | probabilità piene e recupero, esposizione massima, arrotondamento al mezzo centesimo e input non validi. La compilazione Java del vecchio frammento è/NON VERIFICATA **in questo modulo non esisteva un progetto Java completo.**; 07-05: gli esempi ricostruiti di Playwright e Azure non sono implementazioni eseguibili degli editori |
| Il codice browser originale | [usa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) da `createServer` La sezione Azure `modelcontextprotocol`; [presenta l'hosting gestito e una](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) risorsa personalizzata senza implementazione. `mcp.microsoft.com/v1` Sostituiti con link alle fonti degli editori e limiti concreti degli esperimenti. La | fonte Playwright [identifica il pacchetto effettivo. La](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) fonte Azure [distingue gli strumenti del servizio dall'hosting remoto. Nessuna delle due implementazioni esterne è stata eseguita.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: le istruzioni di configurazione includono pacchetti non corrispondenti e indicazioni obsolete sull'host |
| La guida originale del fornitore | [indirizza la configurazione di VS Code a](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; le righe 278, 319 e 338 riportano i vecchi nomi dei pacchetti MarkItDown, Playwright e Dev Box. `settings.json`La guida rivista | [rimanda alle indicazioni aggiornate per l'host e alle evidenze dell'editore fissate a una versione. Le identità documentate correttamente sono Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`e quello elencato nella directory `@playwright/mcp`. L'installazione resta `@microsoft/devbox-mcp`NON VERIFICATA **i comandi one-click non fissati a una versione sono stati rimossi anziché sostituiti senza dichiararlo.**; 07-07: il vecchio comando Foundry non fornisce indicazioni aggiornate sul servizio |
| La configurazione Foundry originale | [installa l'implementazione sperimentale basata su Git.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) L' | avviso dell'editore [indica esplicitamente che queste informazioni sono obsolete e rimanda a un'anteprima remota. La guida ora conserva questa distinzione. La disponibilità dell'anteprima e il supporto del protocollo restano](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) NON VERIFICATI **07-08: le descrizioni dei server esterni esagerano compatibilità e risultati**. |
| La panoramica originale | [dichiara un impatto reale senza misurazioni; l'](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) aneddoto sul browser [afferma che un test generato è stato superato al primo tentativo senza un artefatto eseguibile.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) Ora ogni integrazione esterna ha un esplicito limite di | NON VERIFICATO **esecuzione** del protocollo. Le descrizioni delle fonti non sono risultati di individuazione, certificazioni di sicurezza o prove di produttività misurata. Sono stati rimossi l'attribuzione al blog SQL non disponibile e gli aneddoti non supportati./Questi rilievi riguardano la documentazione e la riproducibilità dei campioni. Questo documento |

non divulga informazioni private sulle vulnerabilità né dichiara di essere una valutazione
esaustiva della sicurezza.
Fonti e controlli delle versioni

## L'URL della

specifica più recente [ha reindirizzato a](https://modelcontextprotocol.io/specification/latest)
durante questa revisione. Il `2026-07-28.md` changelog con versioni
[definisce le richieste senza stato, l'individuazione, i metadati dei risultati, i campi di cache e le](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
modifiche ai codici di errore usate dai test.
Il tag ufficiale dell'SDK Python

è stato risolto tramite l'API Git Reference di GitHub `v2.3.0` nel commit
La versione indicata dal pacchetto installato era `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
. I link alle fonti per registrazione, prompt, `2.3.0`individuazione e adozione sono nel
README del campione [. Le fixture di dominio e la formula sono codice didattico originale.](samples/python/README.md).
Le descrizioni delle funzionalità esterne sono state verificate rispetto a queste fonti degli editori:

Repository dell'editore

| Revisione esaminata | Fonte | README.md |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [Directory](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [e](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README di Azure [README.md](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README MCP](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README.md](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [Avviso di deprecazione](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [README.md](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [Le descrizioni di Dev Box, SQL e Microsoft 365 Agents Toolkit sono attribuite](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

alla directory Microsoft, non all'esame delle loro implementazioni.
Non si dichiara di aver eseguito alcuna delle dieci integrazioni esterne.
Riprodurre i controlli locali

## Dalla radice del repository in PowerShell:

Nell'esecuzione registrata, l'ambiente virtuale è stato collocato nell'archiviazione degli artefatti della sessione

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

anziché essere salvato nel repository. I comandi utilizzavano il percorso assoluto
dell'eseguibile Python di quell'ambiente; la versione con percorso relativo qui sopra è
il flusso di lavoro equivalente per i collaboratori.
Controllo

| Risultato osservato | Runtime |
| --- | --- |
| Windows x64, CPython | Ripristino delle dipendenze da zero `3.13.17` |
| Codice di uscita 0; | Codice di uscita 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Compilazione Python `No broken requirements found.` |
| Codice di uscita 0 | Pytest |
| Codice di uscita 0; | Client documentato `9 passed` |
| Codice di uscita 0; campi osservati di seguito | Lint Markdown |
| Codice di uscita 0; CLI | , motore `0.24.2`Campi del client osservati `0.42.2` |

estratto, non output completo (I):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

test di integrazione [dimostrano:](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) Individuazione effettiva dal server con caching disabilitato, seguita da controlli

- tipizzati delle funzionalità, strumenti, risorse e prompt.
  Entrambi gli argomenti di supporto e i marcatori di revisione umana, la fixture sanitaria fissa,
- e il risultato della
  perdita attesa. `"12.00"` Cinque casi limite finanziari, inclusi probabilità pari a zero
- e limiti di perdita pieni, esposizione massima/e comportamento di arrotondamento half-up al mezzo centesimo.
  Errori espliciti per
- argomenti mancanti della fixture e quattordici valori finanziari non validi, inclusi input non finiti, negativi, fuori intervallo,/con precisione eccessiva, tipo errato, notazione scientifica e carattere di nuova riga finale.
  Errore JSON-RPC per risorsa mancante
  Il client documentato completo come processo separato.
- Individuazione e liste raw stdio `-32602`.
- senza inizializzazione
- campi dei risultati richiesti **e della cache, metadati sull'identità del server e versione non supportata**, Le richieste raw sono indipendenti dalla serializzazione del client di alto livello.
  Non si tratta di test esaustivi di conformità al protocollo. `-32022`.

Controllo indipendente con la CLI Inspector
Il 2026-12-03, la CLI ufficiale Inspector ha indicato la versione

## e

ha elencato e chiamato correttamente gli strumenti del nuovo server in modalità `2.17.0` moderna
. **Il checkout del sorgente in sola lettura è stato verificato al commit** Node.js ha indicato
. Questa è un'evidenza per la
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
CLI compilata dal sorgente `v26.14.0`non per il pacchetto npm pubblicato, l'interfaccia browser o una verifica dell'albero Inspector. **Entrambe le esecuzioni hanno restituito codice zero.**,
ha restituito tre strumenti:

, e `tools/list` La chiamata a
`lookup_support_article`, `get_training_case`ha restituito `estimate_demo_expected_loss`.
, e `estimate_demo_expected_loss` I comandi qui sotto usano lo stesso ambiente Python indicato sopra. Impostare `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`sull'eseguibile `formula_version="demo-el-v1"`.

Node, `$node` sul
della compilazione dal sorgente, e `$inspector` su una directory temporanea privata esistente
`clients\cli\build\index.js`contenente `$artifacts` con
. La configurazione e lo stato restano `inspector-client.json` in quella directory temporanea, non nella configurazione Inspector di un altro utente. `{}`conserva gli input decimali come stringhe anziché affidarsi alla coercizione dei valori di
chiave

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` . Ogni comando avvia il proprio processo server stdio.
L'esecuzione registrata ha salvato i file JSON completi dei risultati e i corrispondenti/, e
nell'archiviazione degli artefatti della sessione. I risultati
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`analizzati sono stati controllati per verificare la presenza esatta di tre strumenti e di un risultato riuscito e sintetico
`module07-inspector-loss.stderr.log` della perdita attesa pari a
Questo aggiunge evidenze tra client diversi solo per il server locale. Non verifica
integrazioni esterne, HTTP, flussi di lavoro dell'interfaccia o la piena conformità al protocollo. `"12.00"`.

Limiti e convalida continua
NON VERIFICATI

## Trasporto HTTP e intestazioni, autorizzazione OAuth remota,

**distribuzione cloud,:** flussi di lavoro del browser, integrazioni con database EHR,/chiamate ai provider,
efficacia clinica, validità del modello di rischio, conformità, revisioni dei server esterni,/esecuzione non Windows e versioni del runtime diverse da CPython
. Nessuno di questi aspetti era richiesto né è stato verificato nei test delle fixture locali.
Le dipendenze sono fissate a versioni dirette, non in un lockfile transitorio completo.
`3.13.17`La futura disponibilità dei pacchetti e i futuri ripristini da zero richiedono nuove evidenze.

Il superamento di questi controlli non dimostra la sicurezza o l'attualità future.
Il contratto di convalida consiste in
, nel comando pytest

qui sopra e nel comando client documentato. È stato fornito al `requirements-test.txt`responsabile del coordinamento della CI della radice; questa modifica limitata al modulo non modifica i flussi di lavoro della radice
né afferma che tali flussi siano stati eseguiti.
Modifiche inglesi che richiedono la normale ritraduzione automatica:
, e

Non sono stati modificati file in
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`o
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
. `translations/` Revisione `translated_images/` completata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
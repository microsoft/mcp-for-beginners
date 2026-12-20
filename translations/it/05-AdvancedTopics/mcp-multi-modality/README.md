# Restituire contenuti MCP multimodali

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** e `mcp` **2.3.0**, fissati in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [il Modulo 09](../../09-CaseStudy/README.md),
poi prepara [l'ambiente di test locale](../README.md#run-and-validate).
I contenuti multimodali combinano formati come testo, immagini e audio.
Un tipo MIME identifica un formato di contenuto, come `image/png`.
La falsificazione di richieste lato server (SSRF) induce un server a recuperare una
destinazione di rete non prevista.
La modulazione a codice di impulsi (PCM) rappresenta il suono come una serie di campioni digitali.

## Obiettivi di apprendimento

- Distinguere il trasporto di immagini/e audio dall'analisi o dalla generazione effettuate da un modello.
- Restituire più blocchi di contenuto tipizzato da un unico strumento.
- Mantenere i tipi MIME e convalidare le dimensioni e la provenienza dei payload.
- Progettare un'alternativa testuale accessibile per l'output non testuale.

## Eseguire l'esempio

Lo strumento `media_preview` in [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
restituisce un oggetto `CallToolResult` che contiene testo, un PNG codificato in base64 e
un breve file WAV PCM. L'SDK serializza `mimeType` e il campo
`resultType: "complete"` richiesto.

Il contenuto multimediale è esplicitamente **sintetico**: : un'immagine di un pixel e 0,1 secondi di
silenzio. Non è una dichiarazione di comprensione delle immagini, riconoscimento vocale o generazione in tempo reale da parte di un
provider. Il testo associato descrive esattamente ciò che è stato restituito.

Da `05-AdvancedTopics`, esegui:

```powershell
python -m pytest tests\test_advanced.py -q
```

Il client dell'SDK ufficiale richiama lo strumento; il test decodifica l'immagine restituita
e il file WAV, verifica la firma PNG e legge il numero di frame audio. Per esplorare
il server in modo interattivo, configura il tuo host MCP per avviare
`samples\advanced_server.py` con lo stesso ambiente Python.
Aspettati il riepilogo di pytest con test superati/e non superati; un test superato conferma i payload di questa fixture,
non che un modello li comprenda. Se `mcp` non può essere importato,
attiva l'ambiente configurato nella [configurazione del modulo](../README.md#run-and-validate).

## Limiti tra analisi e generazione

I blocchi di contenuto MCP trasportano dati tipizzati. Un provider deve comunque eseguire l'analisi
delle immagini, la trascrizione o la sintesi. Usa una distribuzione configurata che
supporti la modalità e la relativa API documentata. Non dare per scontato che un qualsiasi modello Chat o
Responses supporti l'audio o la generazione di immagini.

La [lezione sull'uso diretto del provider](../mcp-sampling/README.md) mostra l'isolamento delle credenziali
e l'iniezione del provider con uno strumento di generazione del testo testato. Applica
questi limiti quando aggiungi un provider multimediale: verifica la forma esatta della richiesta,
la capacità della/distribuzione del modello, la conversione della risposta e il percorso di gestione degli errori. L'esempio
locale non esegue analisi e generazione di immagini o audio in tempo reale; queste
richiedono un provider configurato.

## Sicurezza e usabilità

Consenti solo i tipi MIME supportati e decodifica e/convalida i payload prima dell'elaborazione.
Imposta limiti per le dimensioni codificate, le dimensioni decodificate, la durata dell'audio e i costi del provider.
Non caricare percorsi arbitrari né seguire URL multimediali forniti dal modello senza
autorizzazione e controlli contro SSRF. Analizza i codec non attendibili o isolali, secondo quanto richiesto
dalla tua distribuzione.

Considera il testo incorporato e il parlato trascritto come input non attendibili. Possono contenere
istruzioni, ma queste non prevalgono sulle policy dell'applicazione.
Evita di includere nei log contenuti multimediali sensibili e ottieni il consenso prima di inviarli a un
provider esterno. Restituisci un'alternativa testuale significativa e, ove applicabile, conserva
l'attribuzione della fonte e i timestamp.

## Esercizio

Sostituisci l'immagine sintetica con una fixture locale di cui è consentito l'uso. Aggiungi un limite
alle dimensioni e test per un payload e un tipo MIME non validi. Poi progetta uno strumento di trascrizione
basato su un provider, con requisiti espliciti di conservazione dei dati e approvazione;
non definirlo verificato finché non avrai provato l'API in tempo reale.

## Verifica e riepilogo

Ricevere un blocco di contenuto PNG significa che un modello ha interpretato l'immagine? No.
MCP trasporta il contenuto tipizzato; un modello o provider separato esegue
l'analisi. La fixture contiene un pixel sintetico, silenzio e un'alternativa testuale
che li descrive.

## Prossimi passi

**Precedente:** [integrazione](../mcp-integration/README.md) ·
**Successiva:** [contesto esplicito](../mcp-root-contexts/README.md).
Per un ripasso sull'autorizzazione, consulta di nuovo la [lezione OAuth della Fase 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
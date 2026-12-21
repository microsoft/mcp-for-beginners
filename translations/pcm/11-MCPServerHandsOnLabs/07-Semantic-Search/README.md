# Integration wey use semantic search

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Di [provider and repository adapters](../../../../11-MCPServerHandsOnLabs/solution/retail.py) and
[ingestion command](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) na di source wey fit run for dis stage.
Allow 45–90 minutes, no count setup and cloud provisioning. Complete
[tool development](../06-Tools/README.md). Live ingestion and search need
di database from lab 04 and optional provider configuration from lab 03;
di adapter tests no need any of di services.

## Wetín you go learn

- Connect Azure OpenAI embeddings for Microsoft Foundry.
- Use pgvector cosine similarity.
- Build product search wey use natural language.
- Combine full-text and vector signals.
- Measure and make vector queries better.
- Generate recommendations from product similarity.

## Make ingestion and retrieval work well together

Embedding na numeric representation, no be document identifier or
permission. Compare vectors only if dem come from compatible
model/deployment settings and dimensions. Dis sample dey request 1536 dimensions
and dey store `vector(1536)`. Choose deployment wey support dat request;
no assume say dem compatible just because of di deployment name wey user choose.

Di app provider adapter dey use di resource endpoint plus
`/openai/v1/embeddings`. Di request `model` na di actual deployment name.
E dey get separate Entra access token for di provider and e no dey forward
MCP token. See di [official embeddings guide](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

No fallback dey to random vectors or rankings wey dem make up. HTTP failures na
errors wey you go see; dem go reject vectors wey no correct, no finite, zero, or wrong length.
Di injected provider test dey check di outgoing request and response shape,
but to check real deployment and identity, you need live call wit
correct credentials.

## Generate product vectors

Complete di [database setup](../04-Database/README.md) and
[provider configuration](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Check di descriptions before you send dem to any external provider. Di
records wey dey inside na synthetic; real catalog/customer data fit get extra
data residency and confidentiality requirements.

Give `INGEST_DATABASE_URL` only to di operator ingestion process, using
di separate restricted login wey inherit `mcp_ingest` from lab 04. E fit read
product descriptions and upsert embeddings under store-scoped policies, but e no fit
change sales or customer data. Dis one dey separate from di runtime login. Ingestion
no dey receive arbitrary text from MCP caller, and e no dey exposed as tool.

From `solution`, run:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Also give `DATABASE_URL` and `ALLOWED_STORES` as dem explain for di
[solution setup](../solution/README.md#run-against-real-dependencies), and
di provider settings from lab 03. Di ingestion program no get success banner:
if e exit normally, e don finish; if e fail, e go print error. Clear di
ingestion DSN from di terminal afterward with `Remove-Item Env:INGEST_DATABASE_URL`.

Ingestion dey scope every transaction by store, e call di real provider outside
di transaction, then e bind di returned vector as SQL value. E no dey
keep database transaction open while e dey wait for external embedding request.
If you run am again, e go update existing `(store_id, product_id)` embeddings.

Dis small lab dey use one configured deployment and no embedding cache. For
model migration, rebuild di vector corpus inside versioned table/index and
switch queries all at once; no mix old/and new vectors. A production cache key
must include tenant/data classification, model version, dimensions, and
normalized text, with bounded size, expiry, and invalidation.

## Compare semantic and hybrid retrieval

Call `search_products` through compatible host, like di optional
[VS Code setup](../09-VS-Code/README.md), with:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Na di tool arguments object be dis. Di tool dey check authorization **before**
e call di provider, so stores wey dem deny no go use provider work or
database reads. Di `client.py` supplied one dey show `sales_summary` only;
e no dey run dis search. If you no get compatible host, use di offline
provider and protocol tests instead; dem no dey test live search.

Semantic mode dey rank by `1 - cosine_distance`. Hybrid mode dey combine dat score
with PostgreSQL full-text rank, using sample weights wey dem set clearly, 0.7 and 0.3.
Those scores no be calibrated relevance probabilities, and di weights no be
optimum wey evidence don prove. A deterministic product ID tie-breaker dey make
ranking stable when scores equal.

Di fixed hybrid query dey put clarity and exact evaluation first for small dataset.
E no dey claim say HNSW candidate retrieval dey efficient. For bigger data, compare
tenant-filtered candidate sets, reciprocal-rank fusion, and exact baselines
before you change retrieval behavior. Reciprocal-rank fusion dey combine rankings
using each item position for di lists; recall dey measure how many relevant
items search dey find. Evaluate recall after RLS filtering.

## Recommend related products

`recommend_products(store_id, product_id, limit)` dey read di seed product vector
under di same store context, search for similar products, and leave out di seed.
Product ID from another store no go bypass RLS or di app store
check. If embeddings no dey, e go show clear errors.

Search dey return source product IDs, names, descriptions, and similarity. A host
fit use those facts as retrieval-augmented generation context, with citations
and instruction/data separation. Dis sample no dey invent chat-model
deployment or quietly send search results to second provider.

## Try am

Prepare small relevance set: query text, authorized store, expected products,
and items wey no relevant on purpose. Compare semantic and hybrid recall for
fixed limit, latency, and provider cost. Include empty results and store wey get
no vectors. No ever claim say you get these measurements from mocked provider responses.

Run di provider adapter tests from `solution` first:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Di tests suppose finish without failures; dem dey use injected provider.
After live ingestion, check vector count/and dimensions per store, then run search
using runtime role. Keep actual model/deployment/version and dates with
your measurements.

Check wetin you understand: if provider embeddings fail, search go return
error instead of results wey dem fabricate. To compare real relevance, you need
real vectors wey dem generate with compatible model and dimension settings.

## Wetín you don learn

Useful retrieval need compatible vectors, tenant isolation, and measured
relevance. [Before: tool development](../06-Tools/README.md) |
[Next: testing and debugging](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
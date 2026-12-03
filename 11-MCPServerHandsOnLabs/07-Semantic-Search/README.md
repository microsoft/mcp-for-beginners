# Semantic search integration

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
The [provider and repository adapters](../solution/retail.py) and
[ingestion command](../solution/ingest.py) are the runnable source for this stage.

## Learning objectives

- Integrate Azure OpenAI embeddings in Microsoft Foundry.
- Use pgvector cosine similarity.
- Build natural-language product search.
- Combine full-text and vector signals.
- Measure and optimize vector queries.
- Generate recommendations from product similarity.

## Keep ingestion and retrieval compatible

An embedding is a numeric representation, not a document identifier or a
permission. Compare vectors only when they were produced using compatible
model/deployment settings and dimensions. This sample requests 1536 dimensions
and stores `vector(1536)`. Select a deployment that supports that request;
don't infer compatibility from its user-chosen deployment name.

The app's provider adapter uses the resource endpoint plus
`/openai/v1/embeddings`. The request's `model` is the actual deployment name.
It obtains a separate Entra access token for the provider and doesn't forward
an MCP token. See the [official embeddings guide](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

There is no fallback to random vectors or made-up rankings. HTTP failures are
visible errors; malformed, non-finite, zero, or wrong-length vectors are rejected.
The injected provider test verifies the outgoing request and response shape,
but a real deployment/identity call remains **UNVERIFIED** without credentials.

## Generate product vectors

Complete the [database setup](../04-Database/README.md) and
[provider configuration](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Review the descriptions before sending them to any external provider. The
included records are synthetic; real catalog/customer data may have additional
data residency and confidentiality requirements.

Supply `INGEST_DATABASE_URL` only to the operator's ingestion process, using
the separate restricted login inheriting `mcp_ingest` from lab 04. It can read
product descriptions and upsert embeddings under store-scoped policies, not
modify sales or customer data. This is separate from the runtime login. Ingestion
doesn't receive arbitrary text from an MCP caller and isn't exposed as a tool.

From `solution`, run:

```powershell
.\.venv\Scripts\python.exe ingest.py
```

Ingestion scopes every transaction by store, calls the real provider outside
the transaction, then binds the returned vector as a SQL value. It doesn't
hold a database transaction open while waiting on an external embedding request.
Rerunning updates existing `(store_id, product_id)` embeddings.

The small lab uses one configured deployment and no embedding cache. For a
model migration, rebuild the vector corpus in a versioned table/index and
switch queries atomically; don't mix old/new vectors. A production cache key
must include tenant/data classification, model version, dimensions, and
normalized text, with bounded size, expiry, and invalidation.

## Compare semantic and hybrid retrieval

Call `search_products` through the official client or a compatible host with:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

This is the tool's arguments object. The tool checks authorization **before**
calling the provider, so denied stores consume neither provider work nor
database reads.

Semantic mode ranks by `1 - cosine_distance`. Hybrid mode combines that score
with PostgreSQL full-text rank using explicit sample weights, 0.7 and 0.3.
Those scores aren't calibrated relevance probabilities, and the weights aren't
an evidence-backed optimum. A deterministic product ID tie-breaker stabilizes
ranking for equal scores.

The fixed hybrid query favors clarity and exact evaluation on a small dataset.
It doesn't claim efficient HNSW candidate retrieval. For larger data, compare
tenant-filtered candidate sets, reciprocal-rank fusion, and exact baselines
before changing retrieval behavior. Evaluate recall after RLS filtering.

## Recommend related products

`recommend_products(store_id, product_id, limit)` reads the seed product vector
under the same store context, queries similar products, and excludes the seed.
A product ID from another store doesn't bypass RLS or the application's store
check. Missing embeddings are explicit errors.

Search returns source product IDs, names, descriptions, and similarity. A host
may use those facts as retrieval-augmented generation context, with citations
and instruction/data separation. This sample doesn't invent a chat-model
deployment or silently send search results to a second provider.

## Exercise

Prepare a small relevance set: query text, authorized store, expected products,
and deliberately irrelevant items. Compare semantic and hybrid recall at a
fixed limit, latency, and provider cost. Include empty results and a store with
no vectors. Never claim these measurements from mocked provider responses.

Use the [provider adapter tests](../solution/tests/test_embeddings.py) first.
After live ingestion, verify vector count/dimensions per store and run search
using the runtime role. Keep actual model/deployment/version and dates with
your measurements.

## What you learned

Useful retrieval requires compatible vectors, tenant isolation, and measured
relevance. Continue to [testing and debugging](../08-Testing/README.md).

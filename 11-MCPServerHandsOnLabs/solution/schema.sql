-- Apply once to a new, dedicated lab database as its owner, not the runtime user.
BEGIN;
CREATE EXTENSION IF NOT EXISTS vector;
CREATE ROLE mcp_reader NOLOGIN NOSUPERUSER NOBYPASSRLS;
CREATE ROLE mcp_ingest NOLOGIN NOSUPERUSER NOBYPASSRLS IN ROLE mcp_reader;
CREATE SCHEMA retail;
REVOKE ALL ON SCHEMA retail FROM PUBLIC;

CREATE TABLE retail.stores (
    store_id text PRIMARY KEY,
    name text NOT NULL
);
CREATE TABLE retail.products (
    store_id text REFERENCES retail.stores,
    product_id bigint,
    name text NOT NULL,
    description text NOT NULL,
    price numeric(12,2) NOT NULL CHECK (price >= 0),
    stock integer NOT NULL CHECK (stock >= 0),
    PRIMARY KEY (store_id, product_id)
);
CREATE TABLE retail.customers (
    store_id text REFERENCES retail.stores,
    customer_id bigint,
    display_name text NOT NULL,
    PRIMARY KEY (store_id, customer_id)
);
CREATE TABLE retail.sales (
    store_id text,
    sale_id bigint,
    customer_id bigint,
    sold_on date NOT NULL,
    PRIMARY KEY (store_id, sale_id),
    FOREIGN KEY (store_id, customer_id) REFERENCES retail.customers
);
CREATE TABLE retail.sale_items (
    store_id text,
    sale_id bigint,
    product_id bigint,
    quantity integer NOT NULL CHECK (quantity > 0),
    unit_price numeric(12,2) NOT NULL CHECK (unit_price >= 0),
    PRIMARY KEY (store_id, sale_id, product_id),
    FOREIGN KEY (store_id, sale_id) REFERENCES retail.sales,
    FOREIGN KEY (store_id, product_id) REFERENCES retail.products
);
CREATE TABLE retail.product_embeddings (
    store_id text,
    product_id bigint,
    embedding vector(1536) NOT NULL,
    PRIMARY KEY (store_id, product_id),
    FOREIGN KEY (store_id, product_id) REFERENCES retail.products
);
CREATE INDEX sales_store_date ON retail.sales (store_id, sold_on);
CREATE INDEX products_text ON retail.products USING gin (to_tsvector('english', description));
CREATE INDEX products_vectors ON retail.product_embeddings USING hnsw (embedding vector_cosine_ops);

-- FORCE also subjects the owner to policies; superusers and BYPASSRLS still bypass.
DO $$
DECLARE t text;
BEGIN
    FOREACH t IN ARRAY ARRAY['stores', 'products', 'customers', 'sales', 'sale_items', 'product_embeddings']
    LOOP
        EXECUTE format('ALTER TABLE retail.%I ENABLE ROW LEVEL SECURITY', t);
        EXECUTE format('ALTER TABLE retail.%I FORCE ROW LEVEL SECURITY', t);
        EXECUTE format(
            'CREATE POLICY store_isolation ON retail.%I FOR SELECT TO mcp_reader
             USING (store_id = nullif(current_setting(''app.store_id'', true), ''''))', t);
    END LOOP;
END $$;
GRANT USAGE ON SCHEMA retail TO mcp_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA retail TO mcp_reader;
GRANT INSERT, UPDATE ON retail.product_embeddings TO mcp_ingest;
CREATE POLICY embedding_insert ON retail.product_embeddings FOR INSERT TO mcp_ingest
    WITH CHECK (store_id = nullif(current_setting('app.store_id', true), ''));
CREATE POLICY embedding_update ON retail.product_embeddings FOR UPDATE TO mcp_ingest
    USING (store_id = nullif(current_setting('app.store_id', true), ''))
    WITH CHECK (store_id = nullif(current_setting('app.store_id', true), ''));
COMMIT;

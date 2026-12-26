CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(id),
    amount NUMERIC(10,2) NOT NULL,
    created_at DATE NOT NULL
);

INSERT INTO customers (name, city) VALUES
    ('Asha', 'Mumbai'), ('Ravi', 'Pune'), ('Meera', 'Delhi');

INSERT INTO orders (customer_id, amount, created_at) VALUES
    (1, 1200, '2026-10-05'), (1, 800, '2026-11-12'),
    (2, 450, '2026-11-20'), (3, 2300, '2026-12-01');

CREATE ROLE querymate_ro LOGIN PASSWORD 'readonlypassword';
GRANT CONNECT ON DATABASE querymate TO querymate_ro;
GRANT USAGE ON SCHEMA public TO querymate_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO querymate_ro;
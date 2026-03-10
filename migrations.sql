CREATE TABLE vendors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    contact VARCHAR(255),
    rating FLOAT
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    sku VARCHAR(100) UNIQUE,
    unit_price FLOAT NOT NULL,
    stock_level INT
);

CREATE TABLE purchase_orders (
    id SERIAL PRIMARY KEY,
    reference_no VARCHAR(100) UNIQUE,
    vendor_id INT REFERENCES vendors(id),
    total_amount FLOAT DEFAULT 0,
    status VARCHAR(50)
);
-- MySQL Initialization Script
-- Database untuk ERP transactional data

USE erp_data;

-- Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50) NOT NULL,
    order_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) NOT NULL DEFAULT 'pending',
    total_amount DECIMAL(15,2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'IDR',
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_orders_customer (customer_id),
    INDEX idx_orders_date (order_date DESC),
    INDEX idx_orders_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Products Table
CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(50) PRIMARY KEY,
    product_name VARCHAR(200) NOT NULL,
    category VARCHAR(100),
    unit VARCHAR(20),
    unit_price DECIMAL(15,2),
    description TEXT,
    status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_products_category (category),
    INDEX idx_products_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id VARCHAR(50) NOT NULL,
    product_id VARCHAR(50) NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(15,2) NOT NULL,
    total_price DECIMAL(15,2) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT,
    INDEX idx_order_items_order (order_id),
    INDEX idx_order_items_product (product_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Inventory Table
CREATE TABLE IF NOT EXISTS inventory (
    inventory_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id VARCHAR(50) NOT NULL,
    location VARCHAR(100) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE CASCADE,
    INDEX idx_inventory_product (product_id),
    INDEX idx_inventory_location (location),
    UNIQUE KEY idx_inventory_product_location (product_id, location)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Production Table
CREATE TABLE IF NOT EXISTS production (
    production_id VARCHAR(50) PRIMARY KEY,
    product_id VARCHAR(50) NOT NULL,
    quantity INT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME,
    status VARCHAR(20) NOT NULL DEFAULT 'in_progress',
    efficiency DECIMAL(5,2),
    location VARCHAR(100),
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT,
    INDEX idx_production_product (product_id),
    INDEX idx_production_start (start_time DESC),
    INDEX idx_production_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Customers Table
CREATE TABLE IF NOT EXISTS customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_name VARCHAR(200) NOT NULL,
    email VARCHAR(100),
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_customers_status (status),
    INDEX idx_customers_city (city)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert sample data
INSERT INTO products (product_id, product_name, category, unit, unit_price) VALUES
    ('PROD001', 'Widget A', 'Electronics', 'pcs', 100000),
    ('PROD002', 'Widget B', 'Electronics', 'pcs', 150000),
    ('PROD003', 'Component X', 'Parts', 'pcs', 50000),
    ('PROD004', 'Component Y', 'Parts', 'pcs', 75000)
ON DUPLICATE KEY UPDATE product_name=VALUES(product_name);

INSERT INTO customers (customer_id, customer_name, email, phone, city) VALUES
    ('CUST001', 'PT. Maju Jaya', 'maju@example.com', '081234567890', 'Jakarta'),
    ('CUST002', 'CV. Berkah Selalu', 'berkah@example.com', '081234567891', 'Surabaya'),
    ('CUST003', 'UD. Sejahtera', 'sejahtera@example.com', '081234567892', 'Bandung')
ON DUPLICATE KEY UPDATE customer_name=VALUES(customer_name);

INSERT INTO inventory (product_id, location, quantity) VALUES
    ('PROD001', 'warehouse_1', 100),
    ('PROD002', 'warehouse_1', 150),
    ('PROD003', 'warehouse_1', 200),
    ('PROD004', 'warehouse_1', 180)
ON DUPLICATE KEY UPDATE quantity=VALUES(quantity);

-- Insert sample orders
INSERT INTO orders (order_id, customer_id, order_date, status, total_amount) VALUES
    ('ORD001', 'CUST001', DATE_SUB(NOW(), INTERVAL 2 DAY), 'completed', 500000),
    ('ORD002', 'CUST002', DATE_SUB(NOW(), INTERVAL 1 DAY), 'processing', 750000),
    ('ORD003', 'CUST003', NOW(), 'pending', 300000)
ON DUPLICATE KEY UPDATE status=VALUES(status);

INSERT INTO order_items (order_id, product_id, quantity, unit_price, total_price) VALUES
    ('ORD001', 'PROD001', 5, 100000, 500000),
    ('ORD002', 'PROD002', 5, 150000, 750000),
    ('ORD003', 'PROD003', 6, 50000, 300000)
ON DUPLICATE KEY UPDATE quantity=VALUES(quantity);

COMMIT;

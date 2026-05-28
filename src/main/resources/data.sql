INSERT INTO categories(name) VALUES ('Electronics');
INSERT INTO categories(name) VALUES ('Accessories');
INSERT INTO categories(name) VALUES ('Office');

INSERT INTO users(user_name, password, role) VALUES ('admin1', 'Admin@123', 'ADMIN');
INSERT INTO users(user_name, password, role) VALUES ('customer1', 'Customer@123', 'CUSTOMER');

INSERT INTO products(product_name, sku, price, image_url, category, description, brand, stock_quantity)
VALUES ('Mechanical Keyboard', 'SKU-1001', 4999.00, 'keyboard.jpg', 'Electronics', 'RGB mechanical keyboard', 'KeyPro', 12);

INSERT INTO products(product_name, sku, price, image_url, category, description, brand, stock_quantity)
VALUES ('Wireless Mouse', 'SKU-1002', 1499.00, 'mouse.jpg', 'Accessories', 'Ergonomic wireless mouse', 'ClickMax', 4);

INSERT INTO products(product_name, sku, price, image_url, category, description, brand, stock_quantity)
VALUES ('Monitor Stand', 'SKU-1003', 2299.00, 'stand.jpg', 'Office', 'Wooden monitor stand', 'DeskCraft', 8);

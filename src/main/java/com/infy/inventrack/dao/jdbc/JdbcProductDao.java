package com.infy.inventrack.dao.jdbc;

import com.infy.inventrack.dao.ProductDao;
import com.infy.inventrack.db.ConnectionFactory;
import com.infy.inventrack.model.Product;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class JdbcProductDao implements ProductDao {
    private final ConnectionFactory connectionFactory;

    public JdbcProductDao(ConnectionFactory connectionFactory) {
        this.connectionFactory = connectionFactory;
    }

    @Override
    public boolean existsBySku(String sku) {
        String sql = "SELECT 1 FROM products WHERE sku = ?";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, sku);
            try (ResultSet resultSet = statement.executeQuery()) {
                return resultSet.next();
            }
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to check product existence", e);
        }
    }

    @Override
    public Product save(Product product) {
        String sql = "INSERT INTO products(product_name, sku, price, image_url, category, description, brand, stock_quantity) "
                + "VALUES (?, ?, ?, ?, ?, ?, ?, ?)";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            mapProduct(statement, product);
            statement.executeUpdate();
            try (ResultSet keys = statement.getGeneratedKeys()) {
                if (keys.next()) {
                    product.setProductId(keys.getInt(1));
                }
            }
            return product;
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to save product", e);
        }
    }

    @Override
    public Optional<Product> findBySku(String sku) {
        String sql = "SELECT product_id, product_name, sku, price, image_url, category, description, brand, stock_quantity "
                + "FROM products WHERE sku = ?";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, sku);
            try (ResultSet resultSet = statement.executeQuery()) {
                if (resultSet.next()) {
                    return Optional.of(readProduct(resultSet));
                }
                return Optional.empty();
            }
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to fetch product by sku", e);
        }
    }

    @Override
    public boolean update(Product product) {
        String sql = "UPDATE products SET product_name = ?, price = ?, image_url = ?, category = ?, description = ?, "
                + "brand = ?, stock_quantity = ? WHERE sku = ?";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, product.getProductName());
            statement.setDouble(2, product.getPrice());
            statement.setString(3, product.getImageUrl());
            statement.setString(4, product.getCategory());
            statement.setString(5, product.getDescription());
            statement.setString(6, product.getBrand());
            statement.setInt(7, product.getStockQuantity());
            statement.setString(8, product.getSku());
            return statement.executeUpdate() > 0;
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to update product", e);
        }
    }

    @Override
    public boolean deleteBySku(String sku) {
        String sql = "DELETE FROM products WHERE sku = ?";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, sku);
            return statement.executeUpdate() > 0;
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to delete product", e);
        }
    }

    @Override
    public List<Product> findAll() {
        String sql = "SELECT product_id, product_name, sku, price, image_url, category, description, brand, stock_quantity FROM products";
        List<Product> products = new ArrayList<Product>();
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql);
             ResultSet resultSet = statement.executeQuery()) {
            while (resultSet.next()) {
                products.add(readProduct(resultSet));
            }
            return products;
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to fetch products", e);
        }
    }

    private void mapProduct(PreparedStatement statement, Product product) throws SQLException {
        statement.setString(1, product.getProductName());
        statement.setString(2, product.getSku());
        statement.setDouble(3, product.getPrice());
        statement.setString(4, product.getImageUrl());
        statement.setString(5, product.getCategory());
        statement.setString(6, product.getDescription());
        statement.setString(7, product.getBrand());
        statement.setInt(8, product.getStockQuantity());
    }

    private Product readProduct(ResultSet resultSet) throws SQLException {
        return new Product(
                resultSet.getInt("product_id"),
                resultSet.getString("product_name"),
                resultSet.getString("sku"),
                resultSet.getDouble("price"),
                resultSet.getString("image_url"),
                resultSet.getString("category"),
                resultSet.getString("description"),
                resultSet.getString("brand"),
                resultSet.getInt("stock_quantity")
        );
    }
}

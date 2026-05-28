package com.infy.inventrack.dao;

import com.infy.inventrack.model.Product;

import java.util.List;
import java.util.Optional;

public interface ProductDao {
    boolean existsBySku(String sku);

    Product save(Product product);

    Optional<Product> findBySku(String sku);

    boolean update(Product product);

    boolean deleteBySku(String sku);

    List<Product> findAll();
}

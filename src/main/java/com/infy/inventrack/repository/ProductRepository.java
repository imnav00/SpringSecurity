package com.infy.inventrack.repository;

import com.infy.inventrack.entity.Product;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.Optional;

public interface ProductRepository extends JpaRepository<Product, Integer> {
    Optional<Product> findBySku(String sku);

    boolean existsBySku(String sku);
    long deleteBySku(String sku);
}

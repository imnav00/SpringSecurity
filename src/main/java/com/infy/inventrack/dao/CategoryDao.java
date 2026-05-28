package com.infy.inventrack.dao;

import com.infy.inventrack.model.Category;

import java.util.List;
import java.util.Optional;

public interface CategoryDao {
    Category save(Category category);

    Optional<Category> findByName(String name);

    List<Category> findAll();

    boolean update(Category category);

    boolean deleteByName(String name);
}

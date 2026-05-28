package com.infy.inventrack.controller;

import com.infy.inventrack.dto.CategoryRequest;
import com.infy.inventrack.dto.CategoryResponse;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.service.CategoryService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/categories")
public class CategoryController {
    private final CategoryService categoryService;

    public CategoryController(CategoryService categoryService) {
        this.categoryService = categoryService;
    }

    @PostMapping
    public ResponseEntity<String> createCategory(@Valid @RequestBody CategoryRequest request,
                                                 @RequestParam UserRole role) {
        return ResponseEntity.status(HttpStatus.CREATED).body(categoryService.createCategory(request, role));
    }

    @PutMapping("/{id}")
    public ResponseEntity<CategoryResponse> updateCategory(@PathVariable Integer id,
                                                           @Valid @RequestBody CategoryRequest request,
                                                           @RequestParam UserRole role) {
        return ResponseEntity.ok(categoryService.updateCategory(id, request, role));
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<String> deleteCategory(@PathVariable Integer id,
                                                 @RequestParam UserRole role) {
        return ResponseEntity.ok(categoryService.deleteCategory(id, role));
    }
}

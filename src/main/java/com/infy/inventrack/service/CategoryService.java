package com.infy.inventrack.service;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.dto.CategoryRequest;
import com.infy.inventrack.dto.CategoryResponse;
import com.infy.inventrack.entity.Category;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.exception.CategoryInUseException;
import com.infy.inventrack.exception.CategoryNotFoundException;
import com.infy.inventrack.exception.DuplicateResourceException;
import com.infy.inventrack.mapper.InventoryMapper;
import com.infy.inventrack.repository.CategoryRepository;
import com.infy.inventrack.repository.ProductRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class CategoryService {
    private final CategoryRepository categoryRepository;
    private final ProductRepository productRepository;
    private final AuthorizationService authorizationService;
    private final AuditService auditService;

    public CategoryService(CategoryRepository categoryRepository,
                           ProductRepository productRepository,
                           AuthorizationService authorizationService,
                           AuditService auditService) {
        this.categoryRepository = categoryRepository;
        this.productRepository = productRepository;
        this.authorizationService = authorizationService;
        this.auditService = auditService;
    }

    @Transactional
    public String createCategory(CategoryRequest request, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        if (categoryRepository.existsByNameIgnoreCase(request.getName())) {
            throw new DuplicateResourceException(InfyInvenTrackConstants.DUPLICATE_CATEGORY.value());
        }
        Category category = new Category();
        category.setName(request.getName().trim());
        Category saved = categoryRepository.save(category);
        auditService.log("CREATE", "CATEGORY", saved.getName(), null, "Category created");
        return InfyInvenTrackConstants.CATEGORY_CREATED.value();
    }

    @Transactional
    public CategoryResponse updateCategory(Integer id, CategoryRequest request, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        authorizationService.requirePositive(id, "id");
        if (categoryRepository.existsByNameIgnoreCase(request.getName())) {
            Category existingByName = categoryRepository.findByNameIgnoreCase(request.getName()).orElseThrow();
            if (!existingByName.getId().equals(id)) {
                throw new DuplicateResourceException(InfyInvenTrackConstants.DUPLICATE_CATEGORY.value());
            }
        }
        Category category = categoryRepository.findById(id)
                .orElseThrow(() -> new CategoryNotFoundException(InfyInvenTrackConstants.CATEGORY_NOT_FOUND.value()));
        category.setName(request.getName().trim());
        Category saved = categoryRepository.save(category);
        auditService.log("UPDATE", "CATEGORY", String.valueOf(saved.getId()), null, "Category updated");
        return InventoryMapper.toCategoryResponse(saved);
    }

    @Transactional
    public String deleteCategory(Integer id, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        authorizationService.requirePositive(id, "id");
        Category category = categoryRepository.findById(id)
                .orElseThrow(() -> new CategoryNotFoundException(InfyInvenTrackConstants.CATEGORY_NOT_FOUND.value()));
        boolean categoryInUse = productRepository.findAll().stream()
                .anyMatch(product -> product.getCategory().getId().equals(id));
        if (categoryInUse) {
            throw new CategoryInUseException(InfyInvenTrackConstants.CATEGORY_IN_USE.value());
        }
        categoryRepository.delete(category);
        auditService.log("DELETE", "CATEGORY", String.valueOf(id), null, "Category deleted");
        return InfyInvenTrackConstants.CATEGORY_DELETED.value();
    }
}

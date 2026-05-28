package com.infy.inventrack.service;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.dto.DescriptionUpdateRequest;
import com.infy.inventrack.dto.ProductRequest;
import com.infy.inventrack.dto.ProductResponse;
import com.infy.inventrack.entity.Category;
import com.infy.inventrack.entity.Product;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.exception.CategoryNotFoundException;
import com.infy.inventrack.exception.DuplicateResourceException;
import com.infy.inventrack.exception.ProductNotFoundException;
import com.infy.inventrack.exception.ValidationException;
import com.infy.inventrack.mapper.InventoryMapper;
import com.infy.inventrack.repository.CategoryRepository;
import com.infy.inventrack.repository.ProductRepository;
import org.springframework.cache.annotation.CacheEvict;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.Comparator;
import java.util.List;
import java.util.function.Predicate;
import java.util.stream.Collectors;

@Service
public class ProductService {
    private final ProductRepository productRepository;
    private final CategoryRepository categoryRepository;
    private final AuthorizationService authorizationService;
    private final AuditService auditService;

    public ProductService(
    		ProductRepository productRepository,
            CategoryRepository categoryRepository,
            AuthorizationService authorizationService,
            AuditService auditService) {
        this.productRepository = productRepository;
        this.categoryRepository = categoryRepository;
        this.authorizationService = authorizationService;
        this.auditService = auditService;
    }

    @Transactional
    public String createProduct(ProductRequest request, Integer userId, UserRole role) {
        authorizationService.validateUserAccess(userId, role, UserRole.ADMIN);
        if (productRepository.existsBySku(request.getSku())) {
            throw new DuplicateResourceException(InfyInvenTrackConstants.DUPLICATE_SKU.value());
        }
        Category category = findOrCreateCategory(request.getCategory());
        Product saved = productRepository.save(toProduct(request, category, new Product()));
        auditService.log("CREATE", "PRODUCT", saved.getSku(), userId, "Product created");
        return InfyInvenTrackConstants.PRODUCT_CREATED.value();
    }

    @Transactional(readOnly = true)
    @Cacheable(value = "productsBySku", key = "#sku")
    public ProductResponse getProductBySku(String sku, Integer userId, UserRole role) {
        authorizationService.requireNonBlank(sku, "sku");
        authorizationService.validateUserAccess(userId, role, UserRole.ADMIN, UserRole.CUSTOMER);
        Product product = findProduct(sku);
        auditService.log("READ", "PRODUCT", sku, userId, "Product retrieved");
        return InventoryMapper.toProductResponse(product);
    }

    @Transactional
    @CacheEvict(value = "productsBySku", key = "#sku")
    public String updateProduct(String sku, ProductRequest request, Integer userId, UserRole role) {
        authorizationService.requireNonBlank(sku, "sku");
        authorizationService.validateUserAccess(userId, role, UserRole.ADMIN);
        Product product = findProduct(sku);
        Category category = findCategory(request.getCategory());
        toProduct(request, category, product);
        productRepository.save(product);
        auditService.log("UPDATE", "PRODUCT", sku, userId, "Product updated");
        return InfyInvenTrackConstants.PRODUCT_UPDATED.value();
    }

    @Transactional
    @CacheEvict(value = "productsBySku", key = "#sku")
    public String deleteProduct(String sku, Integer userId, UserRole role) {
        authorizationService.requireNonBlank(sku, "sku");
        authorizationService.validateUserAccess(userId, role, UserRole.ADMIN);
        Product product = findProduct(sku);
        productRepository.delete(product);
        auditService.log("DELETE", "PRODUCT", sku, userId, "Product deleted");
        return InfyInvenTrackConstants.PRODUCT_DELETED.value();
    }

    public List<ProductResponse> searchProducts(String name, String category, BigDecimal minPrice, BigDecimal maxPrice,
                                                int page, int size, String sortBy, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN, UserRole.CUSTOMER);
        validateSearch(page, size, sortBy, minPrice, maxPrice, name, category);
        Predicate<Product> filters = product -> true;
        if (name != null) {
            String lowered = name.trim().toLowerCase();
            filters = filters.and(product -> product.getProductName().toLowerCase().contains(lowered));
        }
        if (category != null) {
            String lowered = category.trim().toLowerCase();
            filters = filters.and(product -> product.getCategory().getName().toLowerCase().contains(lowered));
        }
        if (minPrice != null) {
            filters = filters.and(product -> product.getPrice().compareTo(minPrice) >= 0);
        }
        if (maxPrice != null) {
            filters = filters.and(product -> product.getPrice().compareTo(maxPrice) <= 0);
        }
        return productRepository.findAll().stream()
                .filter(filters)
                .sorted(productComparator(sortBy))
                .skip((long) page * size)
                .limit(size)
                .map(InventoryMapper::toProductResponse)
                .collect(Collectors.toList());
    }

    public List<ProductResponse> findLowStockProducts(Integer threshold, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        if (threshold == null || threshold <= 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "threshold"));
        }
        return productRepository.findAll().stream()
                .filter(product -> product.getStockQuantity() < threshold)
                .map(InventoryMapper::toProductResponse)
                .collect(Collectors.toList());
    }

    public List<ProductResponse> findTopNExpensiveProducts(Integer n, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN, UserRole.CUSTOMER);
        if (n == null || n <= 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "n"));
        }
        return productRepository.findAll().stream()
                .sorted(Comparator.comparing(Product::getPrice).reversed())
                .limit(n)
                .map(InventoryMapper::toProductResponse)
                .collect(Collectors.toList());
    }

    @Transactional
    @CacheEvict(value = "productsBySku", key = "#sku")
    public String updateDescription(String sku, DescriptionUpdateRequest request, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        authorizationService.requireNonBlank(sku, "sku");
        Product product = findProduct(sku);
        product.setDescription(request.getDescription().trim());
        productRepository.save(product);
        auditService.log("UPDATE", "PRODUCT", sku, null, "Product description updated");
        return InfyInvenTrackConstants.DESCRIPTION_UPDATED.value();
    }

    private Product toProduct(ProductRequest request, Category category, Product product) {
        product.setProductName(request.getProductName().trim());
        product.setSku(request.getSku().trim());
        product.setPrice(request.getPrice());
        product.setImageUrl(request.getImageUrl().trim());
        product.setCategory(category);
        product.setDescription(request.getDescription());
        product.setBrand(request.getBrand().trim());
        product.setStockQuantity(request.getStockQuantity());
        return product;
    }

    private Product findProduct(String sku) {
        return productRepository.findBySku(sku)
                .orElseThrow(() -> new ProductNotFoundException(InfyInvenTrackConstants.PRODUCT_NOT_FOUND.value()));
    }

    private Category findCategory(String categoryName) {
        return categoryRepository.findByNameIgnoreCase(categoryName)
                .orElseThrow(() -> new CategoryNotFoundException(InfyInvenTrackConstants.CATEGORY_NOT_FOUND.value()));
    }

    private Category findOrCreateCategory(String categoryName) {
        String normalizedName = categoryName.trim();
        return categoryRepository.findByNameIgnoreCase(normalizedName)
                .orElseGet(() -> {
                    Category category = new Category();
                    category.setName(normalizedName);
                    return categoryRepository.save(category);
                });
    }

    private Comparator<Product> productComparator(String sortBy) {
        if ("price".equalsIgnoreCase(sortBy)) {
            return Comparator.comparing(Product::getPrice);
        }
        if ("name".equalsIgnoreCase(sortBy)) {
            return Comparator.comparing(Product::getProductName, String.CASE_INSENSITIVE_ORDER);
        }
        return Comparator.comparing((Product product) -> product.getCategory().getName(), String.CASE_INSENSITIVE_ORDER)
                .thenComparing(Product::getProductName, String.CASE_INSENSITIVE_ORDER);
    }

    private void validateSearch(int page, int size, String sortBy, BigDecimal minPrice, BigDecimal maxPrice,
                                String name, String category) {
        if (page < 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "page"));
        }
        if (size <= 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "size"));
        }
        if (sortBy == null || (!"category".equalsIgnoreCase(sortBy)
                && !"price".equalsIgnoreCase(sortBy)
                && !"name".equalsIgnoreCase(sortBy))) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "sortBy"));
        }
        if (name != null && name.trim().isEmpty()) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "name"));
        }
        if (category != null && category.trim().isEmpty()) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "category"));
        }
        if (minPrice != null && minPrice.compareTo(BigDecimal.ZERO) < 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "minPrice"));
        }
        if (maxPrice != null && maxPrice.compareTo(BigDecimal.ZERO) < 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "maxPrice"));
        }
    }
}

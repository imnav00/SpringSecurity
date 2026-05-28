package com.infy.inventrack.service;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.dto.InventoryResponse;
import com.infy.inventrack.entity.Product;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.exception.ProductNotFoundException;
import com.infy.inventrack.exception.ValidationException;
import com.infy.inventrack.mapper.InventoryMapper;
import com.infy.inventrack.repository.ProductRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;

@Service
public class InventoryService {
    private final ProductRepository productRepository;
    private final AuthorizationService authorizationService;
    private final AuditService auditService;

    public InventoryService(ProductRepository productRepository,
                            AuthorizationService authorizationService,
                            AuditService auditService) {
        this.productRepository = productRepository;
        this.authorizationService = authorizationService;
        this.auditService = auditService;
    }

    public InventoryResponse viewInventory(String sku, UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        authorizationService.requireNonBlank(sku, "sku");
        Product product = findProductBySku(sku);
        return InventoryMapper.toInventoryResponse(product);
    }

    @Transactional
    public synchronized String reserveStock(String sku, Integer quantity, Integer userId, UserRole role) {
        authorizationService.requireNonBlank(sku, "sku");
        authorizationService.validateUserAccess(userId, role, UserRole.CUSTOMER);
        if (quantity == null || quantity <= 0) {
            throw new ValidationException(String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), "quantity"));
        }
        Product product = findProductBySku(sku);
        if (product.getStockQuantity() < quantity) {
            return InfyInvenTrackConstants.INSUFFICIENT_STOCK.value();
        }
        product.setStockQuantity(product.getStockQuantity() - quantity);
        productRepository.save(product);
        auditService.log("RESERVE", "PRODUCT", sku, userId, "Reserved quantity " + quantity);
        return String.format(InfyInvenTrackConstants.STOCK_RESERVED.value(), quantity);
    }

    public double calculateTotalInventoryValue(UserRole role) {
        authorizationService.requireRole(role, UserRole.ADMIN);
        return productRepository.findAll().stream()
                .map(product -> product.getPrice().multiply(BigDecimal.valueOf(product.getStockQuantity())))
                .reduce(BigDecimal.ZERO, BigDecimal::add)
                .doubleValue();
    }

    private Product findProductBySku(String sku) {
        return productRepository.findBySku(sku)
                .orElseThrow(() -> new ProductNotFoundException(InfyInvenTrackConstants.PRODUCT_NOT_FOUND.value()));
    }
}

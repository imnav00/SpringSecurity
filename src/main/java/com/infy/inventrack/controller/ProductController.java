package com.infy.inventrack.controller;

import com.infy.inventrack.dto.DescriptionUpdateRequest;
import com.infy.inventrack.dto.InventoryResponse;
import com.infy.inventrack.dto.ProductRequest;
import com.infy.inventrack.dto.ProductResponse;
import com.infy.inventrack.dto.ReserveStockRequest;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.service.InventoryService;
import com.infy.inventrack.service.ProductService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PatchMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.math.BigDecimal;
import java.util.List;

@RestController
@Validated
@RequestMapping("/api/products")
public class ProductController {
    private final ProductService productService;
    private final InventoryService inventoryService;

    public ProductController(ProductService productService, InventoryService inventoryService) {
        this.productService = productService;
        this.inventoryService = inventoryService;
    }

    @PostMapping
    public ResponseEntity<String> createProduct(@Valid @RequestBody ProductRequest request,
                                                @RequestParam Integer userId,
                                                @RequestParam UserRole role) {
        return ResponseEntity.status(HttpStatus.CREATED)
                .body(productService.createProduct(request, userId, role));
    }

    @GetMapping("/{sku}")
    public ResponseEntity<ProductResponse> getProductBySku(@PathVariable String sku,
                                                           @RequestParam Integer userId,
                                                           @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.getProductBySku(sku, userId, role));
    }

    @PutMapping("/{sku}")
    public ResponseEntity<String> updateProduct(@PathVariable String sku,
                                                @Valid @RequestBody ProductRequest request,
                                                @RequestParam Integer userId,
                                                @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.updateProduct(sku, request, userId, role));
    }

    @DeleteMapping("/{sku}")
    public ResponseEntity<String> deleteProduct(@PathVariable String sku,
                                                @RequestParam Integer userId,
                                                @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.deleteProduct(sku, userId, role));
    }

    @GetMapping("/search")
    public ResponseEntity<List<ProductResponse>> searchProducts(@RequestParam(required = false) String name,
                                                                @RequestParam(required = false) String category,
                                                                @RequestParam(required = false) BigDecimal minPrice,
                                                                @RequestParam(required = false) BigDecimal maxPrice,
                                                                @RequestParam(defaultValue = "0") int page,
                                                                @RequestParam(defaultValue = "5") int size,
                                                                @RequestParam(defaultValue = "category") String sortBy,
                                                                @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.searchProducts(name, category, minPrice, maxPrice, page, size, sortBy, role));
    }

    @GetMapping("/{sku}/inventory")
    public ResponseEntity<InventoryResponse> viewInventory(@PathVariable String sku,
                                                           @RequestParam UserRole role) {
        return ResponseEntity.ok(inventoryService.viewInventory(sku, role));
    }

    @PostMapping("/{sku}/reserve")
    public ResponseEntity<String> reserveStock(@PathVariable String sku,
                                               @Valid @RequestBody ReserveStockRequest request,
                                               @RequestParam Integer userId,
                                               @RequestParam UserRole role) {
        return ResponseEntity.ok(inventoryService.reserveStock(sku, request.getQuantity(), userId, role));
    }

    @GetMapping("/inventory/value")
    public ResponseEntity<Double> calculateTotalInventoryValue(@RequestParam UserRole role) {
        return ResponseEntity.ok(inventoryService.calculateTotalInventoryValue(role));
    }

    @GetMapping("/low-stock")
    public ResponseEntity<List<ProductResponse>> lowStockProducts(@RequestParam Integer threshold,
                                                                  @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.findLowStockProducts(threshold, role));
    }

    @GetMapping("/top-expensive")
    public ResponseEntity<List<ProductResponse>> topExpensive(@RequestParam Integer n,
                                                              @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.findTopNExpensiveProducts(n, role));
    }

    @PatchMapping("/{sku}/description")
    public ResponseEntity<String> updateDescription(@PathVariable String sku,
                                                    @Valid @RequestBody DescriptionUpdateRequest request,
                                                    @RequestParam UserRole role) {
        return ResponseEntity.ok(productService.updateDescription(sku, request, role));
    }
}

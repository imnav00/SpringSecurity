package com.infy.inventrack.mapper;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.dto.CategoryResponse;
import com.infy.inventrack.dto.InventoryResponse;
import com.infy.inventrack.dto.ProductResponse;
import com.infy.inventrack.dto.UserResponse;
import com.infy.inventrack.entity.Category;
import com.infy.inventrack.entity.Product;
import com.infy.inventrack.entity.User;

public final class InventoryMapper {
    private InventoryMapper() {
    }

    public static ProductResponse toProductResponse(Product product) {
        ProductResponse response = new ProductResponse();
        response.setProductId(product.getProductId());
        response.setProductName(product.getProductName());
        response.setSku(product.getSku());
        response.setPrice(product.getPrice());
        response.setImageUrl(product.getImageUrl());
        response.setCategory(product.getCategory().getName());
        response.setDescription(product.getDescription());
        response.setBrand(product.getBrand());
        response.setStockQuantity(product.getStockQuantity());
        return response;
    }

    public static CategoryResponse toCategoryResponse(Category category) {
        CategoryResponse response = new CategoryResponse();
        response.setId(category.getId());
        response.setName(category.getName());
        return response;
    }

    public static UserResponse toUserResponse(User user) {
        UserResponse response = new UserResponse();
        response.setUserId(user.getUserId());
        response.setUserName(user.getUserName());
        response.setEmail(user.getEmail());
        response.setRole(user.getRole());
        return response;
    }

    public static InventoryResponse toInventoryResponse(Product product) {
        InventoryResponse response = new InventoryResponse();
        response.setSku(product.getSku());
        response.setStockQuantity(product.getStockQuantity());
        boolean lowStock = product.getStockQuantity() < 5;
        response.setLowStock(lowStock);
        response.setWarning(lowStock ? InfyInvenTrackConstants.LOW_STOCK.value() : null);
        return response;
    }
}

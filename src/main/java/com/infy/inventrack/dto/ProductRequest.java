package com.infy.inventrack.dto;

import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

import java.math.BigDecimal;

public class ProductRequest {
    @NotBlank(message = "Please provide a valid productName")
    @Size(min = 3, max = 100, message = "productName must be between 3 and 100 characters")
    private String productName;

    @NotBlank(message = "Please provide a valid sku")
    @Size(min = 3, max = 40, message = "sku must be between 3 and 40 characters")
    private String sku;

    @NotNull(message = "Please provide a valid price")
    @DecimalMin(value = "0.0", inclusive = false, message = "price must be greater than 0")
    private BigDecimal price;

    @NotBlank(message = "Please provide a valid imageUrl")
    @Pattern(regexp = "^(https?://).+", message = "imageUrl must be a valid URL")
    private String imageUrl;

    @NotBlank(message = "Please provide a valid category")
    private String category;

    @Size(max = 500, message = "description must not exceed 500 characters")
    private String description;

    @NotBlank(message = "Please provide a valid brand")
    @Size(min = 2, max = 50, message = "brand must be between 2 and 50 characters")
    private String brand;

    @NotNull(message = "Please provide a valid stockQuantity")
    @DecimalMin(value = "0", inclusive = true, message = "stockQuantity must be greater than or equal to 0")
    private Integer stockQuantity;

    public String getProductName() {
        return productName;
    }

    public void setProductName(String productName) {
        this.productName = productName;
    }

    public String getSku() {
        return sku;
    }

    public void setSku(String sku) {
        this.sku = sku;
    }

    public BigDecimal getPrice() {
        return price;
    }

    public void setPrice(BigDecimal price) {
        this.price = price;
    }

    public String getImageUrl() {
        return imageUrl;
    }

    public void setImageUrl(String imageUrl) {
        this.imageUrl = imageUrl;
    }

    public String getCategory() {
        return category;
    }

    public void setCategory(String category) {
        this.category = category;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public String getBrand() {
        return brand;
    }

    public void setBrand(String brand) {
        this.brand = brand;
    }

    public Integer getStockQuantity() {
        return stockQuantity;
    }

    public void setStockQuantity(Integer stockQuantity) {
        this.stockQuantity = stockQuantity;
    }
}

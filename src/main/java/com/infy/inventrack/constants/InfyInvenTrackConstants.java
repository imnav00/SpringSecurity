package com.infy.inventrack.constants;

public enum InfyInvenTrackConstants {
    INVALID_ATTRIBUTE("Please provide a valid %s"),
    PRODUCT_NOT_FOUND("Product not found"),
    CATEGORY_NOT_FOUND("Category not found"),
    USER_NOT_FOUND("User not found"),
    DUPLICATE_SKU("Conflict with existing SKU"),
    DUPLICATE_CATEGORY("Category already exists"),
    DUPLICATE_USERNAME("Username already exists"),
    CATEGORY_IN_USE("Category is in use and cannot be deleted"),
    UNAUTHORIZED("User is not authorized for this operation"),
    INSUFFICIENT_STOCK("409 - insufficient stock"),
    LOW_STOCK("Low Stock"),
    PRODUCT_CREATED("201 - Successfully created the product"),
    PRODUCT_UPDATED("200 - Update successfully completed"),
    PRODUCT_DELETED("200 - Deleted the product"),
    CATEGORY_CREATED("201 - Category created successfully"),
    CATEGORY_UPDATED("200 - Category updated successfully"),
    CATEGORY_DELETED("200 - Category deleted successfully"),
    USER_REGISTERED("201 - User registered successfully"),
    STOCK_RESERVED("200 - stock with [%d] is reserved"),
    DESCRIPTION_UPDATED("200 - Product description updated successfully");

    private final String value;

    InfyInvenTrackConstants(String value) {
        this.value = value;
    }

    public String value() {
        return value;
    }
}

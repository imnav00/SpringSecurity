package com.infy.inventrack.dto;

import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotNull;

public class ReserveStockRequest {
    @NotNull(message = "Please provide a valid quantity")
    @Min(value = 1, message = "quantity must be greater than 0")
    private Integer quantity;

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }
}

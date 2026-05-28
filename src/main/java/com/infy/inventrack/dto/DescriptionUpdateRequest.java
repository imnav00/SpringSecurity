package com.infy.inventrack.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public class DescriptionUpdateRequest {
    @NotBlank(message = "Please provide a valid description")
    @Size(max = 500, message = "description must not exceed 500 characters")
    private String description;

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }
}

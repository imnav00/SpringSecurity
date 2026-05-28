package com.infy.inventrack.dto;

import com.infy.inventrack.entity.UserRole;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

public class UserRegistrationRequest {
    @NotBlank(message = "Please provide a valid userName")
    @Size(min = 3, max = 50, message = "userName must be between 3 and 50 characters")
    private String userName;

    @NotBlank(message = "Please provide a valid email")
    @Email(message = "email must be a valid email format")
    private String email;

    @NotBlank(message = "Please provide a valid password")
    @Size(min = 8, message = "password must be at least 8 characters")
    @Pattern(
            regexp = "^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[^A-Za-z0-9]).{8,}$",
            message = "password must contain lowercase, uppercase, digit, and special character"
    )
    private String password;

    @NotNull(message = "Please provide a valid role")
    private UserRole role;

    public String getUserName() {
        return userName;
    }

    public void setUserName(String userName) {
        this.userName = userName;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public UserRole getRole() {
        return role;
    }

    public void setRole(UserRole role) {
        this.role = role;
    }
}

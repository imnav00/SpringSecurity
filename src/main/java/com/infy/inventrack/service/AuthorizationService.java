package com.infy.inventrack.service;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.entity.User;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.exception.UnauthorizedException;
import com.infy.inventrack.exception.UserNotFoundException;
import com.infy.inventrack.repository.UserRepository;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.Set;
import java.util.stream.Collectors;

@Service
public class AuthorizationService {
    private final UserRepository userRepository;

    public AuthorizationService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }

    public void requireRole(UserRole role, UserRole... allowedRoles) {
        Set<UserRole> allowed = Arrays.stream(allowedRoles).collect(Collectors.toSet());
        if (!allowed.contains(role)) {
            throw new UnauthorizedException(InfyInvenTrackConstants.UNAUTHORIZED.value());
        }
    }

    public User validateUserAccess(Integer userId, UserRole requestedRole, UserRole... allowedRoles) {
        requirePositive(userId, "userId");
        requireRole(requestedRole, allowedRoles);
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new UserNotFoundException(InfyInvenTrackConstants.USER_NOT_FOUND.value()));
        if (user.getRole() != requestedRole) {
            throw new UnauthorizedException(InfyInvenTrackConstants.UNAUTHORIZED.value());
        }
        return user;
    }

    public void requirePositive(Integer value, String fieldName) {
        if (value == null || value <= 0) {
            throw new com.infy.inventrack.exception.ValidationException(
                    String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), fieldName)
            );
        }
    }

    public void requireNonBlank(String value, String fieldName) {
        if (value == null || value.trim().isEmpty()) {
            throw new com.infy.inventrack.exception.ValidationException(
                    String.format(InfyInvenTrackConstants.INVALID_ATTRIBUTE.value(), fieldName)
            );
        }
    }
}

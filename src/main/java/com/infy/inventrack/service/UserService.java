package com.infy.inventrack.service;

import com.infy.inventrack.constants.InfyInvenTrackConstants;
import com.infy.inventrack.dto.UserRegistrationRequest;
import com.infy.inventrack.dto.UserResponse;
import com.infy.inventrack.entity.User;
import com.infy.inventrack.exception.DuplicateResourceException;
import com.infy.inventrack.mapper.InventoryMapper;
import com.infy.inventrack.repository.UserRepository;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class UserService {
    private final UserRepository userRepository;
    private final AuditService auditService;
    private final PasswordEncoder passwordEncoder;

    public UserService(UserRepository userRepository, AuditService auditService, PasswordEncoder passwordEncoder) {
        this.userRepository = userRepository;
        this.auditService = auditService;
        this.passwordEncoder = passwordEncoder;
    }

    @Transactional
    public UserResponse registerUser(UserRegistrationRequest request) {
        if (userRepository.existsByUserNameIgnoreCase(request.getUserName())) {
            throw new DuplicateResourceException(InfyInvenTrackConstants.DUPLICATE_USERNAME.value());
        }
        if (userRepository.existsByEmailIgnoreCase(request.getEmail())) {
            throw new DuplicateResourceException("Email already exists");
        }

        User user = new User();
        user.setUserName(request.getUserName());
        user.setEmail(request.getEmail());
        user.setPassword(passwordEncoder.encode(request.getPassword()));
        user.setRole(request.getRole());

        User saved = userRepository.save(user);
        auditService.log("CREATE", "USER", saved.getUserName(), saved.getUserId(), "User registered");
        return InventoryMapper.toUserResponse(saved);
    }
}

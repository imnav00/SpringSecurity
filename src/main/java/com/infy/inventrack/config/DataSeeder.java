package com.infy.inventrack.config;

import com.infy.inventrack.entity.Category;
import com.infy.inventrack.entity.Product;
import com.infy.inventrack.entity.User;
import com.infy.inventrack.entity.UserRole;
import com.infy.inventrack.repository.CategoryRepository;
import com.infy.inventrack.repository.ProductRepository;
import com.infy.inventrack.repository.UserRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.math.BigDecimal;
import java.util.Arrays;
import java.util.List;

@Configuration
public class DataSeeder {
    @Bean
    CommandLineRunner seedData(CategoryRepository categoryRepository,
                               ProductRepository productRepository,
                               UserRepository userRepository,
                               PasswordEncoder passwordEncoder) {
        return args -> {
            if (categoryRepository.count() == 0) {
                Category electronics = createCategory("Electronics");
                Category accessories = createCategory("Accessories");
                Category office = createCategory("Office");
                categoryRepository.saveAll(Arrays.asList(electronics, accessories, office));

                if (productRepository.count() == 0) {
                    productRepository.saveAll(List.of(
                            createProduct("Mechanical Keyboard", "SKU-1001", "https://example.com/keyboard.jpg",
                                    electronics, "RGB mechanical keyboard", "KeyPro", 4999.00, 12),
                            createProduct("Wireless Mouse", "SKU-1002", "https://example.com/mouse.jpg",
                                    accessories, "Ergonomic wireless mouse", "ClickMax", 1499.00, 4),
                            createProduct("Monitor Stand", "SKU-1003", "https://example.com/stand.jpg",
                                    office, "Wooden monitor stand", "DeskCraft", 2299.00, 8)
                    ));
                }
            }

            if (userRepository.count() == 0) {
                userRepository.save(createUser("admin1", "admin1@example.com", passwordEncoder.encode("Admin@123"), UserRole.ADMIN));
                userRepository.save(createUser("customer1", "customer1@example.com", passwordEncoder.encode("Customer@123"), UserRole.CUSTOMER));
            }
        };
    }

    private Category createCategory(String name) {
        Category category = new Category();
        category.setName(name);
        return category;
    }

    private Product createProduct(String name, String sku, String imageUrl, Category category, String description,
                                  String brand, double price, int stock) {
        Product product = new Product();
        product.setProductName(name);
        product.setSku(sku);
        product.setImageUrl(imageUrl);
        product.setCategory(category);
        product.setDescription(description);
        product.setBrand(brand);
        product.setPrice(BigDecimal.valueOf(price));
        product.setStockQuantity(stock);
        return product;
    }

    private User createUser(String userName, String email, String password, UserRole role) {
        User user = new User();
        user.setUserName(userName);
        user.setEmail(email);
        user.setPassword(password);
        user.setRole(role);
        return user;
    }
}

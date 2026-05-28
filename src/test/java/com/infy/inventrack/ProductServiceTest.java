package com.infy.inventrack;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.patch;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.httpBasic;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class ProductServiceTest extends BaseIntegrationTest {
    @Autowired
    private MockMvc mockMvc;

    @Test
    void shouldCreateProductForAdmin() throws Exception {
        String payload = """
                {
                  "productName": "Laptop Sleeve",
                  "sku": "SKU-2000",
                  "price": 1299.00,
                  "imageUrl": "https://example.com/sleeve.jpg",
                  "category": "Accessories",
                  "description": "Water-resistant sleeve",
                  "brand": "CarryNest",
                  "stockQuantity": 20
                }
                """;

        mockMvc.perform(post("/api/products")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("userId", "1")
                        .queryParam("role", "ADMIN")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(payload))
                .andExpect(status().isCreated());
    }

    @Test
    void shouldCreateMissingCategoryWhenAdminCreatesProduct() throws Exception {
        String payload = """
                {
                  "productName": "Standing Desk",
                  "sku": "SKU-NEW-CAT-1",
                  "price": 18999.00,
                  "imageUrl": "https://example.com/standing-desk.jpg",
                  "category": "Furniture",
                  "description": "Height adjustable desk",
                  "brand": "WorkWell",
                  "stockQuantity": 6
                }
                """;

        mockMvc.perform(post("/api/products")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("userId", "1")
                        .queryParam("role", "ADMIN")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(payload))
                .andExpect(status().isCreated());

        mockMvc.perform(get("/api/products/SKU-NEW-CAT-1")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("userId", "1")
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.category").value("Furniture"));
    }

    @Test
    void shouldReturnProductBySku() throws Exception {
        mockMvc.perform(get("/api/products/SKU-1001")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("userId", "1")
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.productName").value("Mechanical Keyboard"));
    }

    @Test
    void shouldInvalidateCacheOnDescriptionUpdate() throws Exception {
        String payload = """
                {
                  "description": "Updated cached description"
                }
                """;

        mockMvc.perform(patch("/api/products/SKU-1001/description")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("role", "ADMIN")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(payload))
                .andExpect(status().isOk());

        mockMvc.perform(get("/api/products/SKU-1001")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("userId", "1")
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.description").value("Updated cached description"));
    }
}

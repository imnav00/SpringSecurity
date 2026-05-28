package com.infy.inventrack;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.httpBasic;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class InventoryServiceTest extends BaseIntegrationTest {
    @Autowired
    private MockMvc mockMvc;

    @Test
    void shouldReserveStockWhenAvailable() throws Exception {
        mockMvc.perform(post("/api/products/SKU-1001/reserve")
                        .with(httpBasic("customer1", "Customer@123"))
                        .queryParam("userId", "2")
                        .queryParam("role", "CUSTOMER")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{\"quantity\":2}"))
                .andExpect(status().isOk());
    }

    @Test
    void shouldReturnLowStockInventoryView() throws Exception {
        mockMvc.perform(get("/api/products/SKU-1002/inventory")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.lowStock").value(true));
    }

    @Test
    void shouldCalculateTotalInventoryValue() throws Exception {
        mockMvc.perform(get("/api/products/inventory/value")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isOk());
    }
}

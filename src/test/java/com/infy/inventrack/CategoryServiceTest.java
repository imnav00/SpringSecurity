package com.infy.inventrack;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.httpBasic;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class CategoryServiceTest extends BaseIntegrationTest {
    @Autowired
    private MockMvc mockMvc;

    @Test
    void shouldCreateCategory() throws Exception {
        mockMvc.perform(post("/api/categories")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("role", "ADMIN")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{\"name\":\"Gaming\"}"))
                .andExpect(status().isCreated());
    }

    @Test
    void shouldPreventDeleteWhenCategoryInUse() throws Exception {
        mockMvc.perform(delete("/api/categories/1")
                        .with(httpBasic("admin1", "Admin@123"))
                        .queryParam("role", "ADMIN"))
                .andExpect(status().isConflict());
    }
}

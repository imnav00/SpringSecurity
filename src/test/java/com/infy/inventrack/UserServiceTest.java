package com.infy.inventrack;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class UserServiceTest extends BaseIntegrationTest {
    @Autowired
    private MockMvc mockMvc;

    @Test
    void shouldRegisterUserWithStrongPassword() throws Exception {
        String payload = """
                {
                  "userName": "newCustomer",
                  "email": "newcustomer@example.com",
                  "password": "Strong@123",
                  "role": "CUSTOMER"
                }
                """;

        mockMvc.perform(post("/api/users/register")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(payload))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.userName").value("newCustomer"));
    }

    @Test
    void shouldRejectWeakPassword() throws Exception {
        String payload = """
                {
                  "userName": "newCustomer2",
                  "email": "weak@example.com",
                  "password": "weakpass",
                  "role": "CUSTOMER"
                }
                """;

        mockMvc.perform(post("/api/users/register")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(payload))
                .andExpect(status().isBadRequest());
    }
}

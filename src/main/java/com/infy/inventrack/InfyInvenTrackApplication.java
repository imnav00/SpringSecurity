package com.infy.inventrack;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cache.annotation.EnableCaching;

@SpringBootApplication
@EnableCaching
public class InfyInvenTrackApplication {
    public static void main(String[] args) {
        SpringApplication.run(InfyInvenTrackApplication.class, args);
    }
}

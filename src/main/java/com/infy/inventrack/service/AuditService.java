package com.infy.inventrack.service;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

@Service
public class AuditService {
    private static final Logger LOGGER = LoggerFactory.getLogger(AuditService.class);

    public void log(String operation, String entityType, String entityKey, Integer userId, String message) {
        LOGGER.info("{} {} [{}] by user {}: {}", operation, entityType, entityKey, userId, message);
    }
}

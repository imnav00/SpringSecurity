package com.infy.inventrack.dao;

public interface AuditLogDao {
    void log(String operation, String entityType, String entityKey, int userId, String message);
}

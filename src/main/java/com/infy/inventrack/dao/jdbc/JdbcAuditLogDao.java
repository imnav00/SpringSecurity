package com.infy.inventrack.dao.jdbc;

import com.infy.inventrack.dao.AuditLogDao;
import com.infy.inventrack.db.ConnectionFactory;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;

public class JdbcAuditLogDao implements AuditLogDao {
    private final ConnectionFactory connectionFactory;

    public JdbcAuditLogDao(ConnectionFactory connectionFactory) {
        this.connectionFactory = connectionFactory;
    }

    @Override
    public void log(String operation, String entityType, String entityKey, int userId, String message) {
        String sql = "INSERT INTO audit_logs(operation, entity_type, entity_key, user_id, message) VALUES (?, ?, ?, ?, ?)";
        try (Connection connection = connectionFactory.getConnection();
             PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, operation);
            statement.setString(2, entityType);
            statement.setString(3, entityKey);
            statement.setInt(4, userId);
            statement.setString(5, message);
            statement.executeUpdate();
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to write audit log", e);
        }
    }
}

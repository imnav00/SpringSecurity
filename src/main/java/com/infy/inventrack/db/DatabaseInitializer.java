package com.infy.inventrack.db;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.sql.Connection;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.stream.Collectors;

public class DatabaseInitializer {
    private final ConnectionFactory connectionFactory;

    public DatabaseInitializer(ConnectionFactory connectionFactory) {
        this.connectionFactory = connectionFactory;
    }

    public void initializeSchema() {
        executeScript("schema.sql");
    }

    public void seedData() {
        executeScript("data.sql");
    }

    private void executeScript(String scriptName) {
        try (Connection connection = connectionFactory.getConnection();
             Statement statement = connection.createStatement()) {
            String sql = loadScript(scriptName);
            for (String command : sql.split(";")) {
                String trimmed = command.trim();
                if (!trimmed.isEmpty()) {
                    statement.execute(trimmed);
                }
            }
        } catch (SQLException e) {
            throw new IllegalStateException("Failed to execute SQL script " + scriptName, e);
        }
    }

    private String loadScript(String scriptName) {
        InputStream inputStream = getClass().getClassLoader().getResourceAsStream(scriptName);
        if (inputStream == null) {
            throw new IllegalStateException("SQL script not found: " + scriptName);
        }
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(inputStream, StandardCharsets.UTF_8))) {
            return reader.lines().collect(Collectors.joining("\n"));
        } catch (IOException e) {
            throw new IllegalStateException("Unable to read SQL script: " + scriptName, e);
        }
    }
}

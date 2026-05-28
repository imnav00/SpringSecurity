package com.infy.inventrack.dao;

import com.infy.inventrack.model.User;

import java.util.Optional;

public interface UserDao {
    boolean existsByUserName(String userName);

    User save(User user);

    Optional<User> findByUserName(String userName);
}

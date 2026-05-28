# Spring Boot API and Spring Data JPA Interview QBank

Focus: REST APIs, Spring Boot, Spring MVC, Spring Data JPA, Hibernate, transactions, validation, exception handling, performance, production debugging, and real-world design judgment.

Use this bank for Accenture / Java backend / Spring Boot interviews. For every answer, connect theory to a production example: request flow, database call, exception path, performance issue, or deployment behavior.

## API and Spring Boot Questions

### 1. Explain REST API.

Answer:
REST API exposes resources over HTTP using standard methods like GET, POST, PUT, PATCH, and DELETE. It should be stateless, use clear resource-based URLs, return proper HTTP status codes, and exchange data usually as JSON.

Follow-ups:
- What is statelessness?
- Difference between REST and SOAP?
- What makes an API production-ready?

Trap:
REST is not just "JSON over HTTP"; it includes resource modeling, HTTP semantics, status codes, cacheability, and stateless design.

### 2. What are common HTTP methods?

Answer:
- GET: retrieve data, should not modify state.
- POST: create resource or trigger non-idempotent operation.
- PUT: full update/replace resource.
- PATCH: partial update.
- DELETE: delete or deactivate resource.

Follow-ups:
- Which methods are idempotent?
- PUT vs PATCH?
- Can POST be used for search?

Trap:
GET should not change server state.

### 3. Explain idempotency.

Answer:
An operation is idempotent if calling it multiple times has the same final effect as calling it once. GET, PUT, and DELETE are generally idempotent. POST is usually not idempotent unless designed using an idempotency key.

Real example:
Payment or order creation should use idempotency keys to avoid duplicate records during client retries.

### 4. What are important HTTP status codes?

Answer:
- 200 OK: successful read/update.
- 201 Created: resource created.
- 204 No Content: successful delete/update without body.
- 400 Bad Request: invalid input.
- 401 Unauthorized: missing/invalid authentication.
- 403 Forbidden: authenticated but not allowed.
- 404 Not Found: resource does not exist.
- 409 Conflict: duplicate/state conflict.
- 500 Internal Server Error: unexpected server failure.

Trap:
Do not return 200 for failed business operations.

### 5. What is the difference between 401 and 403?

Answer:
401 means the request is not authenticated or token is invalid/expired. 403 means the user/client is authenticated but does not have permission to access the resource.

Real example:
Missing JWT token gives 401. Valid JWT without required role/scope gives 403.

### 6. How does a Spring Boot request flow work?

Answer:
Request reaches servlet container, passes through filters, then DispatcherServlet. DispatcherServlet finds the matching controller method, converts JSON to Java DTO using message converters, applies validation if `@Valid` is used, calls service layer, service calls repository/client, and response is converted back to JSON.

Follow-ups:
- What is DispatcherServlet?
- What are filters and interceptors?
- Where should business logic be placed?

Trap:
Controllers should not contain heavy business logic.

### 7. What is `@RestController`?

Answer:
`@RestController` combines `@Controller` and `@ResponseBody`. It tells Spring that methods return response data directly, usually JSON, instead of resolving a view.

Code:
```java
@RestController
@RequestMapping("/api/products")
class ProductController {
    @GetMapping("/{id}")
    ProductDto get(@PathVariable Long id) {
        return productService.get(id);
    }
}
```

### 8. `@RequestParam` vs `@PathVariable`?

Answer:
`@PathVariable` reads value from URL path. `@RequestParam` reads query parameters.

Example:
```java
@GetMapping("/users/{id}")
UserDto getUser(@PathVariable Long id) { ... }

@GetMapping("/users")
List<UserDto> search(@RequestParam String status) { ... }
```

Use path variable for resource identity and query param for filtering/sorting/pagination.

### 9. `@RequestBody` vs `@ResponseBody`?

Answer:
`@RequestBody` converts JSON request body into Java object. `@ResponseBody` converts Java return object into HTTP response body. In `@RestController`, `@ResponseBody` is applied automatically.

### 10. How do you validate request payload?

Answer:
Use Bean Validation annotations on DTO and `@Valid` in controller.

Code:
```java
class CreateUserRequest {
    @NotBlank
    private String name;

    @Email
    @NotBlank
    private String email;
}

@PostMapping
ResponseEntity<UserDto> create(@Valid @RequestBody CreateUserRequest request) {
    return ResponseEntity.status(HttpStatus.CREATED).body(service.create(request));
}
```

Trap:
Validation annotations do nothing at controller boundary if `@Valid` is missing.

### 11. How do you handle exceptions globally?

Answer:
Use `@ControllerAdvice` with `@ExceptionHandler` to return consistent error responses.

Code:
```java
@ControllerAdvice
class GlobalExceptionHandler {
    @ExceptionHandler(ResourceNotFoundException.class)
    ResponseEntity<ApiError> notFound(ResourceNotFoundException ex) {
        return ResponseEntity.status(HttpStatus.NOT_FOUND)
            .body(new ApiError("NOT_FOUND", ex.getMessage()));
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<ApiError> validation(MethodArgumentNotValidException ex) {
        return ResponseEntity.badRequest()
            .body(new ApiError("VALIDATION_ERROR", "Invalid request"));
    }
}
```

Trap:
Do not expose stack traces or SQL details in API responses.

### 12. What should a standard API error response contain?

Answer:
Useful fields:
- timestamp
- status
- error code
- message
- path
- correlation/request id
- field errors for validation

Example:
```json
{
  "code": "VALIDATION_ERROR",
  "message": "Invalid request",
  "path": "/api/users",
  "correlationId": "abc-123"
}
```

### 13. What is DTO and why use it?

Answer:
DTO means Data Transfer Object. It represents API input/output contract and avoids exposing internal entity structure directly.

Benefits:
- Protects database model.
- Avoids lazy-loading serialization issues.
- Allows validation specific to API.
- Prevents leaking sensitive fields.
- Keeps API stable even if entity changes.

Trap:
Returning JPA entities directly from API is risky in real projects.

### 14. Entity vs DTO vs Model?

Answer:
- Entity: persistence object mapped to DB table.
- DTO: API request/response object.
- Model: generic term; can mean domain model or view model depending on project.

Interview-safe answer:
"I keep entity for database mapping and DTO for API contract. Mapping happens in service/mapper layer."

### 15. How do you design a CRUD API?

Answer:
Resource: `/api/products`
- `GET /api/products`: list with pagination/filtering.
- `GET /api/products/{id}`: get one.
- `POST /api/products`: create.
- `PUT /api/products/{id}`: full update.
- `PATCH /api/products/{id}`: partial update.
- `DELETE /api/products/{id}`: delete or deactivate.

Real-world point:
In enterprise systems, DELETE often means soft delete due to audit and recovery needs.

### 16. How do you implement pagination?

Answer:
Use Spring Data `Pageable`.

Code:
```java
@GetMapping
Page<ProductDto> list(Pageable pageable) {
    return service.list(pageable);
}

interface ProductRepository extends JpaRepository<Product, Long> {
    Page<Product> findByStatus(String status, Pageable pageable);
}
```

Follow-ups:
- Page vs Slice?
- Offset pagination vs keyset pagination?
- Why pagination is important?

Trap:
Never return huge unbounded lists in production APIs.

### 17. Page vs Slice in Spring Data?

Answer:
`Page` includes total count and total pages, so Spring may execute count query. `Slice` only tells whether next slice exists, so it can be faster for large datasets.

Use:
- Page for UI needing total pages.
- Slice for infinite scroll or large data where total count is expensive.

### 18. How do you implement sorting?

Answer:
Use `Sort` or `Pageable`.

Code:
```java
PageRequest request = PageRequest.of(0, 20, Sort.by("createdAt").descending());
repository.findAll(request);
```

Real-world point:
Whitelist allowed sort fields if accepting sort input from clients.

### 19. What is API versioning?

Answer:
API versioning allows changes without breaking existing consumers.

Approaches:
- URI versioning: `/api/v1/users`
- Header versioning
- Query param versioning

Most common in enterprise:
URI versioning because it is simple and visible.

### 20. How do you secure REST APIs?

Answer:
Use HTTPS, authentication, authorization, input validation, token validation, proper CORS, rate limiting, safe error responses, and no sensitive data in logs.

In Spring:
Use Spring Security with JWT/OAuth2 resource server. Validate token signature, expiry, issuer, audience, roles/scopes.

### 21. What is CORS?

Answer:
CORS controls whether a browser frontend from one origin can call backend APIs from another origin.

Trap:
CORS is browser security. It does not secure backend APIs from Postman/curl/server-to-server calls.

### 22. How do you log API requests?

Answer:
Log method, path, status, time taken, correlation id, and sanitized business id if needed. Avoid logging passwords, tokens, PII, full request bodies with sensitive data.

Real-world point:
Use correlation id across microservices so one transaction can be traced end to end.

### 23. How do you troubleshoot slow APIs?

Answer:
Check:
- API latency logs
- database query time
- downstream API latency
- thread pool usage
- connection pool usage
- payload size
- serialization time
- recent deployment/config change

Trap:
Do not optimize Java code before finding the bottleneck.

### 24. How do you call another API from Spring Boot?

Answer:
Use `RestTemplate` in older projects or `WebClient` in newer/reactive style. Always configure timeouts, error handling, retries only for transient failures, and logs with correlation id.

Trap:
Never call downstream API without timeout.

### 25. What is difference between synchronous and asynchronous API communication?

Answer:
Synchronous means caller waits for response. Asynchronous means caller submits work/event and does not block until completion.

Use synchronous for immediate required response. Use async/messaging for long-running, decoupled, retryable workflows.

## Spring Data JPA and Hibernate Questions

### 26. What is JPA?

Answer:
JPA is a Java specification for object-relational mapping. It defines how Java objects are mapped to relational database tables. Hibernate is one implementation of JPA.

Trap:
JPA is specification; Hibernate is provider/implementation.

### 27. What is Spring Data JPA?

Answer:
Spring Data JPA simplifies JPA repository implementation. It provides repository interfaces like `JpaRepository`, query method generation, pagination, sorting, and integration with Spring transactions.

Code:
```java
interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
}
```

### 28. What is an entity?

Answer:
An entity is a Java class mapped to a database table using `@Entity`. It usually has a primary key annotated with `@Id`.

Code:
```java
@Entity
class Product {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
}
```

Trap:
Entity should have a no-args constructor for JPA.

### 29. What is `@Table`?

Answer:
`@Table` customizes table mapping, including table name, schema, indexes, and unique constraints.

Code:
```java
@Entity
@Table(name = "products",
       indexes = @Index(name = "idx_product_status", columnList = "status"))
class Product { ... }
```

### 30. `@Id` and `@GeneratedValue`?

Answer:
`@Id` marks primary key. `@GeneratedValue` tells JPA how the id is generated.

Common strategies:
- IDENTITY: DB auto-increment.
- SEQUENCE: DB sequence, common in Oracle/PostgreSQL.
- AUTO: provider chooses.

Trap:
Generation strategy can affect batching and performance.

### 31. What is `JpaRepository`?

Answer:
`JpaRepository` provides CRUD operations, pagination, sorting, batch operations, and flush methods.

Common methods:
- `findById`
- `findAll`
- `save`
- `deleteById`
- `existsById`
- `count`

### 32. `CrudRepository` vs `PagingAndSortingRepository` vs `JpaRepository`?

Answer:
- CrudRepository: basic CRUD.
- PagingAndSortingRepository: CRUD plus pagination/sorting.
- JpaRepository: JPA-specific features, flush, batch delete, paging/sorting.

In Spring Boot projects, `JpaRepository` is commonly used.

### 33. How does Spring Data query method work?

Answer:
Spring parses method names and creates queries automatically.

Examples:
```java
List<User> findByStatus(String status);
Optional<User> findByEmail(String email);
List<User> findByNameContainingIgnoreCase(String name);
List<User> findByStatusAndCity(String status, String city);
```

Trap:
Very long method names become unreadable; use `@Query` for complex queries.

### 34. What is `@Query`?

Answer:
`@Query` defines custom JPQL or native SQL query.

JPQL:
```java
@Query("select u from User u where u.status = :status")
List<User> findActive(@Param("status") String status);
```

Native:
```java
@Query(value = "select * from users where status = :status", nativeQuery = true)
List<User> findNative(@Param("status") String status);
```

Trap:
JPQL uses entity/class names and fields, not table/column names.

### 35. JPQL vs native SQL?

Answer:
JPQL works with entities and is database independent. Native SQL works directly with database tables/columns and supports DB-specific features.

Use JPQL for portability. Use native SQL for complex optimized queries or DB-specific functions.

### 36. What is persistence context?

Answer:
Persistence context is the first-level cache where managed entities are tracked by EntityManager during a transaction/session. Changes to managed entities are detected and synchronized with DB during flush/commit.

Real-world point:
If you load an entity inside a transaction and modify it, Hibernate can update it through dirty checking even without explicit save.

### 37. Entity lifecycle states?

Answer:
- Transient: new object, not associated with persistence context.
- Persistent/managed: associated with persistence context.
- Detached: was managed but context is closed.
- Removed: marked for deletion.

### 38. What is dirty checking?

Answer:
Hibernate tracks changes to managed entities. At flush/commit, it compares changes and generates SQL update automatically.

Example:
```java
@Transactional
public void updateName(Long id, String name) {
    User user = repository.findById(id).orElseThrow();
    user.setName(name);
}
```

No explicit `save` is required if entity is managed within transaction.

Trap:
Outside transaction or with detached entity, dirty checking may not work as expected.

### 39. What is first-level cache?

Answer:
First-level cache is associated with persistence context/session. Within same transaction, repeated lookup of same entity id may return cached entity without another SQL query.

Trap:
First-level cache is not shared across requests.

### 40. What is second-level cache?

Answer:
Second-level cache is optional and shared across sessions. It can cache entities/collections/query results depending on configuration.

Real-world point:
Use carefully. Wrong caching of frequently changing data can cause stale data issues.

### 41. What is lazy loading?

Answer:
Lazy loading delays fetching related data until it is accessed.

Example:
`@OneToMany(fetch = FetchType.LAZY)` loads child records only when collection is accessed.

Benefit:
Avoids unnecessary data loading.

Risk:
Can cause LazyInitializationException or N+1 query problem.

### 42. What is eager loading?

Answer:
Eager loading loads related data immediately with the parent.

Risk:
Can fetch too much data and slow APIs.

Interview-safe answer:
"Prefer LAZY by default and fetch required relationships explicitly per use case."

### 43. What is LazyInitializationException?

Answer:
It occurs when lazy association is accessed after persistence context/session is closed.

Common cause:
Returning entity directly from controller and JSON serialization accesses lazy field outside transaction.

Fix:
Use DTO projection, fetch join, entity graph, or query-specific fetch strategy.

### 44. What is N+1 query problem?

Answer:
N+1 happens when one query fetches parent records and then one additional query runs for each parent to fetch child data.

Example:
Fetch 100 orders, then access customer for each order, causing 101 queries.

Fix:
- fetch join
- entity graph
- batch fetching
- DTO projection
- custom query

### 45. How do you solve N+1 with fetch join?

Code:
```java
@Query("select o from Order o join fetch o.customer where o.status = :status")
List<Order> findWithCustomer(@Param("status") String status);
```

Trap:
Fetch join with pagination and collection relationships can create duplicate rows or memory pagination issues. Use carefully.

### 46. What is `@EntityGraph`?

Answer:
`@EntityGraph` defines which associations should be fetched for a query without hardcoding fetch join in JPQL.

Code:
```java
@EntityGraph(attributePaths = {"customer", "items"})
List<Order> findByStatus(String status);
```

Use it when fetch requirements vary by use case.

### 47. OneToOne, OneToMany, ManyToOne, ManyToMany?

Answer:
- OneToOne: one record associated with one record.
- OneToMany: one parent has many children.
- ManyToOne: many children belong to one parent.
- ManyToMany: many records linked to many records, usually via join table.

Real-world point:
Avoid ManyToMany directly in complex domains. Use explicit join entity when relationship has attributes.

### 48. Owning side in JPA relationship?

Answer:
Owning side controls the foreign key and updates relationship in DB. In bidirectional mapping, `mappedBy` marks inverse side.

Trap:
Updating only inverse side may not persist relationship change.

### 49. Cascade types?

Answer:
Cascade propagates operations from parent to child.

Common:
- PERSIST
- MERGE
- REMOVE
- REFRESH
- DETACH
- ALL

Trap:
Be careful with `CascadeType.REMOVE` on shared child entities. It can delete data unexpectedly.

### 50. Orphan removal?

Answer:
`orphanRemoval = true` deletes child record when it is removed from parent's collection.

Example:
If an OrderItem is removed from Order.items and orphanRemoval is true, the item row is deleted.

Trap:
Use only when child lifecycle truly belongs to parent.

### 51. What is `@Transactional`?

Answer:
`@Transactional` starts a transaction around a method. If method completes, transaction commits. If unchecked exception occurs, transaction rolls back by default.

Code:
```java
@Transactional
public OrderDto placeOrder(CreateOrderRequest request) {
    Order order = createOrder(request);
    paymentService.reserve(order);
    return mapper.toDto(order);
}
```

Trap:
Checked exceptions do not trigger rollback by default unless configured.

### 52. Transaction propagation?

Answer:
Propagation defines how a method behaves if a transaction already exists.

Common:
- REQUIRED: join existing or create new. Default.
- REQUIRES_NEW: suspend existing and create new transaction.
- SUPPORTS: use transaction if exists.
- MANDATORY: transaction must exist.
- NEVER: fail if transaction exists.

Real-world use:
Audit logging sometimes uses REQUIRES_NEW so audit can commit independently.

### 53. Transaction isolation?

Answer:
Isolation defines how concurrent transactions see each other's changes.

Problems:
- Dirty read
- Non-repeatable read
- Phantom read

Levels:
- READ_UNCOMMITTED
- READ_COMMITTED
- REPEATABLE_READ
- SERIALIZABLE

Trap:
Higher isolation improves consistency but can reduce concurrency.

### 54. Why does self-invocation break `@Transactional`?

Answer:
Spring transactions are applied through proxy. If one method inside a class calls another method in the same class, it bypasses the proxy, so `@Transactional` on the called method may not apply.

Fix:
Move method to another bean or call through proxy intentionally.

### 55. What is read-only transaction?

Answer:
`@Transactional(readOnly = true)` hints that method only reads data. It can optimize flush behavior and communicate intent.

Trap:
Do not perform writes inside read-only transactions.

### 56. `save()` vs `saveAndFlush()`?

Answer:
`save()` persists entity but SQL may execute later during flush/commit. `saveAndFlush()` immediately flushes changes to DB.

Use `saveAndFlush()` only when you need DB constraints/generated values checked immediately.

Trap:
Overusing flush hurts performance.

### 57. What is flush?

Answer:
Flush synchronizes persistence context changes to the database but does not commit transaction.

Commit includes flush and final commit.

### 58. How do you update an entity safely?

Answer:
Load existing entity, validate business rules, update allowed fields, rely on dirty checking or save.

Code:
```java
@Transactional
public UserDto update(Long id, UpdateUserRequest request) {
    User user = repository.findById(id)
        .orElseThrow(() -> new ResourceNotFoundException("User not found"));
    user.setName(request.getName());
    user.setStatus(request.getStatus());
    return mapper.toDto(user);
}
```

Trap:
Do not blindly map request over entity; it may overwrite fields with null or allow unauthorized field updates.

### 59. How do you implement partial update/PATCH?

Answer:
Only update fields present in request.

Code:
```java
if (request.getName() != null) {
    user.setName(request.getName());
}
if (request.getStatus() != null) {
    user.setStatus(request.getStatus());
}
```

Real-world point:
PATCH should be carefully designed to distinguish "field absent" vs "field explicitly set to null".

### 60. How do you implement soft delete?

Answer:
Add a status/deleted flag and filter active records.

Example:
```java
@Column(nullable = false)
private boolean deleted;
```

Repository:
```java
List<User> findByDeletedFalse();
```

Real-world point:
Soft delete supports audit and recovery but all queries must consistently exclude deleted records.

### 61. What is optimistic locking?

Answer:
Optimistic locking uses a version field to detect concurrent updates.

Code:
```java
@Version
private Long version;
```

If two users update same row, second commit fails with optimistic lock exception.

Use when conflicts are rare.

### 62. What is pessimistic locking?

Answer:
Pessimistic locking locks DB row during transaction so others cannot modify it until lock is released.

Code:
```java
@Lock(LockModeType.PESSIMISTIC_WRITE)
@Query("select a from Account a where a.id = :id")
Account findForUpdate(@Param("id") Long id);
```

Use when conflicts are frequent and correctness is critical.

Trap:
Can reduce throughput and cause deadlocks.

### 63. How do you handle duplicate record creation?

Answer:
Use database unique constraint plus application-level check. DB constraint is final protection because application checks can race.

Code:
```java
@Table(uniqueConstraints = @UniqueConstraint(columnNames = "email"))
```

On duplicate, map DB exception to 409 Conflict.

### 64. How do you write custom repository query for search?

Answer:
For simple search use derived methods or `@Query`. For dynamic optional filters use Specification/Criteria API or QueryDSL.

Example:
```java
@Query("""
select p from Product p
where (:status is null or p.status = :status)
and (:name is null or lower(p.name) like lower(concat('%', :name, '%')))
""")
Page<Product> search(String status, String name, Pageable pageable);
```

Trap:
Too many optional filters in one query can become hard to tune.

### 65. What are projections in Spring Data JPA?

Answer:
Projections fetch only required fields instead of full entity.

Interface projection:
```java
interface UserView {
    Long getId();
    String getName();
}

List<UserView> findByStatus(String status);
```

Benefit:
Less data fetched and safer API responses.

### 66. What is DTO projection?

Answer:
JPQL can directly create DTOs.

Code:
```java
@Query("select new com.app.UserDto(u.id, u.name) from User u where u.status = :status")
List<UserDto> findUserDtos(@Param("status") String status);
```

Trap:
Constructor package and parameter order must match.

### 67. How do you improve JPA query performance?

Answer:
Check:
- indexes
- query plan
- fetch strategy
- N+1 queries
- pagination
- selected columns
- unnecessary joins
- transaction size
- connection pool
- batching

Trap:
Do not solve every performance issue with eager loading.

### 68. How do indexes help?

Answer:
Indexes help database find rows faster for WHERE, JOIN, ORDER BY conditions. But indexes also cost storage and slow writes.

Real-world point:
Create indexes based on actual query patterns, not every column.

### 69. How do you identify slow queries?

Answer:
Use application logs, Hibernate SQL logs in lower env, database slow query log, APM tools, and execution plan.

In Spring Boot:
```properties
spring.jpa.show-sql=true
logging.level.org.hibernate.SQL=DEBUG
logging.level.org.hibernate.orm.jdbc.bind=TRACE
```

Trap:
Do not enable verbose SQL/bind logs in production without caution.

### 70. How do you avoid SQL injection?

Answer:
Use parameterized queries, repository methods, JPQL parameters, or prepared statements. Do not concatenate user input into SQL.

Bad:
```java
"select * from users where name = '" + name + "'"
```

Good:
```java
@Query("select u from User u where u.name = :name")
List<User> findByName(@Param("name") String name);
```

### 71. What is connection pooling?

Answer:
Connection pooling reuses DB connections instead of creating a new connection per request. Spring Boot commonly uses HikariCP.

Important settings:
- maximumPoolSize
- connectionTimeout
- idleTimeout
- maxLifetime

Trap:
Increasing pool size without fixing slow queries or leaks can overload DB.

### 72. What causes connection pool exhaustion?

Answer:
Common causes:
- slow queries
- connection leak
- long transactions
- too many concurrent requests
- downstream blocking while holding transaction
- pool size too small for workload

Real-world fix:
Find query/transaction holding connections too long before increasing pool.

### 73. What is database deadlock?

Answer:
Deadlock occurs when two transactions wait for each other's locks. DB aborts one transaction.

Prevention:
- consistent update order
- short transactions
- proper indexes
- avoid unnecessary locks
- retry deadlock-safe operations

### 74. What is batch insert/update?

Answer:
Batching groups multiple SQL statements to reduce DB round trips.

Hibernate config:
```properties
spring.jpa.properties.hibernate.jdbc.batch_size=50
spring.jpa.properties.hibernate.order_inserts=true
spring.jpa.properties.hibernate.order_updates=true
```

Trap:
GenerationType.IDENTITY can limit insert batching.

### 75. How do you test repository layer?

Answer:
Use `@DataJpaTest` for JPA slice testing.

Code:
```java
@DataJpaTest
class UserRepositoryTest {
    @Autowired UserRepository repository;

    @Test
    void findsByEmail() {
        repository.save(new User("a@test.com"));
        assertThat(repository.findByEmail("a@test.com")).isPresent();
    }
}
```

Use Testcontainers for real DB behavior when H2 is not enough.

## Scenario-Based API + JPA Questions

### 76. API returns 500 only for some records. What will you check?

Answer:
Check logs with request id, record id, stack trace, null fields, lazy loading, invalid enum, serialization issue, data mismatch, and recent code changes.

Common real causes:
- unexpected null
- enum value not handled
- lazy association serialization
- bad data in DB
- date/time parsing issue

### 77. API returns duplicate records. What could be wrong?

Answer:
Possible causes:
- join query causing row multiplication
- missing distinct
- many-to-many join issue
- duplicate data in table
- incorrect grouping logic
- pagination with fetch join on collection

Fix:
Analyze SQL and relationship mapping.

### 78. API is slow after adding a new field in response. Why?

Answer:
New field may trigger lazy loading for each row, causing N+1 queries. It may also require expensive calculation, extra downstream API call, or bigger payload.

Fix:
Use DTO query, fetch join, batch fetch, or precomputed field depending on need.

### 79. POST API creates duplicate records when user retries. How to fix?

Answer:
Use idempotency key, unique business constraint, or conditional creation logic. For critical operations, store request id and return same result for repeated request.

### 80. PUT API overwrites fields with null. Why?

Answer:
Request DTO may not include all fields, but mapper blindly copies nulls to entity.

Fix:
For PUT require full payload. For PATCH update only present fields. Use mapping rules carefully.

### 81. Delete API succeeds but record still appears in list. Why?

Answer:
Possible reasons:
- soft delete flag not filtered in list query
- transaction not committed
- cache stale
- read replica lag
- wrong environment/database
- delete endpoint deletes child but list reads parent

### 82. `findById` returns Optional. How should you handle it?

Answer:
Use `orElseThrow` and map to 404.

Code:
```java
User user = repository.findById(id)
    .orElseThrow(() -> new ResourceNotFoundException("User not found"));
```

Trap:
Do not call `get()` without checking Optional.

### 83. How do you design search API with many filters?

Answer:
Use query params and dynamic query building.

Example:
`GET /api/orders?status=OPEN&fromDate=2026-01-01&customerId=10&page=0&size=20`

Implementation options:
- Specifications
- Criteria API
- QueryDSL
- custom repository

Real-world point:
Index based on most common filter combinations.

### 84. How do you handle large file/data export API?

Answer:
Do not load all data into memory. Use streaming response, pagination/batching, async job, or generate file in background and provide download link.

Trap:
Returning huge list from JPA can cause memory issue and slow response.

### 85. How do you handle timezone in APIs and JPA?

Answer:
Use `Instant` or `OffsetDateTime` for timestamps. Store in UTC. Convert to user timezone only at boundary/UI if required.

Trap:
LocalDateTime without timezone clarity causes production bugs.

### 86. How do you handle enum fields?

Answer:
Use `@Enumerated(EnumType.STRING)` instead of ORDINAL.

Code:
```java
@Enumerated(EnumType.STRING)
private Status status;
```

Trap:
ORDINAL breaks if enum order changes.

### 87. How do you audit created/updated dates?

Answer:
Use Spring Data JPA auditing.

Code:
```java
@EnableJpaAuditing
class Config {}

@CreatedDate
private Instant createdAt;

@LastModifiedDate
private Instant updatedAt;
```

Also use `@CreatedBy` and `@LastModifiedBy` if user auditing is needed.

### 88. How do you prevent sensitive fields from API response?

Answer:
Use response DTOs that exclude sensitive fields. Do not rely only on `@JsonIgnore` on entity.

Examples:
Never return password hash, tokens, secret keys, internal flags, or PII unless required and authorized.

### 89. How do you handle validation that requires DB check?

Answer:
Do basic field validation in DTO using annotations. Do DB/business validation in service layer.

Example:
Check email uniqueness in service, but still enforce DB unique constraint.

### 90. How do you handle race condition during create/update?

Answer:
Use database constraints, transactions, optimistic locking, pessimistic locking, or idempotency keys depending on scenario.

Trap:
Application-level `existsByEmail` then `save` is not enough without DB constraint.

### 91. How do you expose relationship data in API?

Answer:
Use DTOs and decide exact shape.

Example:
Order response can include:
- customerId only
- customer summary
- full customer details

Do not expose entire entity graph blindly.

### 92. How do you design API response for list endpoints?

Answer:
Include data plus metadata.

Example:
```json
{
  "content": [],
  "page": 0,
  "size": 20,
  "totalElements": 150,
  "totalPages": 8
}
```

For very large data, use cursor/keyset pagination.

### 93. How do you handle backward compatibility?

Answer:
Do not remove or rename fields without versioning. Add optional fields safely. Keep old endpoints until consumers migrate.

Real-world point:
Breaking API contract can cause downstream production incidents.

### 94. How do you debug wrong data returned by API?

Answer:
Check:
- request params/path variables
- logged query parameters
- repository query
- generated SQL
- database data
- mapper logic
- timezone/conversion
- cache
- environment

### 95. How do you debug API works locally but fails in QA/prod?

Answer:
Compare:
- profile/config
- DB schema/data
- environment variables
- dependency versions
- network/firewall
- auth config
- external service URLs
- deployment artifact version

Trap:
Most environment issues are config/data differences, not code differences.

## Deep Insights To Keep In Mind During Interview

### 1. Always separate API contract from database model.

Real-world insight:
Entities are optimized for persistence. APIs are contracts for consumers. If you return entities directly, you risk leaking fields, triggering lazy loading, breaking consumers when DB model changes, and creating circular JSON problems.

Interview line:
"I prefer DTOs at API boundary and entities inside persistence layer."

### 2. Pagination is not optional in production.

Real-world insight:
An endpoint returning all rows may work in dev with 100 records but fail in production with 10 lakh records. It can cause memory pressure, slow DB queries, high network payload, and timeouts.

Interview line:
"For list APIs, I always think about pagination, sorting, filtering, and maximum page size."

### 3. Database constraints are the final defense.

Real-world insight:
Application-level validation can fail under concurrent requests. If email/order number/reference id must be unique, enforce it with a database unique constraint and handle duplicate exception cleanly.

Interview line:
"I validate in service for user-friendly error, but rely on DB constraint for correctness."

### 4. N+1 query is one of the most common JPA production problems.

Real-world insight:
Adding one field to response can accidentally trigger hundreds of SQL queries. This often happens when serializing entity relationships or mapping DTOs after fetching lazy associations.

Interview line:
"When API slows after relationship data is added, I check generated SQL and N+1 first."

### 5. Lazy is usually better by default, but fetch intentionally.

Real-world insight:
Eager loading looks convenient but can fetch huge object graphs. Lazy loading is safer if you explicitly fetch what each use case needs through DTO query, fetch join, or entity graph.

Interview line:
"I keep relationships lazy and design query per API use case."

### 6. Transactions should be short.

Real-world insight:
Long transactions hold DB connections and locks. Calling slow downstream APIs inside a DB transaction can exhaust connection pool and block other requests.

Interview line:
"I avoid holding transactions while doing slow external calls unless business consistency requires it."

### 7. `@Transactional` is proxy-based.

Real-world insight:
Self-invocation is a common trap. A method inside the same class calling another `@Transactional` method may bypass transaction behavior.

Interview line:
"I keep transactional boundaries at service methods called from outside the bean."

### 8. Do not blindly retry.

Real-world insight:
Retries help transient failures but can worsen incidents if downstream is already overloaded. Use timeout, limited retries, exponential backoff, and circuit breaker where needed.

Interview line:
"Retry must be bounded and only for retryable failures."

### 9. Use correlation IDs.

Real-world insight:
In microservices, one user request may pass through multiple services. Without correlation ID, debugging production issues becomes guesswork.

Interview line:
"For production support, correlation id in logs is essential."

### 10. Read errors from the root cause upward.

Real-world insight:
Spring stack traces are long. The real issue is often at the bottom: `Caused by`, SQL constraint, bean creation failure, missing property, or connection timeout.

Interview line:
"I scan the Caused by chain and match it with recent changes and environment config."

### 11. Do not expose internal errors.

Real-world insight:
Stack traces, SQL, table names, tokens, and internal service URLs should not go to API consumers. Log internally and return safe error response.

Interview line:
"Client gets safe message and error code; logs contain technical details with correlation id."

### 12. Soft delete needs discipline.

Real-world insight:
If soft delete is used, every query must consistently exclude deleted records unless admin/audit use case needs them.

Interview line:
"Soft delete is not just one flag; it affects query design and indexing."

### 13. Indexes should follow query patterns.

Real-world insight:
Adding indexes to every column is bad. Indexes speed reads but slow writes and consume storage. Composite indexes should match WHERE and ORDER BY patterns.

Interview line:
"I check actual query and execution plan before suggesting index."

### 14. H2 tests do not always match production DB.

Real-world insight:
H2 may behave differently from MySQL/PostgreSQL/Oracle for SQL syntax, constraints, dates, and locking. For critical repository logic, Testcontainers or real DB integration tests are better.

Interview line:
"H2 is useful for fast tests, but production-like DB testing is safer for complex queries."

### 15. Hidden test cases usually check edge cases.

Real-world insight:
In coding tests, visible tests check happy path. Hidden tests check nulls, empty lists, invalid ids, duplicate data, wrong status code, and exact JSON fields.

Interview line:
"I implement edge cases early: not found, invalid input, duplicate, empty result, and transaction failure."

### 16. Logs should help without leaking.

Real-world insight:
Log request id, endpoint, status, duration, and business reference id. Avoid logging full payloads containing PII, passwords, tokens, or secrets.

Interview line:
"Good logs reduce debugging time; unsafe logs create security risk."

### 17. Service layer is where business rules belong.

Real-world insight:
Putting business logic in controller makes testing and reuse difficult. Putting business rules in repository makes persistence layer too smart.

Interview line:
"Controller handles HTTP, service handles business logic, repository handles persistence."

### 18. Exact status codes matter.

Real-world insight:
APIs are consumed by systems, not only humans. Wrong status code can break retry logic, UI behavior, alerts, or downstream workflows.

Interview line:
"I treat status codes as part of the API contract."

### 19. Performance issues are often outside Java loops.

Real-world insight:
Most API slowness comes from DB queries, downstream calls, connection pools, payload size, serialization, or missing indexes rather than simple Java code.

Interview line:
"I measure before optimizing and check DB/downstream timings first."

### 20. The best interview answers include trade-offs.

Real-world insight:
There is rarely one perfect answer. Eager vs lazy, optimistic vs pessimistic locking, Page vs Slice, JPQL vs native query, sync vs async all depend on use case.

Interview line:
"My choice depends on data size, consistency need, traffic, and maintainability."

## Last-Minute Revision Lines

- "DTOs for API, entities for persistence."
- "Use `@Valid` for request validation and `@ControllerAdvice` for consistent errors."
- "Use 404 for missing resource, 409 for conflict, 400 for invalid request."
- "Prefer LAZY relationships and fetch intentionally."
- "N+1 is detected by checking generated SQL."
- "Use DB unique constraint for true uniqueness."
- "Keep transactions short and avoid slow external calls inside them."
- "Use optimistic locking with `@Version` for concurrent updates."
- "Never return huge unpaginated lists."
- "Do not expose stack traces or sensitive data in API response/logs."


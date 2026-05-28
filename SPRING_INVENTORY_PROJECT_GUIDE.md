# Spring Inventory Project Step-By-Step Guide

This document explains how to create a Spring Boot inventory management project from scratch.

The goal is to help a beginner build the project in the correct order, with small coding practices, dos and don'ts, and checkpoints at each stage. The existing codebase can be used only as a reference if you get stuck.

## 0. How To Use This Guide

For every step in this guide, follow this pattern:
- first understand the goal of the step
- then create only the files needed for that step
- then check the trap list before moving ahead
- then test that step before adding more complexity

This approach prevents a very common beginner problem:
- building 15 files quickly
- getting one startup error
- not knowing which step introduced the problem

Best practice:
- build in small vertical slices
- after each important step, run the application or tests once

## Quick Best-Practice Reference

Use these defaults unless there is a strong reason not to:

### Java data types
- `String` for names, sku, email, imageUrl, description
- `Integer` for IDs when nullability matters in JPA entities and DTOs
- `int` only when null should never be allowed and the value is guaranteed to exist
- `BigDecimal` for money like `price`
- `boolean` or `Boolean` for true/false values
- `LocalDateTime` for timestamps in responses or audit information
- `enum` for limited fixed choices like roles

### Collection choices
- `List<T>` when order matters or multiple items are returned
- `Set<T>` when uniqueness matters
- `Optional<T>` for repository lookups that may not exist

### Spring usage defaults
- constructor injection over field injection
- DTOs for API input/output
- entities only for persistence
- services for business logic
- repositories for database access
- `@Transactional` on service methods that modify data
- `@Valid` on incoming request bodies

### SQL and JPA choices
- `VARCHAR`-like fields for normal text columns
- unique constraint for business identifiers like SKU
- `DECIMAL` mapping through `BigDecimal` for prices
- `FetchType.LAZY` for relationships unless eager loading is clearly needed

Most common early mistake:
- choosing types based on what is fastest to type rather than what is safest for the business rule

## 1. Understand What You Are Building

Before creating files, be clear about the project scope.

This project is a Spring Boot REST application for:
- managing products
- managing categories
- managing users
- checking inventory
- reserving stock
- validating access based on role
- returning proper API responses
- handling errors in a consistent way

### Main business actors
- `ADMIN`
- `CUSTOMER`

### Main business objects
- `Product`
- `Category`
- `User`

### Main operations
- create product
- update product
- delete product
- search products
- check inventory
- reserve stock
- create category
- register user

Do this first:
- write the scope in 8-10 bullet points before coding
- decide what the API should do before deciding the annotations
- decide the fields for each entity before creating the database tables

Do not do this first:
- do not start with controller coding without understanding the data model
- do not jump directly into JPA annotations without identifying business rules

### Common traps at this step
- starting with HTTP endpoints before deciding what a product actually contains
- copying an ecommerce model from the internet that does not match your own project
- forgetting to define who can do what, which later makes authorization messy

### Best practices at this step
- write sample product/category/user records on paper first
- write 5-10 business rules before coding
- identify mandatory vs optional fields before deciding data types and validation

## 2. Plan The Project Layers

Create the project with clear layers from the start.

Use this structure:
- `controller` for REST endpoints
- `dto` for request and response payloads
- `entity` for database-mapped classes
- `repository` for Spring Data JPA repositories
- `service` for business logic
- `exception` for custom exceptions and global error handling
- `mapper` for entity-to-response conversion
- `config` for setup classes like seed data
- `constants` for reusable message constants

Why this matters:
- controllers stay small
- business logic stays testable
- persistence logic stays isolated
- code becomes easier to debug and extend

Good practice:
- one class should have one main responsibility
- if a controller is doing validation, database calls, and mapping, it is taking too much responsibility

### Common traps at this step
- creating a `util` package and putting unrelated logic there
- mixing DTO and entity classes in the same package
- making one huge service for the whole project

### Best practices at this step
- name packages by responsibility, not by convenience
- if a class becomes difficult to describe in one sentence, it may have too many responsibilities

## 3. Create The Project Skeleton

Create a Maven Spring Boot project.

### Basic setup
- language: Java
- build tool: Maven
- Java version: 17
- groupId: `com.infy`
- artifactId: something like `spring-inventory-capstone`
- package name: `com.infy.inventrack`

### Add these dependencies in `pom.xml`
- `spring-boot-starter-web`
- `spring-boot-starter-validation`
- `spring-boot-starter-data-jpa`
- `spring-boot-starter-cache`
- `mysql-connector-j`
- `springdoc-openapi-starter-webmvc-ui`
- `spring-boot-starter-test`
- `h2` for tests

### Why each dependency is used
- web: create REST APIs
- validation: validate incoming request payloads
- data-jpa: database access using repositories and entities
- cache: speed up repeated reads
- mysql: connect to MySQL in development
- springdoc: Swagger/OpenAPI documentation
- test: testing framework and MockMvc
- h2: lightweight in-memory database for tests

Small practice:
- keep only required dependencies
- do not add extra starters unless you know why they are needed

### Common traps at this step
- adding both JDBC and JPA starters without understanding the difference
- using an unsupported Java version with the Spring Boot version
- adding security starter accidentally and then getting blocked by login behavior you did not plan for

### Best practices at this step
- start with the smallest valid dependency set
- check that Spring Boot and Java versions are compatible
- prefer one persistence style at first, here `spring-boot-starter-data-jpa`

## 4. Create The Main Spring Boot Class

Create a main application class.

Example purpose:
- starts the Spring Boot application
- enables component scanning
- enables caching

What to use:
- `@SpringBootApplication`
- `@EnableCaching`

Small practice:
- keep this file minimal
- do not write business logic in the main class

### Common traps at this step
- putting seed logic, debug code, or object creation directly into the main method
- adding unrelated annotations without understanding them

### Best practices at this step
- keep the main class as an entry point only
- add enabling annotations only when a feature really needs them, such as caching

## 5. Configure The Application

Create `src/main/resources/application.properties`.

Add:
- application name
- server port
- context path
- datasource URL
- username
- password
- driver class
- JPA properties
- cache type
- Swagger paths

Typical config areas:
- server
- datasource
- JPA/Hibernate
- SQL init behavior
- cache
- API docs

Good practice:
- use a separate test profile for tests
- keep production-like credentials out of public repos
- prefer environment variables for sensitive values in real projects

Do not:
- do not hardcode real production passwords
- do not mix test DB config into the main application properties

### Common traps at this step
- wrong MySQL URL syntax
- wrong database port
- typo in datasource driver class
- forgetting context path and then calling the wrong API URL
- leaving `ddl-auto=update` in places where schema control should be stricter

### Best practices at this step
- verify properties one section at a time
- test DB connection before writing many endpoints
- use profile-specific files like `application-test.properties`
- in real systems, keep secrets outside source code

## 6. Design The Database Model First

Before writing controllers, define the data model.

### Category
Suggested fields:
- `id`
- `name`

### Product
Suggested fields:
- `productId`
- `productName`
- `sku`
- `price`
- `imageUrl`
- `category`
- `description`
- `brand`
- `stockQuantity`

### User
Suggested fields:
- `userId`
- `userName`
- `email`
- `password`
- `role`

### UserRole
Use an enum:
- `ADMIN`
- `CUSTOMER`

Why this step comes early:
- service rules depend on fields
- request DTOs depend on fields
- repository methods depend on fields
- controller endpoints depend on the operations supported by the model

Small practice:
- use meaningful field names
- keep naming consistent across entity, DTO, and API
- use singular class names like `Product`, not `Products`

### Common traps at this step
- using too many fields too early
- forgetting whether a field is required or optional
- naming one field `name` in entity and `productName` in DTO without reason

### Best practices at this step
- keep the first model small and clear
- use `sku` as a business identifier, not the database primary key
- decide now whether stock can ever be null; usually it should not

## 7. Create Entity Classes

Once the model is clear, create JPA entity classes in the `entity` package.

### Use annotations like
- `@Entity`
- `@Table`
- `@Id`
- `@GeneratedValue`
- `@Column`
- `@ManyToOne`
- `@JoinColumn`

### Important design choices
- `Product` belongs to one `Category`
- `sku` should be unique
- `price` should use `BigDecimal`
- column lengths should be reasonable
- nullable rules should match business requirements

Small coding practices:
- use `BigDecimal` for money
- do not use `double` for prices in the entity
- mark unique business identifiers like `sku` as unique
- set `nullable = false` where data must always exist
- keep relationships simple first

Do:
- define constraints close to the data model
- keep entity fields aligned with real business requirements

Don't:
- do not put response formatting logic inside entities
- do not expose entity classes directly from APIs just because they are easy to return

### Common traps at this step
- using `double` for prices
- using primitive `int` for fields that may be null before persistence
- forgetting `unique = true` for SKU
- setting relationships without understanding `LAZY` vs `EAGER`
- generating `toString`, `equals`, and `hashCode` blindly on JPA relationships and then causing recursion problems

### Best practices at this step
- use `Integer` for entity IDs because JPA-managed entities often start with null IDs
- use `BigDecimal` for price because money requires precision
- use `String` for SKU because it is an identifier, not a numeric quantity
- use `Integer` for stock quantity if using wrapper types consistently in entities and DTOs
- start with `FetchType.LAZY` for `@ManyToOne` unless eager loading is clearly required

## 8. Create Repository Interfaces

Create repository interfaces in the `repository` package.

Extend:
- `JpaRepository<EntityName, IdType>`

For example, create:
- `ProductRepository`
- `CategoryRepository`
- `UserRepository`

Useful methods to add:
- `findBySku`
- `existsBySku`
- `findByNameIgnoreCase`
- `findByEmail`

Why repositories are useful:
- Spring generates a lot of database logic automatically
- code stays cleaner than writing JDBC manually

Small practice:
- add only methods you actually need
- name repository methods clearly so Spring can derive the query
- return `Optional<T>` for lookups that may not exist

Do not:
- do not write service logic in repository interfaces
- do not fetch all rows unless the business case really needs it

### Common traps at this step
- writing too many repository methods before services exist
- creating repository methods with confusing names that Spring cannot derive correctly
- using `findAll()` everywhere and filtering in Java

### Best practices at this step
- add repository methods based on actual use cases
- prefer query derivation with clear names first
- move heavy filtering to the database when the dataset grows

## 9. Create DTO Classes

Create DTOs in the `dto` package.

Separate them into:
- request DTOs
- response DTOs
- error response DTO

### Request DTO examples
- `ProductRequest`
- `CategoryRequest`
- `ReserveStockRequest`
- `DescriptionUpdateRequest`
- `UserRegistrationRequest`

### Response DTO examples
- `ProductResponse`
- `CategoryResponse`
- `InventoryResponse`
- `UserResponse`
- `ErrorResponse`

Why DTOs are important:
- entities and APIs should not be tightly coupled
- request validation becomes cleaner
- response payloads stay controlled and stable

Small coding practices:
- request DTO contains only input fields
- response DTO contains only fields you want clients to see
- do not expose passwords in response DTOs
- use validation annotations in request DTOs

Useful validation annotations:
- `@NotBlank`
- `@NotNull`
- `@Positive`
- `@PositiveOrZero`
- `@Email`
- `@Size`
- `@Pattern`

### Common traps at this step
- reusing the entity as a request body to avoid creating DTOs
- exposing password fields in response DTOs
- forgetting validation annotations on incoming fields
- using `@NotBlank` on numeric fields

### Best practices at this step
- use `String` with `@NotBlank` for human-entered text
- use `BigDecimal` with `@NotNull` and positive checks for money input
- use `Integer` with `@NotNull` and `@Positive` or `@PositiveOrZero` for counts
- keep request DTOs independent from entity persistence concerns

## 10. Add Constants For Reusable Messages

Create a constants class or enum like `InfyInvenTrackConstants`.

Store:
- success messages
- validation messages
- not found messages
- authorization messages
- stock warning messages

Why this is helpful:
- avoids repeating raw strings
- makes changes easier later
- keeps service classes cleaner

Small practice:
- keep constants descriptive
- use one source of truth for repeated messages

Do not:
- do not scatter the same message string across 10 files

### Common traps at this step
- making constants so abstract that they become hard to understand
- storing values as constants even when they are used only once

### Best practices at this step
- centralize only repeated and meaningful messages
- use descriptive constant names tied to business meaning

## 11. Create Custom Exceptions

Create custom exceptions in the `exception` package.

Examples:
- `ProductNotFoundException`
- `CategoryNotFoundException`
- `UserNotFoundException`
- `DuplicateResourceException`
- `ValidationException`
- `UnauthorizedException`
- `CategoryInUseException`

Why custom exceptions are better:
- code becomes readable
- failures become intentional
- API error handling becomes consistent

Small practice:
- create specific exceptions for expected failures
- extend `RuntimeException` for service-layer business errors

Do not:
- do not throw plain `Exception`
- do not return error strings everywhere instead of using exceptions

### Common traps at this step
- creating too many exceptions with no clear difference
- throwing validation exceptions for not-found scenarios
- returning `null` instead of throwing a meaningful exception

### Best practices at this step
- create exception types based on business meaning
- keep the exception hierarchy simple
- use exception names that explain the failure clearly

## 12. Create A Global Exception Handler

Create a class with `@RestControllerAdvice`.

Handle:
- not found exceptions
- duplicate/conflict exceptions
- validation exceptions
- unauthorized exceptions
- generic unexpected exceptions

Return a structured `ErrorResponse` with fields like:
- timestamp
- status
- errorCode
- message
- path

Why this matters:
- every API gets consistent error JSON
- controller code stays clean
- debugging becomes easier

Small practice:
- map exceptions to correct HTTP status codes
- do not leak confusing internal details if not needed
- group similar exceptions into a shared handler when sensible

### Common traps at this step
- returning HTTP 500 for everything
- leaking raw stack-trace-like messages into the API response
- forgetting to handle DTO validation errors like `MethodArgumentNotValidException`

### Best practices at this step
- map validation problems to `400`
- map not found problems to `404`
- map conflict problems to `409`
- map authorization failures to `403` when access is denied
- keep the error response structure stable across all endpoints

## 13. Create A Mapper Utility

Create a mapper class like `InventoryMapper`.

Use it to convert:
- `Product` to `ProductResponse`
- `Category` to `CategoryResponse`
- `User` to `UserResponse`
- `Product` to `InventoryResponse`

Why this is needed:
- prevents mapping code from spreading everywhere
- keeps controllers and services easier to read

Small practice:
- keep mapper methods focused and predictable
- do not mix repository calls into mapper methods
- do not add business rules that belong in services

### Common traps at this step
- placing validation logic in mappers
- doing database lookups in mapper methods
- making mapper classes too smart

### Best practices at this step
- mappers should transform data, not decide business behavior
- keep mapping code deterministic and side-effect free

## 14. Build The Authorization Service

Create `AuthorizationService` as a shared service.

Responsibilities:
- check whether a role is allowed
- validate a positive `userId`
- validate non-blank values
- validate whether the user exists
- confirm that the requested role matches the stored user role

Why this is useful:
- authorization checks are repeated in many flows
- centralizing them reduces duplication

Small practice:
- create helper methods like `requireRole`, `requirePositive`, `requireNonBlank`
- reuse validation helpers instead of repeating the same `if` conditions in every service

Do not:
- do not repeat role validation logic in every controller method

### Common traps at this step
- trusting only the role passed in the request without cross-checking user data
- mixing validation, authorization, and repository fetching everywhere
- putting security logic only in controllers

### Best practices at this step
- centralize common authorization checks
- validate both role and user identity where your design requires it
- use helper methods for repeated input checks

## 15. Build The Business Services

This is the most important layer.

Create services such as:
- `ProductService`
- `CategoryService`
- `InventoryService`
- `UserService`
- `AuditService`

### ProductService should handle
- create product
- get product by SKU
- update product
- delete product
- search products
- low stock lookup
- top expensive products
- description update

### InventoryService should handle
- view inventory
- reserve stock
- calculate total inventory value

### CategoryService should handle
- create category
- list categories
- delete category with safety checks

### UserService should handle
- register user
- get user information

### AuditService should handle
- logging major actions

Good service-layer practices:
- validate inputs first
- authorize next
- fetch required data next
- apply business rule next
- save changes last
- return response/result

This order keeps the flow easy to reason about.

### Common traps at this step
- writing service methods that are 200 lines long
- validating after saving
- doing half the logic in controller and half in service
- mixing audit logic randomly through the method body

### Best practices at this step
- keep a clear flow: validate, authorize, fetch, apply rule, save, respond
- extract private helper methods for repeated steps
- make public service methods readable top-to-bottom

## 16. Add Transaction Management

Use `@Transactional` on service methods that modify data.

Use:
- normal `@Transactional` for create, update, delete, reserve
- `@Transactional(readOnly = true)` for read operations where helpful

Why:
- ensures data changes happen safely in one transaction
- keeps JPA session behavior predictable

Small practice:
- put transaction boundaries on service methods, not controllers

### Common traps at this step
- forgetting transactions on write operations
- marking every method transactional without thinking
- doing long external calls inside transactions

### Best practices at this step
- keep transactions around database work
- use `readOnly = true` for read-heavy methods where appropriate
- avoid doing unnecessary processing inside open transactions

## 17. Add Caching Carefully

Caching was enabled in this project.

Use:
- `@EnableCaching` in the application class
- `@Cacheable` for repeated read operations
- `@CacheEvict` when updates delete stale cache entries

In this project style:
- product lookup by SKU is a good caching candidate

Very important:
- if data changes, clear or refresh the cache

Do:
- cache data that is read often and changes less often

Don't:
- do not cache data blindly
- do not forget cache invalidation on update/delete

### Common traps at this step
- caching data that changes very frequently
- forgetting that updated data may still be served from cache
- using a cache key that is too broad or too narrow

### Best practices at this step
- cache only stable, repeated reads
- pair every `@Cacheable` write impact with the correct `@CacheEvict`
- test cache invalidation behavior explicitly

## 18. Create Controllers Only After Services Are Stable

Create controllers in the `controller` package.

Examples:
- `ProductController`
- `CategoryController`
- `UserController`

Use annotations like:
- `@RestController`
- `@RequestMapping`
- `@GetMapping`
- `@PostMapping`
- `@PutMapping`
- `@PatchMapping`
- `@DeleteMapping`
- `@RequestParam`
- `@PathVariable`
- `@RequestBody`
- `@Valid`

Controller responsibility should be limited to:
- receiving HTTP input
- calling service methods
- returning HTTP responses

Do:
- keep controller methods thin
- return `ResponseEntity` when status control matters

Don't:
- do not write business logic in controllers
- do not directly use repository calls in controllers
- do not map entities to responses in every endpoint by hand

### Common traps at this step
- putting validation and transformation code directly in endpoint methods
- writing huge controller methods because it feels quicker
- returning wrong status codes for create/update/delete operations

### Best practices at this step
- use `ResponseEntity` when status codes differ by use case
- keep endpoints readable and shallow
- let controllers orchestrate request/response, not business rules

## 19. Add Seed Data For Development

Create a config class like `DataSeeder`.

Use `CommandLineRunner` to insert starter data if tables are empty.

Good seed data includes:
- a few categories
- a few products
- one admin user
- one customer user

Why seed data helps:
- easier manual testing
- easier API demo
- easier test writing

Small practice:
- insert data only if tables are empty
- keep demo data realistic but minimal

Important caution:
- for learning projects this is fine
- for real production systems, seed logic should be more controlled

### Common traps at this step
- seed data inserting duplicates every startup
- using unrealistic sample data that hides validation problems
- storing insecure demo passwords and later forgetting they are not production-safe

### Best practices at this step
- insert seed data conditionally
- keep seed data small, clean, and believable
- make demo data help test real use cases

## 20. Add Swagger / OpenAPI Support

Since the project uses springdoc, expose API docs.

Useful result:
- automatic API documentation
- easier testing from browser UI

What to configure:
- API docs path
- Swagger UI path

Why it helps beginners:
- quickly understand available endpoints
- see request/response structures

### Common traps at this step
- expecting Swagger to fix bad API design
- forgetting the app context path and assuming docs URL is wrong

### Best practices at this step
- use Swagger to inspect and test, not to replace careful API design
- verify the exact docs path from properties

## 21. Create The Test Profile

Create `src/test/resources/application-test.properties`.

Use:
- H2 in-memory database
- test-only JPA settings
- test profile config

Why:
- tests should not depend on local MySQL state
- tests should run fast and predictably

Small practice:
- keep test data isolated
- avoid using the developer database for automated tests

### Common traps at this step
- tests accidentally pointing to local MySQL
- using the same schema behavior in tests and production without thinking
- forgetting to activate the test profile

### Best practices at this step
- always isolate tests from development data
- use H2 or another dedicated test database for fast runs
- make the test profile explicit with `@ActiveProfiles("test")`

## 22. Write Integration Tests

Create a base test class with:
- `@SpringBootTest`
- `@AutoConfigureMockMvc`
- `@ActiveProfiles("test")`

Then create focused test classes such as:
- product tests
- category tests
- inventory tests
- user tests

Test important flows:
- create product as admin
- get product by SKU
- reserve stock
- invalid access scenarios
- cache invalidation scenarios
- category creation
- user registration

Small test practices:
- one test should verify one behavior
- test both success and failure cases
- use readable method names
- keep test payloads small and realistic

Do:
- test API behavior, validation, and status codes

Don't:
- do not test only happy paths
- do not leave business-critical flows untested

### Common traps at this step
- writing tests after everything else and then skipping them due to time
- testing only that status is `200` without verifying response content
- not testing validation failures and forbidden access

### Best practices at this step
- test success, validation failure, not-found, and authorization scenarios
- verify response body fields, not just status code
- use readable sample payloads

## 23. Build In The Correct Coding Order

If building from scratch, follow this order:

1. Define scope and business rules.
2. Create Maven Spring Boot project.
3. Add dependencies.
4. Configure application properties.
5. Design entities and relationships.
6. Create enums and constants.
7. Create repositories.
8. Create request and response DTOs.
9. Create custom exceptions.
10. Create mapper class.
11. Build authorization helper service.
12. Build business services.
13. Add global exception handler.
14. Create controllers.
15. Add seed data.
16. Add caching.
17. Add Swagger support.
18. Create test profile.
19. Write integration tests.
20. Run the full test suite and manually test APIs.

This order works well because:
- low-level design is done before API exposure
- service logic becomes stable before controller wiring
- testing becomes easier because the layers are well separated

### Common traps in project order
- starting with frontend/API calls before backend rules are ready
- changing entities after DTOs, controllers, and tests are already built
- delaying test setup until the end

### Best practices in project order
- stabilize the model early
- expose APIs only after service rules are mostly clear
- keep refactoring small between stages

## 24. Small Coding Practices To Follow While Writing

These small habits make a big difference.

### Input handling
- trim string values before saving when appropriate
- reject null or blank required values
- reject invalid numeric values like negative quantity
- validate request DTOs with annotations

### Money and numbers
- use `BigDecimal` for price
- compare `BigDecimal` using `compareTo`

### Naming
- keep class names meaningful
- keep package names clean and predictable
- use method names that describe behavior

### Service design
- create small private helper methods like `findProduct`, `findCategory`, `validateSearch`
- avoid very long public methods when logic can be broken into smaller pieces

### Repository usage
- prefer targeted repository methods over unnecessary broad queries
- use `Optional` properly and convert absence into meaningful exceptions

### API design
- separate request DTOs from response DTOs
- return correct HTTP status codes
- keep error response format consistent

### Clean code
- do not repeat magic strings
- do not repeat the same validation block everywhere
- centralize reusable logic

### Frequent code-quality mistakes
- long methods with many nested `if` blocks
- inconsistent null handling
- using vague names like `data`, `value`, `obj`, `temp`
- mixing trimmed and untrimmed values in different places

### Best practices for code quality
- keep methods short enough to scan quickly
- use expressive variable names
- normalize input consistently
- prefer one clear way of validating the same kind of input across the project

## 25. Dos And Don'ts

### Do
- start with the domain model
- separate controller, service, repository, DTO, and entity responsibilities
- validate all inputs
- use custom exceptions for expected business errors
- keep controller methods small
- use constructor injection
- use `BigDecimal` for money
- write tests while building the project
- use a separate test configuration
- cache only when you understand cache invalidation
- return structured error responses

### Don't
- do not expose entity classes directly as public API contracts
- do not put business logic in controllers
- do not mix authorization checks randomly everywhere
- do not hardcode repeated messages across files
- do not store plain passwords in a real production project
- do not trust query parameters alone for real authentication
- do not fetch all records if the database should be filtering
- do not skip tests for core flows
- do not build everything in one class

### Data-type-specific advice summary
- use `BigDecimal` for `price`
- use `String` for `sku`, not `Long` or `Integer`
- use `Integer` for generated IDs in entity classes
- use `Integer` or `int` for stock counts based on whether null is allowed
- use `String` for descriptions and text fields with size validation
- use `enum` for fixed roles and states
- use `LocalDateTime` for API timestamps

## 26. Common Beginner Mistakes

Watch for these while building:

- creating controllers before understanding the service logic
- returning entities directly from API methods
- using `double` for money
- writing validation only in the frontend
- forgetting to handle not-found cases
- forgetting to evict cache after updates
- directly calling repositories from many places
- using generic exceptions for every problem
- coupling DTO names and entity names without thinking about API design
- not testing invalid inputs

### Typical runtime errors beginners hit
- `Whitelabel Error Page` because the wrong URL or context path is used
- datasource startup failure because MySQL is not running
- table creation/update issues because entity fields and DB constraints mismatch
- `LazyInitializationException` when trying to use lazy-loaded data outside the proper flow
- validation not triggering because `@Valid` was forgotten
- endpoint not found because of wrong `@RequestMapping`
- cached stale data because updates did not evict cache

## 27. If You Get Stuck, Check The Existing Code In This Order

Use the existing project only as a fallback reference.

Check in this order:
- application startup and config
- entity definitions
- repository method naming
- DTO structure
- service method flow
- controller endpoint mapping
- global exception handler
- test classes

When checking code, ask:
- which layer should this logic belong to
- is this validation a DTO concern or a business-rule concern
- should this be in a mapper instead of a controller
- does this need a custom exception
- should this operation be transactional

## 28. Final Build Checklist

Before calling the project complete, verify:
- application starts successfully
- database connects successfully
- tables are created/updated correctly
- seed data loads as expected
- Swagger UI opens
- create/read/update/delete APIs work
- inventory APIs work
- authorization rules work
- validation rules work
- exception responses are consistent
- tests pass

### Final pre-submission traps
- app works in Postman once, but tests are failing
- app works on one machine only because config is too local
- one endpoint works, but error cases are broken
- seeded data makes the app look fine, but create/update flows were not really tested

## 29. Suggested Learning Path For A Beginner

If you are new to Spring Boot, build it in this learning order:

1. Create entities and repositories.
2. Create simple service methods.
3. Add one controller endpoint.
4. Add validation.
5. Add exception handling.
6. Add DTO mapping.
7. Add remaining endpoints.
8. Add seed data.
9. Add tests.
10. Add caching and Swagger after the core is stable.

This helps because you learn the core application flow first, then add improvements.

## 30. Final Advice

When creating a project like this from scratch, think in layers and in sequence.

First understand the business.
Then model the data.
Then build services.
Then expose REST APIs.
Then add validation, exceptions, testing, and polish.

If you follow that order, the project stays understandable and much easier to debug.

If you get stuck, use the existing code as a reference, but try to first answer:
- what is the responsibility of this layer
- what input should be validated here
- what exception should be thrown here
- what response should the API return here

That way, you are not just copying code. You are learning how to build the project correctly.

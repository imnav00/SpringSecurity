# CGuideMax: Spring Inventory Project Step-By-Step Build Guide

This guide explains how to build the Spring inventory project from scratch.

This version is intentionally detailed. For each step, it tells you:
- which file to create
- what to code in that file
- why that code belongs there
- common traps and beginner mistakes
- best practices and data-type choices

Use the existing project only when you are stuck and need a reference.

## 1. Start With The Project Goal

Before creating any file, write down the purpose of the project.

This project is for:
- product management
- category management
- user registration and role handling
- inventory viewing
- stock reservation
- validation
- exception handling
- REST APIs
- testing

### Files to create now
- no code files yet
- optionally a rough planning note for yourself

### What to define now
- what entities exist
- what each user role can do
- which operations the API should support
- what data is mandatory

### Why this is done before code
- if you skip planning, your entities, DTOs, and services will keep changing
- most beginner confusion starts because they code endpoints before understanding business rules

### Traps
- starting with controllers
- deciding fields randomly as you code
- not deciding admin vs customer permissions early

### Best practices
- decide required fields first
- decide API operations before writing annotations
- keep the first version small and understandable

## 2. Create The Maven Spring Boot Project

Create the base project structure.

### File to create
- [`pom.xml`](C:\Users\imnav\OneDrive\Documents\New project\pom.xml)

### What to code in `pom.xml`
- Spring Boot parent
- project coordinates
- Java version
- required dependencies
- Spring Boot Maven plugin

### Dependencies to add
- `spring-boot-starter-web`
- `spring-boot-starter-validation`
- `spring-boot-starter-data-jpa`
- `spring-boot-starter-cache`
- `mysql-connector-j`
- `springdoc-openapi-starter-webmvc-ui`//remaining
- `spring-boot-starter-test`
- `h2` as test scope

### Why `pom.xml` is done here
- Maven controls the whole build
- dependencies must exist before Spring Boot classes, tests, JPA, or Swagger can work

### Traps
- using incompatible Java and Spring Boot versions
- adding too many starters
- mixing JPA and other persistence styles before understanding the need

### Best practices
- start with the minimum useful dependency set
- prefer Java 17 for this project setup
- keep versions centralized when possible

## 3. Create The Main Application Class

Create the Spring Boot entry point.

### File to create
- [`src/main/java/com/infy/inventrack/InfyInvenTrackApplication.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\InfyInvenTrackApplication.java)

### What to code there
- `@SpringBootApplication`
- `@EnableCaching`
- `main` method calling `SpringApplication.run(...)`

### Why this file exists
- this is the application bootstrap file
- Spring Boot starts scanning components from this package
- caching is enabled here because it is application-wide behavior

### Context
- do not put business logic here
- do not create repositories or entities manually here

### Traps
- putting setup logic in `main`
- adding random annotations you do not understand

### Best practices
- keep this file minimal
- only use it to start the app and enable top-level framework features

## 4. Add Application Configuration

Create the main runtime configuration file.

### File to create
- [`src/main/resources/application.properties`](C:\Users\imnav\OneDrive\Documents\New project\src\main\resources\application.properties)

### What to code there
- application name
- server port
- context path
- MySQL datasource URL
- username and password
- driver class
- JPA settings
- SQL init behavior
- cache type
- OpenAPI/Swagger paths

### Why this file is used
- Spring Boot reads configuration from here
- database, server, and framework behavior should not be hardcoded in Java classes

### Context
- infrastructure settings belong in config files, not in controllers or services
- this separation makes the app easier to run in different environments

### Traps
- wrong datasource URL
- wrong MySQL port
- forgetting the context path and then calling wrong endpoint URLs
- exposing real secrets in source code

### Best practices
- use separate config for tests
- keep environment-specific values outside code in real projects
- verify DB settings early before writing many features

## 5. Create Packages Before Writing Classes

Set up the package structure so responsibilities stay clear.

### Packages to create
- `controller`
- `dto`
- `entity`
- `repository`
- `service`
- `exception`
- `mapper`
- `config`
- `constants`

### Why this is done now
- package structure influences how you think about responsibilities
- it prevents dumping everything into one package

### Context
- package design is not just organization, it is architectural guidance
- a good package structure reduces bad coding habits later

### Traps
- creating a `util` package and putting everything there
- mixing DTOs and entities in the same place

### Best practices
- organize by responsibility
- keep package naming stable from the start

## 6. Create The Role Enum First

Create the fixed role choices before user logic.

### File to create
- [`src/main/java/com/infy/inventrack/entity/UserRole.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\entity\UserRole.java)

### What to code there
- enum values:
- `ADMIN`
- `CUSTOMER`

### Why this file is created early
- role-based checks depend on it
- user entity depends on it
- controllers and services will refer to it

### Context
- fixed choices belong in an enum because the values are limited and controlled

### Best practice data type
- use `enum`, not raw strings, for fixed system roles

### Traps
- storing roles as free text everywhere
- inconsistent role spellings like `admin`, `Admin`, `ADMIN`

## 7. Create The Entity Classes

Model the database-backed business objects.

### Files to create
- [`src/main/java/com/infy/inventrack/entity/Category.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\entity\Category.java)
- [`src/main/java/com/infy/inventrack/entity/Product.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\entity\Product.java)
- [`src/main/java/com/infy/inventrack/entity/User.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\entity\User.java)

### What to code in `Category.java`
- `@Entity`
- `@Table`
- `id`
- `name`
- getters/setters

### Why it exists
- category is a domain object and database table
- product records will reference category

### What to code in `Product.java`
- `@Entity`
- `@Table`
- `productId`
- `productName`
- `sku`
- `price`
- `imageUrl`
- `category`
- `description`
- `brand`
- `stockQuantity`
- getters/setters
- relationship to category

### Why it exists
- product is the main business entity in the inventory system
- it stores the stock and pricing information

### What to code in `User.java`
- `@Entity`
- `@Table`
- `userId`
- `userName`
- `email`
- `password`
- `role`
- getters/setters

### Why it exists
- user identity and role validation depend on this persisted model

### Context for why entities are done now
- DTOs, repositories, and services all depend on the domain model
- if entities are unclear, everything above them becomes unstable

### Best-practice data types
- `Integer` for generated IDs in entities
- `String` for `sku`
- `BigDecimal` for `price`
- `Integer` for `stockQuantity`
- `String` for text fields
- `UserRole` enum for `role`

### Traps
- using `double` for money
- forgetting `unique = true` on SKU
- making nullable fields that should be mandatory
- using primitive `int` for entity IDs

### Best practices
- use `BigDecimal` for money
- use constraints like `nullable = false` for required fields
- keep JPA relationships simple at first
- prefer `FetchType.LAZY` on relationships like category mapping

## 8. Create The Repository Interfaces

Once entities exist, create data access interfaces.

### Files to create
- [`src/main/java/com/infy/inventrack/repository/CategoryRepository.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\repository\CategoryRepository.java)
- [`src/main/java/com/infy/inventrack/repository/ProductRepository.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\repository\ProductRepository.java)
- [`src/main/java/com/infy/inventrack/repository/UserRepository.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\repository\UserRepository.java)

### What to code in each repository
- extend `JpaRepository`

### Product repository methods
- `findBySku`
- `existsBySku`
- optionally `deleteBySku`

### Category repository methods
- `findByNameIgnoreCase`

### User repository methods
- normal `findById`
- optionally `findByEmail`

### Why repositories are created here
- repositories depend on entities
- services will depend on repositories
- repository method names represent data access contracts

### Context
- repository is the persistence layer
- it should not contain business rules

### Traps
- using `findAll()` everywhere and filtering in memory
- creating repository methods before knowing the use case

### Best practices
- add only the queries needed by services
- return `Optional<T>` when absence is valid

## 9. Create Reusable Constants

Centralize repeated application messages.

### File to create
- [`src/main/java/com/infy/inventrack/constants/InfyInvenTrackConstants.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\constants\InfyInvenTrackConstants.java)

### What to code there
- success messages
- not-found messages
- validation messages
- unauthorized messages
- stock-related messages

### Why this file belongs here
- repeated strings should have a single source of truth
- constants are not business logic, so they should not be mixed into services

### Traps
- putting one-off strings into constants unnecessarily
- unclear constant names

### Best practices
- centralize only repeated and meaningful text
- use names tied to business meaning

## 10. Create Custom Exceptions

Now create the business failure types.

### Files to create
- [`src/main/java/com/infy/inventrack/exception/ProductNotFoundException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\ProductNotFoundException.java)
- [`src/main/java/com/infy/inventrack/exception/CategoryNotFoundException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\CategoryNotFoundException.java)
- [`src/main/java/com/infy/inventrack/exception/UserNotFoundException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\UserNotFoundException.java)
- [`src/main/java/com/infy/inventrack/exception/DuplicateResourceException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\DuplicateResourceException.java)
- [`src/main/java/com/infy/inventrack/exception/ValidationException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\ValidationException.java)
- [`src/main/java/com/infy/inventrack/exception/UnauthorizedException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\UnauthorizedException.java)
- [`src/main/java/com/infy/inventrack/exception/CategoryInUseException.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\CategoryInUseException.java)

### What to code there
- each class extends `RuntimeException`
- constructor accepting a message

### Why these files are done here
- services need meaningful exception types before controller error handling is built

### Context
- exceptions describe failure meaning
- they should not be replaced with raw strings or null returns

### Traps
- using generic `Exception`
- throwing the wrong exception type for the scenario

### Best practices
- one exception per meaningful business failure type
- keep exception classes small and focused

## 11. Create Request DTOs

Build the API input classes before controllers.

### Files to create
- [`src/main/java/com/infy/inventrack/dto/ProductRequest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\ProductRequest.java)
- [`src/main/java/com/infy/inventrack/dto/CategoryRequest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\CategoryRequest.java)
- [`src/main/java/com/infy/inventrack/dto/ReserveStockRequest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\ReserveStockRequest.java)
- [`src/main/java/com/infy/inventrack/dto/DescriptionUpdateRequest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\DescriptionUpdateRequest.java)
- [`src/main/java/com/infy/inventrack/dto/UserRegistrationRequest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\UserRegistrationRequest.java)

### What to code there
- only input fields that the client sends
- validation annotations
- getters/setters

### Why request DTOs are created before controllers
- controllers accept request DTOs
- input validation belongs close to the API boundary

### Context
- request payload structure is an API contract
- entities should not directly represent raw client input

### Best-practice data types
- `String` with `@NotBlank` for text
- `BigDecimal` with positive validation for `price`
- `Integer` with `@NotNull` and `@Positive` for quantities and IDs when needed

### Traps
- using entities as request bodies
- forgetting validation annotations
- exposing fields that the client should not control

## 12. Create Response DTOs

Create the output contracts separately.

### Files to create
- [`src/main/java/com/infy/inventrack/dto/ProductResponse.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\ProductResponse.java)
- [`src/main/java/com/infy/inventrack/dto/CategoryResponse.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\CategoryResponse.java)
- [`src/main/java/com/infy/inventrack/dto/InventoryResponse.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\InventoryResponse.java)
- [`src/main/java/com/infy/inventrack/dto/UserResponse.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\UserResponse.java)
- [`src/main/java/com/infy/inventrack/dto/ErrorResponse.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\dto\ErrorResponse.java)

### What to code there
- only fields the API should return
- no password in `UserResponse`
- timestamp/status/code/message/path in `ErrorResponse`

### Why this is separate from request DTOs
- input and output usually have different responsibilities
- clean response models protect internal structure

### Context
- a response DTO is what the API promises to expose
- this prevents accidental leakage of internal entity fields

### Traps
- exposing password or internal DB details
- making response DTO identical to entity without thinking

### Best practices
- include only useful client-facing fields
- keep error response structure consistent for all controllers

## 13. Create The Mapper Class

Now create conversion logic between entities and response DTOs.

### File to create
- [`src/main/java/com/infy/inventrack/mapper/InventoryMapper.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\mapper\InventoryMapper.java)

### What to code there
- `toProductResponse(Product product)`
- `toCategoryResponse(Category category)`
- `toUserResponse(User user)`
- `toInventoryResponse(Product product)`

### Why this file exists
- mapping logic should not be duplicated in controllers and services
- this keeps transformation logic centralized

### Context
- mapper converts shape
- mapper should not do database access or business decisions

### Traps
- putting validation logic in mapper
- repository calls inside mapper

### Best practices
- keep mapper methods pure and focused

## 14. Create The Authorization Service

Build shared authorization and reusable validation helpers.

### File to create
- [`src/main/java/com/infy/inventrack/service/AuthorizationService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\AuthorizationService.java)

### What to code there
- `requireRole(...)`
- `validateUserAccess(...)`
- `requirePositive(...)`
- `requireNonBlank(...)`

### Why this file is created now
- product, category, inventory, and user services all need repeated access checks
- centralizing this avoids duplication

### Context
- authorization is business support logic, so it belongs in service layer support code
- it should not be repeated across controllers

### Traps
- trusting only the role request parameter
- repeating the same validation in every service

### Best practices
- validate role and user identity together when needed
- throw meaningful exceptions early

## 15. Create The Audit Service

Add simple audit logging support.

### File to create
- [`src/main/java/com/infy/inventrack/service/AuditService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\AuditService.java)

### What to code there
- a method like `log(action, entityType, reference, userId, message)`
- logging through Spring logging

### Why this file exists
- audit-related behavior is reusable and should not clutter all business services

### Context
- audit support belongs in a dedicated service because it is cross-cutting support logic

### Traps
- scattering log message formatting inside every service method

### Best practices
- keep audit calls consistent
- log important state-changing actions

## 16. Create Product Service

Now implement the main business logic.

### File to create
- [`src/main/java/com/infy/inventrack/service/ProductService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\ProductService.java)

### What to code there
- create product
- get product by SKU
- update product
- delete product
- search products
- low stock lookup
- top expensive products
- description update
- private helper methods like:
- `findProduct`
- `findCategory`
- `toProduct`
- `validateSearch`
- comparator logic

### Why this file is central
- product business rules belong in one focused service
- this is the place for validation, authorization calls, repository calls, cache behavior, and audit calls

### Context
- controller should not know product business rules
- repository should not decide how business operations work

### Best-practice data handling
- use `BigDecimal.compareTo` for price comparisons
- trim text fields before saving
- validate `page`, `size`, `sortBy`, and search input

### Traps
- putting search logic in controller
- saving before validating
- returning entity directly
- forgetting cache eviction after updates

### Best practices
- use `@Transactional` on write methods
- use `@Cacheable` for repeated product lookup
- use `@CacheEvict` on update/delete-changing methods
- keep method flow readable: validate, authorize, fetch, apply, save, audit, return

## 17. Create Category Service

Handle category business operations.

### File to create
- [`src/main/java/com/infy/inventrack/service/CategoryService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\CategoryService.java)

### What to code there
- create category
- list categories
- delete category
- check if category is already used before deleting

### Why this file exists
- category rules are related but separate from product rules
- deletion checks are business logic, not controller logic

### Context
- this service should coordinate repositories and business rules around category safety

### Traps
- deleting a category that products still reference
- checking dependency rules in the controller

### Best practices
- validate duplicate names
- prevent deletion when category is in use

## 18. Create Inventory Service

Handle stock-specific logic.

### File to create
- [`src/main/java/com/infy/inventrack/service/InventoryService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\InventoryService.java)

### What to code there
- view inventory
- reserve stock
- calculate total inventory value
- product fetch helper

### Why this file is separate
- stock rules are related to products, but they represent a specific business area
- separating inventory logic keeps `ProductService` from becoming overloaded

### Context
- inventory operations often have different validation and authorization rules than normal product CRUD

### Best-practice data types
- `Integer` for quantity
- `BigDecimal` for stock value calculations
- return `double` only if you intentionally want that output style, though `BigDecimal` is safer internally

### Traps
- not checking available stock before reserve
- using money calculations carelessly
- not protecting write logic transactionally

### Best practices
- use `@Transactional` on stock modification
- validate positive quantity
- keep stock update logic atomic

## 19. Create User Service

Handle user registration and user retrieval logic.

### File to create
- [`src/main/java/com/infy/inventrack/service/UserService.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\service\UserService.java)

### What to code there
- register user
- retrieve user info
- duplicate checks as needed
- mapping to response DTO

### Why this file exists
- user rules should be separated from product and inventory rules

### Context
- even in a small project, user logic grows quickly, so it should not be mixed elsewhere

### Traps
- exposing password in response
- not validating email format
- not checking duplicates

### Best practices
- validate email and password format in request DTO
- never return password
- centralize user-related business checks here

## 20. Create The Global Exception Handler

Now convert exceptions into consistent API responses.

### File to create
- [`src/main/java/com/infy/inventrack/exception/GlobalExceptionHandler.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\exception\GlobalExceptionHandler.java)

### What to code there
- `@RestControllerAdvice`
- handlers for:
- not found exceptions
- duplicate/conflict exceptions
- validation exceptions
- unauthorized exceptions
- generic exceptions
- a private helper to build `ErrorResponse`

### Why this file comes before controllers are finalized
- once controllers go live, you want consistent JSON errors from the beginning

### Context
- exception translation is web-layer support behavior, not controller-specific behavior

### Traps
- returning HTTP 500 for validation errors
- forgetting `MethodArgumentNotValidException`

### Best practices
- map failures to correct status codes
- keep response structure identical across errors

## 21. Create The Controllers

Only now should you expose the REST API.

### Files to create
- [`src/main/java/com/infy/inventrack/controller/ProductController.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\controller\ProductController.java)
- [`src/main/java/com/infy/inventrack/controller/CategoryController.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\controller\CategoryController.java)
- [`src/main/java/com/infy/inventrack/controller/UserController.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\controller\UserController.java)

### What to code in `ProductController.java`
- endpoint mappings for product CRUD
- search endpoint
- inventory view endpoint
- reserve stock endpoint
- total inventory value endpoint
- low stock endpoint

- top expensive endpoint
- update description endpoint

### Why it belongs there
- all product-related HTTP endpoints belong in the product controller
- controller groups related routes for readability

### What to code in `CategoryController.java`
- create category
- get all categories
- delete category

### Why it belongs there
- category route handling should be grouped together

### What to code in `UserController.java`
- register user
- get user info if supported

### Why it belongs there
- user endpoints should be isolated from inventory endpoints

### Context for all controllers
- controllers receive HTTP requests and return HTTP responses
- they should not contain business rules

### Traps
- directly calling repository methods from controllers
- large controller methods
- missing `@Valid`
- returning wrong status for create/delete


### Best practices
- use `ResponseEntity`
- keep methods thin
- pass work to services

## 22. Create Seed Data Configuration

Add development starter data.

### File to create
- [`src/main/java/com/infy/inventrack/config/DataSeeder.java`](C:\Users\imnav\OneDrive\Documents\New project\src\main\java\com\infy\inventrack\config\DataSeeder.java)

### What to code there
- `@Configuration`
- `CommandLineRunner` bean
- conditional insert logic for categories, products, and users

### Why this file belongs in `config`
- it configures startup behavior
- it is not business logic and not an API endpoint

### Context
- seed data helps manual testing and demos
- it should be kept separate from services to avoid mixing concerns

### Traps
- inserting duplicates every startup
- unrealistic sample data

### Best practices
- insert only when tables are empty
- keep sample data small and useful

## 23. Add Test Configuration

Create the dedicated test properties.

### File to create
- [`src/test/resources/application-test.properties`](C:\Users\imnav\OneDrive\Documents\New project\src\test\resources\application-test.properties)

### What to code there
- H2 datasource URL
- H2 driver class
- username/password
- JPA create-drop behavior
- disable noisy SQL if needed
- test cache settings

### Why this file is necessary
- tests should not use local MySQL
- tests need isolated, reproducible environment config

### Context
- test environment config belongs under test resources, not main resources

### Traps
- tests accidentally connecting to development DB
- forgetting the test profile

### Best practices
- use in-memory DB for fast runs
- isolate all test config clearly

## 24. Create The Base Integration Test Class

Set up common Spring test configuration once.

### File to create
- [`src/test/java/com/infy/inventrack/BaseIntegrationTest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\test\java\com\infy\inventrack\BaseIntegrationTest.java)

### What to code there
- `@SpringBootTest`
- `@AutoConfigureMockMvc`
- `@ActiveProfiles("test")`
- abstract base class

### Why this file exists
- avoids repeating the same setup annotations in every test class

### Context
- shared test bootstrap belongs in one base test class for consistency

### Traps
- duplicating annotations in every test file
- forgetting the test profile on one test class

### Best practices
- keep shared test setup in one reusable place

## 25. Create Product Integration Tests

Test product endpoints and behavior.

### File to create
- [`src/test/java/com/infy/inventrack/ProductServiceTest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\test\java\com\infy\inventrack\ProductServiceTest.java)

### What to code there
- create product success test
- get product by SKU test
- cache invalidation or description update test
- other validation or authorization tests if needed

### Why this file exists
- product behavior is core to the project and should be tested separately

### Context
- focused tests are easier to maintain than one giant test class

### Traps
- testing only success cases
- asserting only status code without checking response body

### Best practices
- keep one behavior per test
- use realistic JSON payloads

## 26. Create Category, Inventory, And User Tests

Test the remaining business areas separately.

### Files to create
- [`src/test/java/com/infy/inventrack/CategoryServiceTest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\test\java\com\infy\inventrack\CategoryServiceTest.java)
- [`src/test/java/com/infy/inventrack/InventoryServiceTest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\test\java\com\infy\inventrack\InventoryServiceTest.java)
- [`src/test/java/com/infy/inventrack/UserServiceTest.java`](C:\Users\imnav\OneDrive\Documents\New project\src\test\java\com\infy\inventrack\UserServiceTest.java)

### What to code in `CategoryServiceTest.java`
- category creation
- category listing
- safe delete behavior

### What to code in `InventoryServiceTest.java`
- view inventory
- reserve stock
- insufficient stock behavior
- inventory value calculation if exposed

### What to code in `UserServiceTest.java`
- user registration
- validation failure if applicable
- user fetch behavior

### Why these files are separate
- each business area should fail independently and clearly during tests

### Context
- test organization should mirror service responsibilities

### Traps
- one huge test class for everything
- no negative-path tests

### Best practices
- separate concerns
- test success plus failure cases

## 27. Optional Support Files

These are optional depending on your design, but useful in this project style.

### Files that may exist
- `README.md`
- SQL files if you choose SQL-based initialization instead of seeding

### Why they matter
- `README.md` helps anyone run the project
- SQL files can be useful in non-JPA-first approaches, but this converted Spring version uses entities and a seeder

## 28. Recommended Build Order Summary

Create the files in this order:

1. `pom.xml`
2. `InfyInvenTrackApplication.java`
3. `application.properties`
4. package structure
5. `UserRole.java`
6. `Category.java`
7. `Product.java`
8. `User.java`
9. repositories
10. constants
11. custom exceptions
12. request DTOs
13. response DTOs
14. `InventoryMapper.java`
15. `AuthorizationService.java`
16. `AuditService.java`
17. `ProductService.java`
18. `CategoryService.java`
19. `InventoryService.java`
20. `UserService.java`
21. `GlobalExceptionHandler.java`
22. controllers
23. `DataSeeder.java`
24. `application-test.properties`
25. `BaseIntegrationTest.java`
26. test classes

### Why this order works
- each layer is created only after its dependencies are clear
- entities come before repositories
- repositories come before services
- services come before controllers
- error handling and testing are added before the project is considered complete

## 29. Step-Specific Runtime Problems You Will Commonly Hit

### While creating entities
- JPA startup errors due to wrong annotations
- duplicate column constraints missing
- wrong relationship mapping

### While creating repositories
- method names not matching Spring Data conventions
- return type mismatch

### While creating DTOs
- validation not firing because `@Valid` is missing later in controllers

### While creating services
- null checks missing
- wrong exception used
- stale cache after update

### While creating controllers
- wrong route path
- wrong HTTP method
- missing `@RequestBody`
- missing `@RequestParam` or `@PathVariable`

### While configuring tests
- tests accidentally use MySQL
- seed data assumptions break tests

## 30. Best-Practice Type Guide For This Project

Use these choices consistently:

- `Integer productId` in entity because generated ID starts null before persistence
- `String sku` because SKU is an identifier, not a numeric value
- `BigDecimal price` because money should be precise
- `Integer stockQuantity` because it is count-based and easy to validate
- `String imageUrl` because it is text, not a URL object in persistence
- `String description` because free text fits simple text storage
- `String userName` and `String email` for user input fields
- `UserRole role` because fixed choices should use enum
- `LocalDateTime timestamp` in `ErrorResponse` because API errors need a time marker

## 31. Golden Rules While Coding

- if it handles HTTP, put it in a controller
- if it enforces business rules, put it in a service
- if it talks to the database, put it in a repository
- if it stores persistent business data, make it an entity
- if it shapes request or response payloads, use DTOs
- if it converts entity to DTO, use a mapper
- if it defines failure meaning, use a custom exception
- if it defines environment behavior, use config/resources

If you follow those rules, you will usually know where each new piece of code belongs.

## 32. Final Checklist Before Calling The Project Done

Verify all these:
- all files are in the correct package
- app starts without bean errors
- MySQL config works
- Swagger UI loads
- seed data loads only once
- CRUD endpoints work
- validation errors return structured JSON
- authorization errors return proper status
- stock reservation updates quantity correctly
- product cache is invalidated after updates
- tests run on H2 successfully

## 33. When To Look At The Existing Code

Only check the existing project when:
- you are unsure what fields belong in a DTO
- you are confused about how a service method should flow
- you want to compare your controller mapping style
- you are debugging test profile configuration
- you want to see one working example of global exception handling

Use the existing code as help, not as your first source of thinking.

## 34. Add Spring Security To Infy Inven Track

Use this section when you want the secured version of the project.

### Copy the project first

Create a separate project copy so the original code remains unchanged.

Recommended destination:
- `N:\capstone\infy-inven-track-with-springSecurity`

### Step 1: Add security dependencies

In `pom.xml`, add:
- `spring-boot-starter-security`
- `spring-security-test` with test scope

Why:
- `spring-boot-starter-security` adds authentication, authorization, password encoding, and the security filter chain
- `spring-security-test` lets MockMvc tests send authenticated requests

### Step 2: Add repository lookup methods

In `UserRepository`, add:
- `Optional<User> findByUserNameIgnoreCase(String userName)`
- `Optional<User> findByEmailIgnoreCase(String email)`

Why:
- Spring Security needs to load a user during login
- allowing username or email makes authentication more flexible

### Step 3: Create a database-backed UserDetailsService

Create:
- `src/main/java/com/infy/inventrack/security/InventoryUserDetailsService.java`

What it should do:
- search the database by username first
- if not found, search by email
- convert the project `User` entity into Spring Security `UserDetails`
- map `ADMIN` and `CUSTOMER` to Spring roles

Important:
- Spring Security expects roles as `ROLE_ADMIN` and `ROLE_CUSTOMER`
- using `.roles(user.getRole().name())` automatically adds the `ROLE_` prefix

### Step 4: Create SecurityConfig

Create:
- `src/main/java/com/infy/inventrack/config/SecurityConfig.java`

Configure:
- CSRF disabled for stateless REST APIs
- stateless sessions
- HTTP Basic authentication
- public access for `/api/users/register`
- public access for Swagger paths
- admin-only category APIs
- admin-only product create, update, delete, inventory, and low-stock APIs
- customer access for stock reservation
- admin or customer access for product search/read APIs

Why:
- controllers should not be reachable anonymously
- role checks should happen before the request reaches business logic
- the existing service-level role checks still provide a second validation layer

### Step 5: Add PasswordEncoder

In `SecurityConfig`, create:
- `PasswordEncoder passwordEncoder()`

Use:
- `BCryptPasswordEncoder`

Why:
- passwords must not be stored as plain text
- Spring Security compares the raw login password against the encoded database value

### Step 6: Encode registered users' passwords

In `UserService`, inject `PasswordEncoder`.

Change registration so:
- the raw password from `UserRegistrationRequest` is validated
- the saved entity receives `passwordEncoder.encode(request.getPassword())`

Why:
- validation still checks password strength
- the database stores only the encoded password

### Step 7: Encode seeded users' passwords

In `DataSeeder`, inject `PasswordEncoder`.

Encode:
- `Admin@123`
- `Customer@123`

Why:
- seeded users must be able to authenticate through Spring Security
- plain seeded passwords will fail when BCrypt is enabled

### Step 8: Update API tests

Keep `/api/users/register` public.

For protected MockMvc requests, add HTTP Basic:
- admin endpoints use `admin1` / `Admin@123`
- customer reservation uses `customer1` / `Customer@123`

Example:

```java
mockMvc.perform(post("/api/products")
        .with(httpBasic("admin1", "Admin@123"))
        .queryParam("userId", "1")
        .queryParam("role", "ADMIN")
        .contentType(MediaType.APPLICATION_JSON)
        .content(payload))
        .andExpect(status().isCreated());
```

### Step 9: Run verification

Run:

```bash
mvn test
```

If Maven is not on PATH, run the Maven wrapper if the project has one:

```bash
.\mvnw.cmd test
```

### API login examples

Admin request:

```bash
curl -u admin1:Admin@123 "http://localhost:8081/infyinventrack/api/products/SKU-1001?userId=1&role=ADMIN"
```

Customer reservation:

```bash
curl -u customer1:Customer@123 -X POST "http://localhost:8081/infyinventrack/api/products/SKU-1001/reserve?userId=2&role=CUSTOMER" ^
  -H "Content-Type: application/json" ^
  -d "{\"quantity\":2}"
```

### Common Spring Security traps

- forgetting to disable CSRF for stateless POST APIs
- saving seeded passwords as plain text after adding BCrypt
- using `hasRole("ROLE_ADMIN")` instead of `hasRole("ADMIN")`
- protecting `/api/users/register` by accident
- forgetting `spring-security-test` when MockMvc tests need authentication
- keeping old plain-text users in an existing MySQL database after switching to BCrypt

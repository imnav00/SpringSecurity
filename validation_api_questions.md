# Validation API Question Bank - Java / Spring Boot

Focus: Jakarta Bean Validation / Java Bean Validation, Hibernate Validator, Spring Boot REST validation, `@Valid`, `@Validated`, custom validators, validation groups, exception handling, and production traps.

## Core Validation API Questions

### 1. What is Bean Validation in Java?
**Answer:** Bean Validation is a standard way to validate Java objects using annotations like `@NotNull`, `@Size`, `@Email`, and `@Pattern`. The specification is Jakarta Bean Validation, and Hibernate Validator is the most common implementation.

**Follow-ups:**
- Difference between specification and implementation?
- Where is validation used in Spring Boot?
- What dependency enables validation?

**Trap:** Do not say Hibernate Validator is only for Hibernate ORM. It is a validation implementation and can be used without JPA.

### 2. What is the difference between `@Valid` and `@Validated`?
**Answer:** `@Valid` is the standard Bean Validation annotation. `@Validated` is Spring-specific and supports validation groups and method-level validation.

**Follow-ups:**
- Which one do you use in REST controller request body?
- Which one is needed for validation groups?
- Which one works for service method validation?

**Trap:** `@Valid` alone does not support Spring validation groups directly.

### 3. What happens when `@Valid @RequestBody` fails?
**Answer:** Spring throws `MethodArgumentNotValidException`. It can be handled globally using `@ControllerAdvice` and converted into a structured `400 Bad Request` response.

**Follow-ups:**
- How do you extract field errors?
- What status code should be returned?
- How do you return multiple validation errors?

**Trap:** Do not return `500` for validation failure.

### 4. What is the difference between `@NotNull`, `@NotEmpty`, and `@NotBlank`?
**Answer:**
- `@NotNull`: value must not be null.
- `@NotEmpty`: not null and size/length must be greater than 0.
- `@NotBlank`: only for strings; not null and must contain at least one non-whitespace character.

**Example:**
```java
@NotNull
private Long id;

@NotBlank
private String name;

@NotEmpty
private List<String> tags;
```

**Trap:** `@NotBlank` should not be used on collections or numbers.

### 5. What is `@Size` used for?
**Answer:** `@Size` validates length or size of strings, collections, maps, or arrays.

```java
@Size(min = 3, max = 50)
private String username;
```

**Follow-ups:**
- Can `@Size` validate numeric range?
- Difference between `@Size` and `@Min`?

**Trap:** `@Size` does not validate number value. Use `@Min`, `@Max`, `@Positive`, etc.

### 6. What are `@Min` and `@Max`?
**Answer:** They validate numeric minimum and maximum values.

```java
@Min(18)
@Max(60)
private int age;
```

**Trap:** For decimal values, prefer `@DecimalMin` and `@DecimalMax`.

### 7. What is `@Pattern`?
**Answer:** `@Pattern` validates a string against a regular expression.

```java
@Pattern(regexp = "^[A-Z]{3}[0-9]{3}$")
private String code;
```

**Follow-ups:**
- How do you validate phone number?
- How do you validate custom id format?

**Trap:** Avoid very complex regex if a custom validator is clearer.

### 8. What is `@Email`?
**Answer:** `@Email` validates whether a string looks like a valid email.

```java
@Email
@NotBlank
private String email;
```

**Trap:** `@Email` may allow null. Add `@NotBlank` if the field is mandatory.

### 9. What are `@Positive` and `@PositiveOrZero`?
**Answer:** They validate positive numeric values.

```java
@Positive
private BigDecimal amount;
```

**Trap:** `@Positive` rejects zero. Use `@PositiveOrZero` if zero is allowed.

### 10. What is nested object validation?
**Answer:** Nested object validation validates fields inside child objects. The child field must be annotated with `@Valid`.

```java
public class OrderRequest {
    @Valid
    @NotNull
    private Address address;
}
```

**Trap:** Without `@Valid` on the nested field, child object constraints may not execute.

## Spring Boot REST Validation

### 11. How do you validate a request body in Spring Boot?
**Answer:**
```java
@PostMapping("/users")
public ResponseEntity<UserResponse> create(@Valid @RequestBody UserRequest request) {
    return ResponseEntity.ok(service.create(request));
}
```

**Trap:** Missing `@Valid` means annotations inside the DTO may not trigger.

### 12. How do you validate path variables?
**Answer:** Add `@Validated` on controller class and constraint annotations on method parameters.

```java
@RestController
@Validated
class UserController {
    @GetMapping("/users/{id}")
    public UserResponse get(@PathVariable @Positive Long id) {
        return service.get(id);
    }
}
```

**Trap:** Method parameter validation often needs `@Validated`.

### 13. How do you validate request parameters?
**Answer:**
```java
@GetMapping("/users")
public List<UserResponse> search(
        @RequestParam @Min(0) int page,
        @RequestParam @Min(1) @Max(100) int size) {
    return service.search(page, size);
}
```

**Trap:** Validate pagination inputs to prevent large accidental queries.

### 14. What exception is thrown for request parameter validation failure?
**Answer:** Usually `ConstraintViolationException` or `HandlerMethodValidationException` depending on Spring version and validation location.

**Trap:** Do not handle only `MethodArgumentNotValidException`; path/query validation may use a different exception.

### 15. How do you return a custom validation error response?
**Answer:**
```java
@RestControllerAdvice
class GlobalExceptionHandler {
    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<Map<String, String>> handle(MethodArgumentNotValidException ex) {
        Map<String, String> errors = new LinkedHashMap<>();
        ex.getBindingResult().getFieldErrors()
          .forEach(e -> errors.put(e.getField(), e.getDefaultMessage()));
        return ResponseEntity.badRequest().body(errors);
    }
}
```

**Trap:** Multiple errors for the same field may overwrite each other if using `Map<String,String>`.

### 16. What HTTP status should validation errors return?
**Answer:** Usually `400 Bad Request`.

**Follow-ups:**
- When would `422 Unprocessable Entity` be used?
- What about business rule conflict?

**Trap:** Use `409 Conflict` for state conflicts, not simple field validation.

### 17. Where should validation be placed: controller, service, or database?
**Answer:** Basic request validation belongs at API boundary using DTO annotations. Business validation belongs in service layer. Database constraints are the final protection for integrity.

**Trap:** Do not rely only on frontend validation.

### 18. Should validation annotations be placed on entity or DTO?
**Answer:** Prefer DTOs for API validation because API requirements may differ from database entity rules. Entity constraints are useful for persistence-level rules.

**Trap:** Exposing entity directly in API can couple DB model to external contract.

### 19. How do you validate collections in request body?
**Answer:**
```java
public class BulkRequest {
    @NotEmpty
    private List<@Valid UserRequest> users;
}
```

**Trap:** Use `@Valid` for each element if the list contains objects.

### 20. How do you validate each element inside a list of strings?
**Answer:**
```java
private List<@NotBlank String> tags;
```

**Trap:** This validates elements, not just the list itself.

## Custom Validation

### 21. How do you create a custom validation annotation?
**Answer:** Create an annotation with `@Constraint`, then implement `ConstraintValidator`.

```java
@Target({ElementType.FIELD})
@Retention(RetentionPolicy.RUNTIME)
@Constraint(validatedBy = ValidStatusValidator.class)
public @interface ValidStatus {
    String message() default "Invalid status";
    Class<?>[] groups() default {};
    Class<? extends Payload>[] payload() default {};
}
```

**Trap:** A custom constraint must define `message`, `groups`, and `payload`.

### 22. How do you implement `ConstraintValidator`?
**Answer:**
```java
public class ValidStatusValidator implements ConstraintValidator<ValidStatus, String> {
    private static final Set<String> ALLOWED = Set.of("ACTIVE", "INACTIVE");

    public boolean isValid(String value, ConstraintValidatorContext context) {
        return value == null || ALLOWED.contains(value);
    }
}
```

**Trap:** Decide if null is valid. Often custom validators allow null and `@NotNull` handles mandatory checks.

### 23. How do you validate two fields together?
**Answer:** Use class-level custom validation.

Example use case: `startDate` must be before `endDate`.

```java
@ValidDateRange
public class DateRangeRequest {
    private LocalDate startDate;
    private LocalDate endDate;
}
```

**Trap:** Field-level annotations cannot easily compare two fields.

### 24. Can custom validators use Spring beans?
**Answer:** Yes, in Spring Boot validators can often use dependency injection if configured as Spring-managed components.

**Trap:** Avoid heavy database calls in validators unless necessary; service-layer validation may be clearer.

### 25. How do you customize validation messages?
**Answer:**
```java
@NotBlank(message = "Name is required")
private String name;
```

Or use message bundles like `ValidationMessages.properties`.

**Trap:** Keep messages user-safe; do not expose internal implementation details.

## Validation Groups

### 26. What are validation groups?
**Answer:** Validation groups allow different constraints to run in different scenarios, such as create vs update.

```java
interface Create {}
interface Update {}

@NotNull(groups = Update.class)
private Long id;
```

**Trap:** Groups are useful but can make DTOs harder to read if overused.

### 27. How do you trigger a validation group in Spring?
**Answer:** Use `@Validated(Group.class)`.

```java
public ResponseEntity<?> create(@Validated(Create.class) @RequestBody UserRequest request) {
    return ResponseEntity.ok().build();
}
```

**Trap:** `@Valid` does not select Spring validation groups.

### 28. Create vs update validation example?
**Answer:**
- Create: `id` should be null, name required.
- Update: `id` required, name optional depending on PATCH/PUT.

**Trap:** For PATCH APIs, validation must allow partial fields.

## Method-Level Validation

### 29. How do you validate service method parameters?
**Answer:** Put `@Validated` on the service class and constraints on method parameters.

```java
@Service
@Validated
class PaymentService {
    public void pay(@Positive BigDecimal amount) {
    }
}
```

**Trap:** Method validation works through Spring proxy. Self-invocation may bypass it.

### 30. How do you validate method return values?
**Answer:**
```java
@NotNull
public UserResponse getUser(Long id) {
    return repository.findById(id).orElse(null);
}
```

**Trap:** Return-value validation is less common in REST apps but useful for service contracts.

## Common Interview Traps

### 31. Why is `@NotNull` not enough for String validation?
**Answer:** Because an empty string `""` or whitespace `"   "` is not null. Use `@NotBlank` for required strings.

### 32. Why does validation not work even though annotations are present?
**Possible reasons:**
- Missing `@Valid` or `@Validated`.
- Missing validation dependency.
- Validating entity but controller receives DTO without constraints.
- Nested object missing `@Valid`.
- Method validation bypassed due to self-invocation.

### 33. Does `@Email` reject null?
**Answer:** Usually null is considered valid. Add `@NotBlank` for mandatory email.

### 34. Does validation replace business logic?
**Answer:** No. Annotation validation handles structural/simple constraints. Complex business rules belong in service layer or custom validators.

### 35. What is the difference between validation and sanitization?
**Answer:** Validation checks whether input is acceptable. Sanitization transforms input, such as trimming or escaping.

**Trap:** Do not silently change critical data unless business rules allow it.

### 36. How do you validate enum values?
**Answer:** Best option is to use enum type in DTO. If input is string, use custom validator or `@Pattern`.

```java
private Status status;
```

**Trap:** Invalid enum string may fail during JSON deserialization before Bean Validation.

### 37. How do you handle validation plus JSON parse errors?
**Answer:** Validation errors and malformed JSON are different. Malformed JSON usually throws `HttpMessageNotReadableException`.

**Trap:** Do not treat invalid JSON as field validation failure.

### 38. How do you validate dates?
**Answer:**
```java
@Past
private LocalDate birthDate;

@Future
private LocalDate appointmentDate;
```

**Trap:** Time zone matters for date/time validation.

### 39. How do you validate BigDecimal?
**Answer:**
```java
@DecimalMin(value = "0.01")
@Digits(integer = 10, fraction = 2)
private BigDecimal amount;
```

**Trap:** Use BigDecimal for money, not double.

### 40. What is `@Digits`?
**Answer:** It validates max integer and fraction digits.

```java
@Digits(integer = 5, fraction = 2)
private BigDecimal price;
```

## Scenario-Based Questions

### 41. POST API accepts blank name. How do you fix it?
**Answer:** Add `@NotBlank` to DTO field and `@Valid` to controller parameter.

### 42. Nested address validation is not working. Why?
**Answer:** The parent DTO likely missed `@Valid` on the address field.

### 43. Query parameter page size accepts 100000. How do you prevent it?
**Answer:** Add `@Min(1)` and `@Max(100)` to request parameter and `@Validated` on controller.

### 44. Update API requires `id`, but create API should not. What do you do?
**Answer:** Use separate DTOs or validation groups.

### 45. User enters invalid enum status and validation handler is not called. Why?
**Answer:** JSON deserialization failed before Bean Validation. Handle `HttpMessageNotReadableException`.

### 46. You need to validate that end date is after start date. What is best?
**Answer:** Class-level custom validator.

### 47. You need to validate that username is unique. Where should it go?
**Answer:** Usually service-layer business validation, because it needs database lookup and race-condition handling. Add database unique constraint too.

### 48. Validation works in controller but not in service. Why?
**Answer:** Service method validation needs `@Validated` on class and must be called through Spring proxy.

### 49. How do you validate bulk list request?
**Answer:**
```java
public ResponseEntity<?> bulk(@RequestBody @Valid BulkRequest request) {
    return ResponseEntity.ok().build();
}
```

With:
```java
@NotEmpty
private List<@Valid ItemRequest> items;
```

### 50. How do you return errors in a production-friendly format?
**Answer:**
```json
{
  "status": 400,
  "message": "Validation failed",
  "errors": [
    {"field": "name", "message": "Name is required"},
    {"field": "amount", "message": "Amount must be positive"}
  ]
}
```

## Coding Snippets To Memorize

### Controller Validation
```java
@PostMapping("/products")
public ResponseEntity<ProductResponse> create(
        @Valid @RequestBody ProductRequest request) {
    return ResponseEntity.status(HttpStatus.CREATED)
            .body(productService.create(request));
}
```

### DTO Validation
```java
public class ProductRequest {
    @NotBlank(message = "Product name is required")
    private String name;

    @NotNull(message = "Price is required")
    @DecimalMin(value = "0.01", message = "Price must be greater than zero")
    private BigDecimal price;

    @NotBlank
    @Pattern(regexp = "ACTIVE|INACTIVE", message = "Status must be ACTIVE or INACTIVE")
    private String status;
}
```

### Global Exception Handler
```java
@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String, Object>> handleValidation(
            MethodArgumentNotValidException ex) {

        List<Map<String, String>> errors = ex.getBindingResult()
                .getFieldErrors()
                .stream()
                .map(error -> Map.of(
                        "field", error.getField(),
                        "message", error.getDefaultMessage()))
                .toList();

        return ResponseEntity.badRequest().body(Map.of(
                "status", 400,
                "message", "Validation failed",
                "errors", errors));
    }
}
```

### Custom Annotation
```java
@Target(ElementType.FIELD)
@Retention(RetentionPolicy.RUNTIME)
@Constraint(validatedBy = AllowedValuesValidator.class)
public @interface AllowedValues {
    String message() default "Invalid value";
    String[] values();
    Class<?>[] groups() default {};
    Class<? extends Payload>[] payload() default {};
}
```

### Custom Validator
```java
public class AllowedValuesValidator
        implements ConstraintValidator<AllowedValues, String> {

    private Set<String> allowed;

    public void initialize(AllowedValues annotation) {
        allowed = Set.of(annotation.values());
    }

    public boolean isValid(String value, ConstraintValidatorContext context) {
        return value == null || allowed.contains(value);
    }
}
```

## Quick Revision Table

| Annotation | Use |
|---|---|
| `@NotNull` | Value must not be null |
| `@NotEmpty` | String/collection must not be null or empty |
| `@NotBlank` | String must contain non-whitespace text |
| `@Size` | String/collection size range |
| `@Min`, `@Max` | Integer numeric range |
| `@DecimalMin`, `@DecimalMax` | Decimal numeric range |
| `@Positive` | Number greater than zero |
| `@PositiveOrZero` | Number zero or greater |
| `@Email` | Email format |
| `@Pattern` | Regex validation |
| `@Past`, `@Future` | Date/time validation |
| `@Digits` | Integer/fraction digit limit |
| `@Valid` | Trigger object/nested validation |
| `@Validated` | Spring validation and groups |

## Last-Minute Interview Lines

- "I validate request DTOs at the API boundary and keep business validations in the service layer."
- "For nested validation, the parent field must be annotated with `@Valid`."
- "For create/update differences, I prefer separate DTOs or validation groups."
- "Validation failure should return a clean `400 Bad Request`, not a server error."
- "Custom validators are useful for reusable domain constraints, but database-backed checks often belong in service logic plus DB constraints."


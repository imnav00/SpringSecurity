# Accenture Java Backend Developer Answer Bank

Use this with `accenture_prep.md`. The answers are written in interview style: clear, defensible, and specific enough to prove project ownership without overclaiming.

Important project correction:
- CTU / ContactUs phase 1 was not a full database migration. It was a Spring Boot wrapper service over the legacy system. Internally, the legacy flow still used DB2. Phase 1 renewed the endpoints and gave consumers a modern REST contract.
- CTU / ContactUs phase 2 upgraded the microservice data layer to DynamoDB.
- Active Risk Questionnaire had 5 main endpoints. It collected customer preference / purchase-related input and determined risk using a custom business algorithm.

## Project Answers

### Q1. Explain the ContactUs modernization project end to end.

Answer:
"The ContactUs modernization was done in phases. In phase 1, we did not completely remove the legacy system. We created a Spring Boot wrapper service on top of the existing legacy application. The main goal was to expose renewed REST endpoints to consumers while the internal legacy flow still continued to use DB2. This reduced direct dependency on the old interface and gave us a cleaner contract for future migration.

In phase 1, my work was around endpoint design, request/response DTOs, validation, service-layer orchestration, error handling, and tests. The wrapper accepted modern REST requests, transformed them into the format required by the legacy layer, called the internal legacy flow, and returned a standardized response.

In phase 2, the service was upgraded so the microservice owned more of the persistence flow using DynamoDB. At that point, the data model and access pattern became important because DynamoDB design is based on how the service reads and writes data, not relational joins."

Follow-up answers:
- Functionality moved: "Initially, mainly the API contract and orchestration layer moved. The actual legacy persistence still used DB2 internally. Later, persistence was modernized to DynamoDB."
- Service boundary: "The boundary was ContactUs-specific request handling, validation, response standardization, and orchestration. We did not try to migrate unrelated legacy modules."
- Data ownership: "In phase 1, DB2-backed legacy flow remained the source. In phase 2, ContactUs data moved toward DynamoDB-based ownership in the microservice."

Trap-safe line:
"It was a phased modernization, not a big-bang rewrite."

### Q2. What challenges did you face while migrating from monolith to microservice?

Answer:
"The main challenge was that phase 1 was a wrapper over legacy, so we had to modernize the external API without breaking the existing internal behavior. The legacy system had its own request format, DB2-backed flow, validation assumptions, and error responses. We had to translate those into a clean REST contract.

Another challenge was keeping behavior consistent. If an old consumer expected a certain result, the new endpoint had to produce the same business result while returning cleaner HTTP status codes and standardized JSON. We handled this through mapping, validation, integration testing, and careful comparison of legacy and new responses."

Follow-up answers:
- Dependencies still inside monolith: "We isolated them behind service/client classes so the controller did not know legacy details."
- Pattern: "It was close to a strangler-style approach because consumers could move to renewed endpoints while legacy internals still existed."
- Compatibility: "We maintained contract compatibility at the business-result level, even though the external response format became cleaner."

Trap-safe line:
"We did not claim legacy disappeared in phase 1. We wrapped it first, then modernized deeper layers later."

### Q3. How did you design REST APIs for ContactUs?

Answer:
"For ContactUs, we designed the APIs around the operation consumers needed, not around the legacy DB2 structure. The controller accepted JSON DTOs, applied validation, called the service layer, and the service layer handled mapping to the legacy request format in phase 1. The response was normalized into a consistent JSON structure.

We used appropriate HTTP methods depending on operation, standard status codes, request validation, and centralized exception handling. For example, invalid mandatory fields returned 400, authentication or authorization issues returned 401 or 403, not-found scenarios returned 404, and unexpected internal failures returned 500 with a safe error message."

Follow-up answers:
- HTTP methods: "Mostly GET/POST/PUT depending on whether data was retrieved, created, or updated."
- Validation: "Bean Validation annotations plus service-level business validation."
- Contract protection: "DTOs protected consumers from internal legacy model changes."

Trap-safe line:
"We did not expose DB2 tables or legacy entities directly."

### Q4. What did you personally implement in ContactUs?

Answer:
"My hands-on contribution was in Spring Boot backend development: controllers, DTOs, service-layer logic, request/response mapping, validations, exception handling, unit tests, and support for CI/CD deployment. Because phase 1 was a wrapper, a key part was mapping the modern API request to the format expected by the legacy service and then normalizing the legacy response.

I also participated in code reviews and helped keep the structure clean: controller for HTTP, service for orchestration/business logic, client/helper layer for legacy interaction, and separate models for API request/response."

Follow-up answers:
- Classes changed: "Controller, request/response DTOs, service implementation, mapper/helper classes, exception handlers, and tests."
- Bug example: "A typical issue was mismatch between legacy error and REST error response; we fixed it by centralizing error mapping."
- Test example: "I tested validation failure, successful mapping, legacy failure, and expected response status."

Trap-safe line:
"I was not the sole architect of the whole migration, but I owned hands-on backend components."

### Q5. Explain the Active Risk Questionnaire project.

Answer:
"Active Risk Questionnaire was a Spring Boot microservice where customers submitted preference and purchase-related data, and the service determined risk using a custom algorithm. The service had 5 main endpoints covering creation/submission of questionnaire data, retrieval of submitted details, updating preferences where allowed, risk calculation or result retrieval, and status/details access for downstream integration.

The main backend work was designing clean REST endpoints, validating customer input, storing/retrieving data, applying business rules in the algorithm, and returning a risk result in a consistent response format. The goal was not just CRUD; the important part was converting customer preference and purchase data into a risk category or risk score based on defined business rules."

Follow-up answers:
- Record structure: "Customer or transaction identifier, preference details, purchase-related values, questionnaire answers, metadata, status, and calculated risk result."
- Main endpoints: "Submit/create questionnaire, fetch questionnaire/risk details, update allowed preference data, calculate/recalculate risk, and delete/status/manage record depending on business flow."
- Why DynamoDB: "The data access was mainly key-based and document-like, suitable for scalable reads/writes without relational joins."

Trap-safe line:
"It was not only a simple CRUD service; CRUD supported the risk-scoring workflow."

### Q6. How did you design DynamoDB access?

Answer:
"For DynamoDB, the first step was identifying access patterns. We needed to fetch questionnaire or risk records by a unique business identifier, retrieve customer-related risk data, and update records after calculation. Based on that, the primary key was designed around high-cardinality identifiers so records were distributed well.

If we needed alternate lookups, we would use a GSI instead of scanning the whole table. We avoided relational thinking like joins. Data that was read together was stored together where appropriate, because DynamoDB performs best when the item model matches access patterns."

Follow-up answers:
- Partition key: "A unique high-cardinality id such as questionnaire id, customer id plus contextual identifier, or risk request id depending on table design."
- Non-key query: "Use GSI for known alternate access pattern; avoid scan in online API path."
- Hot partitions: "Avoid low-cardinality keys like status alone as partition key."

Trap-safe line:
"DynamoDB design starts from query patterns, not from normalized table design."

### Q7. How did you implement CRUD APIs with DynamoDB?

Answer:
"The APIs were implemented with a layered structure. The controller handled HTTP and validation, the service handled business rules and risk logic, and the repository/client layer handled DynamoDB operations. Create stored the questionnaire input with metadata. Read used key-based lookup. Update used validated fields and avoided blindly overwriting complete records unless that was intended. Delete or status changes depended on business rules.

For not-found cases, we returned a clear 404. For invalid input, 400. For duplicate or conflicting operations, 409 could be used depending on the scenario. We also handled DynamoDB exceptions and returned safe application-level errors."

Follow-up answers:
- GET: "Prefer key lookup/query; avoid scan."
- PUT/PATCH: "PUT replaces known resource, PATCH changes selected fields; in practice we used update semantics carefully."
- DELETE: "Could be hard delete or soft delete depending on audit requirement; in risk systems soft delete/status is often safer."

Trap-safe line:
"A blind save can overwrite data, so updates must be controlled."

### Q8. How did you ensure clean API design and maintainable structure?

Answer:
"We separated responsibilities clearly. Controllers stayed thin. DTOs represented the API contract. Service classes held business validation and the risk algorithm orchestration. Repository/client classes handled DynamoDB or external calls. Exception handling was centralized so controllers did not repeat error logic.

This structure made changes easier. For example, if a new preference field was added, we updated the DTO, validation, mapper, algorithm input, and tests without mixing HTTP concerns with database logic."

Follow-up answers:
- Packages: "controller, service, repository/client, dto/model, config, exception, util/mapper, test."
- New field: "Update DTO, validation, algorithm mapping, persistence mapping, tests, and contract docs if available."
- Code review: "Checked null handling, API status codes, algorithm readability, edge cases, and tests."

Trap-safe line:
"Maintainability means localizing change."

### Q9. You mention 10+ Spring Boot microservices and 500K+ daily requests. What was your architecture?

Answer:
"The architecture had multiple Spring Boot services separated by domain responsibility. Services exposed REST APIs, were secured through OAuth2/JWT validation, and were deployed as containerized services through CI/CD pipelines. Some services communicated with external systems or databases like DB2 in legacy flows, DynamoDB for newer flows, and MySQL where relational storage was required.

For 500K+ daily requests, the focus was on stateless service design, horizontal scaling, efficient data access, timeouts for external calls, structured logging, and automated deployment. Each service had its own codebase/module responsibility and could be deployed independently through Bamboo."

Follow-up answers:
- Responsibilities: "ContactUs handled contact/customer interaction flow; Active Risk handled preference intake and risk scoring; other services handled domain-specific backend operations."
- Communication: "Mostly REST. Kafka can be discussed as event-driven knowledge if used in a relevant module, but do not force it into CTU if not used."
- Monitoring: "Logs, health checks, deployment status, and application metrics where available."

Trap-safe line:
"I should explain services by responsibility, not just by technology names."

### Q10. How did microservices improve reliability and maintainability?

Answer:
"They improved maintainability by reducing the size of each deployable unit and giving each service a clearer responsibility. In ContactUs, the wrapper service allowed us to renew endpoints without disturbing the full legacy system immediately. That made phase-wise migration possible.

Reliability improved because changes could be tested and released for a smaller area. The trade-off was operational complexity: more deployments, logs, configs, and inter-service failure points. We handled that with CI/CD gates, tests, code reviews, health checks, and clearer API contracts."

Follow-up answers:
- Independent deployment: "Smaller releases and faster rollback."
- Drawbacks: "Distributed debugging, network failures, config drift."
- Debugging: "Correlation id/log search, request payload, timestamps, deployment history."

Trap-safe line:
"Microservices helped because of boundaries and deployment control, not because microservices are magic."

### Q11. How did you secure microservices using OAuth2?

Answer:
"The services acted as protected resource servers. A client obtained an access token from the authorization server. When a request reached our Spring Boot API, the service validated the token signature, expiry, issuer/audience, and then checked scopes or roles before allowing access to protected endpoints.

OAuth2 defines the authorization flow, while JWT is commonly the token format. A 401 means the token is missing, invalid, or expired. A 403 means the token is valid but the user/client does not have permission for that operation."

Follow-up answers:
- Resource server: "The API that protects resources and validates access tokens."
- Claims: "sub/client id, scope/roles, exp, iss, aud."
- Service-to-service: "Usually client credentials grant with service-specific scopes."

Trap-safe line:
"OAuth2 does not encrypt payloads; HTTPS/TLS protects data in transit."

### Q12. How did you deploy microservices on AWS ECS?

Answer:
"The deployment flow was: code commit, Bamboo pipeline trigger, build the Spring Boot application, run unit/integration tests, package the jar, build Docker image, push image to registry, update ECS task definition, and deploy the ECS service. ECS then maintained the desired number of running tasks.

The ECS task definition described the container image, CPU/memory, environment variables, ports, and logging configuration. The ECS service managed rolling deployment and replaced unhealthy tasks."

Follow-up answers:
- Task definition: "Blueprint for running container."
- Task vs service: "Task is running instance; service maintains desired count and deployment."
- Rollback: "Deploy previous stable image/task definition."

Trap-safe line:
"We deploy containers to ECS, not raw source code."

### Q13. You used CompletableFuture and custom executors. Why?

Answer:
"We used CompletableFuture when multiple independent I/O calls could run in parallel. If call A, B, and C do not depend on each other, doing them sequentially increases response time. With CompletableFuture, we triggered them concurrently and combined results after completion.

We used a custom executor instead of relying blindly on the common pool because production services need controlled thread count, queue behavior, naming, and isolation. This prevents blocking I/O from affecting unrelated async work."

Follow-up answers:
- Parallelized calls: "Independent external service/database lookups used to prepare one response."
- Not parallel stream: "Parallel stream uses common ForkJoinPool and gives less control."
- Executor sizing: "Based on I/O-bound nature, expected concurrency, downstream limits, and performance testing."

Trap-safe line:
"Async helps latency for independent I/O; it does not reduce actual downstream processing time."

### Q14. Explain CompletableFuture methods you used.

Answer:
"I used `supplyAsync` when a task returned data, `runAsync` when no result was needed, `thenApply` for transforming a result, `thenCompose` when the next step returned another future, and `allOf` to wait for multiple independent futures. For exception handling, `exceptionally` can return fallback data, while `handle` can inspect both success and failure."

Follow-up answers:
- `thenApply` vs `thenCompose`: "`thenApply` maps value; `thenCompose` flattens dependent async operation."
- `allOf`: "Waits for all; then collect each future result."
- Exceptions: "Exception propagates through dependent stages unless handled."

Trap-safe line:
"Avoid calling `get()` too early because it blocks and removes the benefit of async."

### Q15. What did you do to improve performance by 30%?

Answer:
"The improvement came from reducing unnecessary waiting and inefficient lookups. In some flows, independent calls were previously sequential, so response time was the sum of all calls. We changed that to concurrent execution with CompletableFuture and a controlled executor. In other places, repeated list searches were replaced with HashMap or HashSet lookups where the access pattern was suitable.

The important part is that we measured before and after using response time or execution time, then verified that the result was correct with tests and lower-environment validation."

Follow-up answers:
- Baseline: "Existing sequential flow or inefficient lookup time before optimization."
- Metric: "Average/p95 latency or processing time depending on flow."
- Cause: "Compared same scenario before/after and monitored after release."

Trap-safe line:
"I would not quote 30% without explaining what was measured."

### Q16. When would you not use CompletableFuture?

Answer:
"I would not use it when tasks are dependent and must be sequential, when downstream systems cannot handle parallel load, or when the executor is unbounded and can create resource pressure. Async can make a system worse if it increases traffic spikes or hides timeouts.

For strict rate limits, I would prefer controlled batching, throttling, a queue, or sequential flow depending on business priority."

Follow-up answers:
- Dependent calls: "Use chaining or sequential logic."
- Rate limits: "Bounded executor, retry policy, backoff, circuit breaker."
- CPU saturation: "Do not add more threads blindly for CPU-bound work."

Trap-safe line:
"Concurrency must be controlled."

## Skill Answers

### Q17. Why is HashMap faster for lookup than ArrayList?

Answer:
"HashMap uses hash-based bucket lookup, so average lookup by key is O(1). ArrayList search by value is O(n) because it usually scans elements one by one. For example, if I need to repeatedly check whether an id exists, converting the list to a HashSet or HashMap can reduce repeated scans."

Follow-ups:
- Worst case: "Bad collisions can degrade, but Java 8 treeifies large collision buckets."
- Collision: "Multiple keys can land in same bucket; equals decides actual match."
- Immutable key: "If key fields change after insertion, lookup can fail."

Trap-safe line:
"O(1) is average case, not a universal guarantee."

### Q18. ArrayList vs LinkedList: when to use what?

Answer:
"ArrayList is better for random access and iteration because it uses an internal array and has good memory locality. LinkedList is useful for frequent insertion/removal when you already have the node position, but in normal application code ArrayList is often faster because finding the position in LinkedList is still O(n)."

Follow-ups:
- Random access: "ArrayList O(1), LinkedList O(n)."
- Middle insertion: "LinkedList insert after reaching node is O(1), but reaching is O(n)."
- Memory: "LinkedList has extra node pointers."

Trap-safe line:
"LinkedList is not automatically faster for insertions."

### Q19. HashSet internally uses what?

Answer:
"HashSet internally uses HashMap. The set element becomes the key, and a dummy constant object is stored as value. Uniqueness depends on `hashCode` and `equals`."

Follow-ups:
- If equals true but hashCode differs: "Contract is broken; duplicates or lookup issues can happen."
- Null: "HashSet allows one null."
- LinkedHashSet/TreeSet: "LinkedHashSet preserves insertion order; TreeSet sorts elements."

Trap-safe line:
"HashSet does not maintain insertion order."

### Q20. Explain Streams and where you used them.

Answer:
"Streams are a Java 8 API for processing collections declaratively. I used them for filtering, mapping entities or DTOs, collecting ids into sets, grouping records, and reducing boilerplate. For example, instead of manually looping to extract active questionnaire ids, a stream can filter active records and collect ids into a Set.

I avoid streams when the logic has complex branching, side effects, or needs step-by-step debugging."

Follow-ups:
- Stream vs collection: "Stream is a processing pipeline; collection stores data."
- Intermediate/terminal: "`filter`, `map` are intermediate; `collect`, `forEach`, `count` are terminal."
- `map` vs `flatMap`: "`map` transforms one to one; `flatMap` flattens nested streams."

Trap-safe line:
"Streams improve readability, not automatically performance."

### Q21. Optional: good use and bad use.

Answer:
"Optional is useful as a return type when a value may or may not exist, for example repository lookup. It makes absence explicit. I avoid using Optional as entity fields, DTO fields, or method parameters because it complicates serialization and model design."

Follow-ups:
- `orElse` vs `orElseGet`: "`orElse` evaluates argument immediately; `orElseGet` is lazy."
- 404: "Optional empty can map to not-found exception."
- Serializable: "Do not rely on Optional for serialization models."

Trap-safe line:
"Optional reduces null ambiguity, but it is not for every variable."

### Q22. Multithreading basics: Thread vs Runnable vs ExecutorService.

Answer:
"Thread is the actual execution unit. Runnable represents a task without result. ExecutorService manages a pool of threads and executes submitted tasks. In production, ExecutorService is preferred because we can control thread count, reuse threads, shut down gracefully, and manage concurrency better."

Follow-ups:
- Fixed vs cached: "Fixed has bounded thread count; cached can grow and must be used carefully."
- Shutdown: "`shutdown()` for graceful, `shutdownNow()` attempts immediate interruption."
- Race condition: "Multiple threads update shared state without proper synchronization."

Trap-safe line:
"Creating raw threads per request is dangerous in server apps."

### Q23. Explain Spring Boot request flow.

Answer:
"A request first reaches filters, then DispatcherServlet. DispatcherServlet finds the matching controller method using handler mapping. JSON request body is converted to Java DTO using message converters like Jackson. Validation runs if annotations like `@Valid` are used. The controller calls service logic, service calls repository/client, and response is converted back to JSON."

Follow-ups:
- DispatcherServlet: "Central front controller in Spring MVC."
- Controller/service/repository: "HTTP, business logic, persistence."
- Exception: "`@ControllerAdvice` maps exceptions to responses."

Trap-safe line:
"Controller should coordinate, not contain heavy business logic."

### Q24. What is dependency injection and why use it?

Answer:
"Dependency injection means Spring provides required objects instead of classes creating them manually. This reduces coupling and makes testing easier. I prefer constructor injection for required dependencies because it makes dependencies explicit and supports immutability."

Follow-ups:
- Bean scopes: "Singleton default, prototype, request, session."
- Circular dependency: "Usually a design smell; refactor responsibilities."
- Mocking: "Constructor injection makes Mockito unit tests simple."

Trap-safe line:
"Field injection works, but constructor injection is cleaner for required dependencies."

### Q25. `@Component`, `@Service`, `@Repository`, `@Controller` differences.

Answer:
"All are Spring stereotype annotations and create beans. `@Component` is generic. `@Service` marks business logic. `@Repository` marks persistence layer and can help with exception translation. `@Controller` or `@RestController` marks web layer."

Follow-ups:
- `@RestController`: "Combines `@Controller` and `@ResponseBody`."
- Semantic use: "Helps readability and tooling."
- Repository behavior: "Persistence exception translation."

Trap-safe line:
"They are not just decoration; they communicate layer responsibility."

### Q26. Spring Boot configuration: profiles and properties.

Answer:
"Profiles allow different configuration for dev, QA, and prod. Common defaults can stay in `application.yml`, while environment-specific values go into profile files or environment variables. Secrets should come from secure stores or environment/secret management, not from committed property files."

Follow-ups:
- ECS: "Pass environment variables or secrets into task definition."
- `@Value` vs `@ConfigurationProperties`: "`@ConfigurationProperties` is better for grouped config."
- Precedence: "Command-line/env/profile values can override defaults."

Trap-safe line:
"Never commit production credentials."

### Q27. Exception handling in REST APIs.

Answer:
"I use centralized exception handling with `@ControllerAdvice`. Validation errors return 400 with field-level details. Not-found returns 404. Unauthorized/forbidden return 401/403. Unexpected exceptions return a safe 500 response while full details are logged internally."

Follow-ups:
- Logging: "Log correlation id, request context, stack trace internally."
- Downstream timeout: "Map to 504 or service-specific error depending on gateway/design."
- Avoid exposing: "Stack trace, internal SQL/table names, secrets."

Trap-safe line:
"Client response should be safe; logs can be detailed."

### Q28. JPA vs Hibernate.

Answer:
"JPA is a specification for ORM in Java. Hibernate is an implementation of JPA. An entity represents a database table row, and the persistence context tracks managed entities. Dirty checking means Hibernate detects changes to managed entities and flushes updates during transaction commit."

Follow-ups:
- Entity states: "Transient, persistent, detached, removed."
- First-level cache: "Persistence context cache per session/entity manager."
- Lazy loading: "Related data fetched when accessed inside active session."

Trap-safe line:
"JPA is the standard; Hibernate is the provider."

### Q29. Lazy vs eager loading.

Answer:
"Lazy loading fetches related data only when needed. Eager loading fetches it immediately. Lazy is usually better by default because it avoids unnecessary data, but it can cause LazyInitializationException outside a transaction or N+1 queries if not handled properly."

Follow-ups:
- N+1: "One query for parent plus one query per child."
- Fix: "Fetch join, entity graph, batch fetching, or query-specific DTO."
- Why not eager: "Can load too much data and hurt performance."

Trap-safe line:
"Choose fetch strategy per use case."

### Q30. Transaction management in Spring.

Answer:
"`@Transactional` opens a transaction around a method through Spring proxy. If the method completes, transaction commits. If unchecked exception occurs, it rolls back by default. Checked exceptions need rollback configured explicitly if required."

Follow-ups:
- Self-invocation: "Internal method call bypasses proxy, so transaction may not apply."
- Propagation: "REQUIRED joins existing or creates new; REQUIRES_NEW creates independent transaction."
- Isolation: "Controls visibility between concurrent transactions."

Trap-safe line:
"Transactional behavior depends on proxy boundaries."

### Q31. How do you design a production-grade REST API?

Answer:
"I start with resource modeling and consumer use cases. Then I define endpoint names, HTTP methods, request/response DTOs, validation, status codes, pagination/filtering for lists, authentication/authorization, error response format, logging, and tests. I also think about idempotency for retry-sensitive operations."

Follow-ups:
- PUT vs PATCH: "PUT full replace, PATCH partial update."
- 400 vs 409: "400 invalid request; 409 conflict with current state."
- Duplicate requests: "Use idempotency key or conditional write."

Trap-safe line:
"A good API contract is stable even if internal implementation changes."

### Q32. JWT structure and validation.

Answer:
"JWT has header, payload, and signature. Header has algorithm/type, payload has claims, and signature proves token integrity. JWT is signed, not encrypted by default, so sensitive data should not be placed in payload."

Follow-ups:
- Expiry: "Validate `exp`; reject expired tokens."
- Audience: "Ensures token is intended for this API."
- Revocation: "Short expiry, token blacklist, introspection, or authorization-server controls depending on design."

Trap-safe line:
"Anyone can decode JWT payload; signature prevents tampering."

### Q33. OAuth2 grant types.

Answer:
"Authorization Code is used when a user logs in through a client application, often with PKCE for security. Client Credentials is used for service-to-service communication where no user is involved. Refresh token is used to obtain new access tokens without forcing login again."

Follow-ups:
- Scope vs role: "Scope is permission granted to client/token; role usually represents user authority."
- Access token vs ID token: "Access token authorizes APIs; ID token identifies user in OIDC."
- PKCE: "Protects authorization code flow for public clients."

Trap-safe line:
"Do not use ID token as API authorization token."

### Q34. Explain your Bamboo CI/CD pipeline.

Answer:
"The Bamboo pipeline typically started after code commit. It checked out code, built the application, ran tests, generated artifact, built Docker image if container deployment was required, pushed the image/artifact, and then deployed to the target environment with approvals or environment-specific stages. If tests failed, deployment stopped."

Follow-ups:
- Stages: "Build, unit test, quality checks, package, image build, deploy."
- Failure: "Fix code/test/config, rerun pipeline; do not manually bypass gates."
- Rollback: "Redeploy previous stable artifact/image."

Trap-safe line:
"CI/CD includes quality gates, not only deployment automation."

### Q35. Dockerize a Spring Boot app. What goes in the Dockerfile?

Answer:
"A simple Dockerfile uses a JDK/JRE base image, copies the built jar, exposes the application port, and runs `java -jar app.jar`. In production, we use environment variables for profiles/config, avoid hardcoding secrets, keep image small, and send logs to stdout/stderr for container logging."

Follow-ups:
- Profile: "Pass `SPRING_PROFILES_ACTIVE` or env variables."
- Image size: "Use slim runtime image/multi-stage build."
- Health: "Spring Boot actuator health endpoint can be used."

Trap-safe line:
"Build once, configure per environment."

### Q36. AWS ECS fundamentals.

Answer:
"ECS is a container orchestration service. A cluster is the logical group. A task definition describes how to run the container. A task is a running instance of that definition. A service maintains desired task count and handles deployments/restarts."

Follow-ups:
- Rolling deployment: "Start new tasks, drain/stop old tasks based on deployment config."
- Unhealthy task: "Service replaces it."
- Logs: "Usually sent to CloudWatch through logging driver."

Trap-safe line:
"ECS schedules containers, not virtual machines directly."

### Q37. IAM basics.

Answer:
"IAM controls access in AWS. A user is a human or long-term identity, a role is assumed temporarily by services or users, and policies define allowed actions/resources. For ECS, using a task role is safer than storing access keys inside the app."

Follow-ups:
- S3/DynamoDB access: "Attach least-privilege policy to task role."
- Least privilege: "Allow only needed table/bucket actions."
- Resource policy: "Policy attached to resource like S3 bucket."

Trap-safe line:
"Avoid long-lived keys in application config."

### Q38. S3 and EC2 questions.

Answer:
"S3 is object storage for files/objects. EC2 is virtual server compute. EBS is block storage attached to EC2. ECS can run containers on managed capacity or EC2/Fargate depending on setup. For S3 security, use IAM policies, bucket policies, encryption, block public access, and pre-signed URLs when temporary access is needed."

Follow-ups:
- S3 vs EBS: "Object vs block storage."
- Pre-signed URL: "Temporary limited access to an object."
- EC2 vs ECS: "EC2 runs servers; ECS orchestrates containers."

Trap-safe line:
"S3 is not relational storage."

### Q39. DynamoDB partition key and sort key.

Answer:
"Partition key decides data distribution and is required. Sort key is optional and allows multiple related items under the same partition key with ordered/range queries. Good partition keys have high cardinality and distribute traffic evenly."

Follow-ups:
- Composite key: "Use when one entity has multiple related records."
- Hot partition: "Too much traffic to one partition key."
- Query vs scan: "Query uses key condition; scan reads broadly and is expensive."

Trap-safe line:
"Do not use low-cardinality status as the only partition key."

### Q40. DynamoDB update and concurrency.

Answer:
"To prevent lost updates, use conditional expressions or optimistic locking. For example, update only if version equals expected version, or create only if item does not already exist. If the condition fails, DynamoDB returns conditional check failure and the API can return conflict."

Follow-ups:
- Duplicate prevention: "Conditional put with attribute_not_exists."
- Retry timeout: "Use idempotency key."
- Audit history: "Store versioned records or separate audit items."

Trap-safe line:
"Blind overwrites are risky."

### Q41. What is Kafka used for?

Answer:
"Kafka is used for asynchronous event streaming between systems. Producers write events to topics. Topics are split into partitions. Consumers read events and track offsets. Consumer groups allow parallel consumption where each partition is consumed by one consumer in the group."

Follow-ups:
- Offset: "Position of consumed message in partition."
- Consumer lag: "Difference between latest offset and processed offset."
- Duplicate messages: "Make consumers idempotent."

Trap-safe line:
"Kafka gives durable event log, but consumers still need correct processing logic."

### Q42. How would you integrate Kafka with microservices?

Answer:
"Use Kafka when a process should be asynchronous and decoupled. For example, after a risk result is calculated, an event could notify another service without blocking the API response. The event should have a clear schema, versioning strategy, key for ordering if needed, retry handling, and dead-letter topic for failed messages."

Follow-ups:
- REST vs event: "REST for immediate request/response; Kafka for async workflows."
- Consumer down: "Messages remain in topic based on retention; consumer resumes from offset."
- DLT: "Stores failed messages after retries."

Trap-safe line:
"Design consumers to handle duplicates."

### Q43. JUnit and Mockito: how did you test services?

Answer:
"For unit tests, I tested service methods with JUnit and Mockito. I mocked dependencies like repository/client classes and verified business logic, validation, success response, and exception paths. I avoided mocking the method under test itself."

Follow-ups:
- `@Mock` vs `@MockBean`: "`@Mock` is plain Mockito; `@MockBean` replaces Spring bean in application context."
- Integration: "Tests multiple layers with Spring context or real/mocked external dependency."
- Private methods: "Test through public behavior; refactor if private logic is too complex."

Trap-safe line:
"A good unit test checks behavior and edge cases, not only happy path."

### Q44. Integration testing for Spring Boot microservices.

Answer:
"Integration tests validate that multiple layers work together. For REST endpoints, we can use `@SpringBootTest` with MockMvc or TestRestTemplate. For persistence, use test database/Testcontainers where available, or controlled mocks for external services. In CI, integration tests must be stable and isolated."

Follow-ups:
- Sliced tests: "`@WebMvcTest` for controller slice, `@DataJpaTest` for repository slice."
- MockMvc: "Tests MVC layer without starting full server."
- Stability: "Controlled data, no dependency on shared unstable environment."

Trap-safe line:
"Do not make every test a full integration test; keep scope intentional."

### Q45. Mutation testing.

Answer:
"Mutation testing checks test quality by making small changes to production code and seeing whether tests fail. If a mutant survives, it means tests may not be strong enough to catch a logic change. This is useful because line coverage alone can be high even when assertions are weak."

Follow-ups:
- Surviving mutant: "Add stronger assertion or edge-case test."
- Example: "Changing `>` to `>=` in risk threshold should fail tests if boundary cases are covered."
- Value: "Improves confidence in business logic tests."

Trap-safe line:
"Coverage shows code was executed; mutation testing checks whether tests detect wrong behavior."

### Q46. Code review questions.

Answer:
"In code review, I check correctness first: business logic, edge cases, API contract, error handling, security, transactions, and tests. Then I check maintainability: naming, layering, duplication, and readability. Formatting matters, but it is not the main goal."

Follow-ups:
- Disagreement: "Use objective reasoning, examples, benchmark, or senior input."
- Accepted feedback: "Mention improving validation/test/structure based on review."
- Deadline: "Focus on risk areas first."

Trap-safe line:
"Code review is shared ownership, not personal criticism."

## System Design Answers

### Q47. Design a risk questionnaire backend for 500K daily requests.

Answer:
"I would design a Spring Boot microservice with OAuth2/JWT security. The service would expose endpoints to submit questionnaire/customer preference data, retrieve data, update allowed fields, calculate risk, and fetch risk result/status. The service layer would validate input and run the custom risk algorithm. DynamoDB would store questionnaire and risk records using keys based on access patterns.

For scalability, the app should be stateless and deployed on ECS with horizontal scaling. DynamoDB capacity mode should match traffic, and APIs should use key-based queries with pagination. CI/CD would run tests before deployment. Logs should include correlation ids, and metrics should track latency, errors, and downstream failures."

Follow-up answers:
- Read/write ratio: "Estimate based on submit vs fetch/status traffic."
- Caching: "Cache reference/config data, not sensitive changing customer risk data unless rules allow."
- Bottlenecks: "Risk algorithm CPU, DynamoDB hot key, downstream calls, auth validation."

Trap-safe line:
"First define access patterns, then choose database design."

### Q48. A downstream service is slow. What do you do?

Answer:
"First I confirm impact through logs and latency metrics. Then I check whether slowness is from our code, network, or downstream dependency. Immediate protections are timeout, bounded retry with backoff, fallback if business allows, and circuit breaker for repeated failures. I would also ensure our thread pools are not exhausted."

Follow-up answers:
- Timeout: "Set realistic connect/read timeout."
- Retry: "Retry only transient failures, with backoff and max attempts."
- API response: "Return graceful error or partial response depending on business."

Trap-safe line:
"Blind retries can increase load and worsen outage."

### Q49. Production API returns intermittent 500 errors. How do you debug?

Answer:
"I start with timeline and impact: when it started, which endpoint, how many users, and whether a deployment happened. Then I check logs using correlation id, inspect stack traces, request patterns, DB/downstream errors, memory/thread metrics, and recent config changes. After identifying root cause, I reproduce with similar input, add or update tests, deploy fix, and monitor."

Follow-up answers:
- Separate client/server: "4xx means client/request issue; 5xx means server/downstream/unhandled issue."
- Verify fix: "Regression test plus monitoring after deployment."
- Communication: "Share impact, root cause, ETA, and fix status."

Trap-safe line:
"Do not jump to code change before confirming pattern and root cause."

### Q50. Duplicate records are created in DynamoDB. How do you fix?

Answer:
"First identify why duplicates happen: client retry, missing uniqueness in key design, or race condition. In DynamoDB, I would model uniqueness using a key or conditional write. For create, use `attribute_not_exists` so the item is created only if it does not already exist. For retries, use an idempotency key so the same request returns the same result instead of creating a new record."

Follow-up answers:
- Timeout retry: "Client may retry after not receiving response even if first write succeeded."
- Same result: "Store request id/idempotency key with result."
- Arbitrary uniqueness: "May need separate uniqueness item or GSI design depending on query."

Trap-safe line:
"DynamoDB does not provide relational unique constraints across any random field."

## Behavioral Answers

### Q51. Tell me about yourself.

Answer:
"I am a Java backend developer with around 5 years of experience, mainly in Java 8, Spring Boot, REST APIs, microservices, OAuth2 security, AWS deployment, and testing. In my current role at Capgemini, I worked on backend modernization and API development projects.

One key project was ContactUs modernization, where we created a Spring Boot wrapper service over a legacy DB2-backed system in phase 1 and renewed the external endpoints. Later, the service was upgraded toward DynamoDB in phase 2. Another key project was Active Risk Questionnaire, where we built 5 APIs to capture customer preference and purchase-related data and determine risk using a custom algorithm.

I am comfortable with hands-on development, debugging, code reviews, JUnit/Mockito testing, CI/CD pipelines, and collaborating in Agile teams."

Follow-up answers:
- Why Accenture: "I want to work on larger enterprise backend systems and cloud/microservices transformation projects where my Java and Spring Boot experience fits well."
- Why change: "I am looking for broader technical exposure and more challenging backend ownership."
- Preferred work: "Java backend services, API design, performance optimization, and cloud-deployed microservices."

Trap-safe line:
"Keep this under 90 seconds."

### Q52. Explain a difficult production issue.

Answer template:
"In one backend flow, we observed intermittent failures/latency around an API. The impact was that users experienced delayed or failed responses. I started by checking logs with timestamps and request identifiers, then compared the failure pattern with recent deployment/config changes. We found the issue was related to [validation mismatch/downstream timeout/data mapping/thread pool/external dependency]. The fix was [specific fix]. After that, we added tests/monitoring so the same issue would be caught earlier."

Use one real version:
"For a wrapper service, a realistic issue is legacy error mapping. The legacy system returned technical errors that were not suitable for REST consumers. We standardized error mapping in the service layer and added tests for legacy failure responses."

Trap-safe line:
"Own the investigation, do not blame another team."

### Q53. Tell me about mentoring or knowledge sharing.

Answer:
"I conducted internal knowledge-sharing sessions on Java best practices, Stream API, and backend development concepts. The goal was to help team members write cleaner and more maintainable Java code. I used examples from our codebase, such as replacing repeated loops with readable stream operations or using proper collection types for lookup-heavy logic.

I also helped onboard new members by explaining service structure, debugging flow, API contracts, and testing approach."

Follow-up answers:
- Explaining complex topics: "Start with use case, then code example, then trade-offs."
- Impact: "Improved consistency in code review and reduced repeated mistakes."
- Mentoring during deadlines: "Keep sessions focused and document reusable notes."

Trap-safe line:
"Give examples, not just 'I mentored people.'"

### Q54. Conflict in code review.

Answer:
"If there is disagreement in code review, I keep the discussion objective. I explain the risk or benefit in terms of readability, performance, security, testability, or API contract. If both approaches are valid, I suggest a small benchmark, checking team standards, or taking input from a senior developer. I also accept feedback when the other point is stronger."

Follow-up answers:
- Example: "Choosing between complex stream chain and readable loop; I would prefer readability if logic is complex."
- Urgent deadline: "Prioritize correctness/security issues first, defer cosmetic changes if needed."
- Accepted feedback: "Mention adding validation, improving test case, or simplifying logic."

Trap-safe line:
"Code review is about code quality, not winning an argument."

## Short Answers for Common Traps

**Did you migrate CTU completely from DB2 in phase 1?**
"No. Phase 1 was endpoint modernization using a Spring Boot wrapper over the legacy DB2-backed flow. DynamoDB came in a later phase when the microservice was upgraded."

**Was CTU a pure microservice in phase 1?**
"It was a modernization step toward microservices. Externally it behaved like a Spring Boot REST service, but internally it still depended on the legacy DB2-backed flow."

**What were the Active Risk Questionnaire endpoints?**
"The exact naming can vary by project, but the 5 functional endpoints covered customer preference/questionnaire submission, retrieval, update, risk calculation/result, and status/details or management flow."

**What was the risk algorithm?**
"It was a custom business-rule algorithm. It evaluated customer preferences and purchase-related inputs against defined risk conditions/weights/thresholds and returned a risk result. I should explain the logic at a business-rule level without exposing confidential formulas."

**How do you prove you worked on the project?**
"Explain request flow, endpoint purpose, DTO fields, validation rules, error handling, database/access pattern, one bug, one test, and one deployment issue."

**What if interviewer asks for confidential client details?**
"I can explain the architecture and technical approach, but I cannot share confidential client data or proprietary rule values."

## Two-Minute Project Scripts

### CTU Script

"ContactUs modernization was a phased backend modernization project. In phase 1, we created a Spring Boot wrapper service on top of a legacy DB2-backed flow. The goal was to renew the external endpoints and provide consumers with clean REST APIs without doing a risky big-bang replacement of the legacy system. My contribution was implementing backend endpoint logic, DTOs, validation, mapping to legacy format, response normalization, exception handling, tests, and CI/CD support.

The important technical challenge was keeping old business behavior intact while exposing a cleaner API contract. We used a layered structure so controllers handled HTTP, services handled orchestration, and helper/client logic isolated legacy interaction. Later, in phase 2, the microservice was upgraded toward DynamoDB persistence, where access-pattern-based design became important."

### Active Risk Questionnaire Script

"Active Risk Questionnaire was a Spring Boot microservice with 5 main endpoints. It collected customer preference and purchase-related input, stored and retrieved questionnaire details, and used a custom business algorithm to determine risk. My work involved REST API development, validation, service-layer business logic, DynamoDB integration, exception handling, unit/integration testing, and maintaining clean code structure.

The key part was not just CRUD. The service had to validate customer inputs, map them into the risk algorithm, calculate or retrieve risk results, and return consistent responses for downstream consumers. DynamoDB was suitable because access was mostly key-based/document-style, and we designed the table around known access patterns."

## Last-Day Revision Checklist

- CTU phase 1: wrapper service, legacy DB2 internal flow, renewed endpoints.
- CTU phase 2: DynamoDB upgrade.
- Active Risk: 5 endpoints, customer preferences, purchase data, custom risk algorithm.
- OAuth2: resource server validates JWT/scopes.
- CompletableFuture: independent I/O calls, custom executor, timeout/error handling.
- DynamoDB: key design, query not scan, conditional write.
- ECS: Docker image, task definition, service, rolling deployment.
- Testing: JUnit, Mockito, integration tests, mutation testing concept.
- Performance: baseline, change, metric, verification.
- Behavioral: production issue, mentoring, code review conflict.


# Accenture Java Backend Developer Interview Prep

Profile focus: 5 years Java backend experience, Spring Boot microservices, Java 8, OAuth2, AWS ECS/S3/IAM/EC2, DynamoDB, MySQL, Kafka, CI/CD with Bamboo, Docker, JUnit/Mockito, code quality, Agile delivery.

Use this as a defense document. For every answer, connect back to one real incident: what problem existed, what you changed, what trade-off you made, and how you verified it.

## How to Answer Deep Interview Questions

Strong answer structure:
1. Context: "In my project, this came up when..."
2. Decision: "We chose X because..."
3. Implementation: "At code/config level, I did..."
4. Trade-off: "The risk was..., so we handled it by..."
5. Result: "We measured improvement by..."

Avoid:
- Saying "we used microservices for scalability" without naming service boundaries.
- Claiming OAuth2 without explaining token validation, scopes/roles, and resource server flow.
- Saying "used DynamoDB" without explaining partition key, access pattern, indexes, and consistency.
- Saying "improved performance by 30%" without baseline, metric, and change.
- Saying "CI/CD" without build, test, artifact, deploy, rollback, and approval steps.

## Project-Based Questions

### 1. ContactUs Service Modernization

**Q1. Explain the ContactUs modernization project end to end.**

Expected answer:
You migrated a legacy monolithic ContactUs module into a Spring Boot microservice. Cover why it was migrated, what APIs were exposed, how business logic and POJOs were separated, how source control and Bamboo deployments worked, and how the migration improved maintainability/scalability.

Follow-ups:
- What exact functionality moved from monolith to microservice?
- How did you decide the service boundary?
- What data was owned by ContactUs and what data came from other services?

Deep checks:
- Draw the request flow from UI/client to ContactUs API to database/external services.
- What endpoint had the most business logic and how did you test it?
- What was the rollback plan if the new service failed after release?

Traps:
- Do not say "we converted the whole monolith." Say you carved out a focused domain/service.
- Do not overclaim event-driven architecture unless it actually used messaging.

Best answer angle:
"The main goal was to isolate ContactUs responsibilities from the larger monolith, expose REST endpoints, move business rules into service classes, validate request/response contracts, and automate deployment through Bamboo so releases became smaller and safer."

**Q2. What challenges did you face while migrating from monolith to microservice?**

Follow-ups:
- How did you handle dependencies still inside the monolith?
- Did you use strangler pattern, parallel run, or direct cutover?
- How did you maintain API compatibility for consumers?

Deep checks:
- What config changed between old and new deployment?
- How did you compare old vs new responses?
- What logs or metrics proved the new service worked?

Traps:
- Avoid vague "dependency issues." Name examples: shared DB tables, shared utility logic, validation rules, session assumptions, deployment coupling.

Good answer:
"The main challenge was separating business logic that was previously tightly coupled. We identified independent ContactUs use cases, created DTOs and service-layer methods, validated behavior through unit/integration tests, and released with controlled deployment so consumer impact was minimal."

**Q3. How did you design REST APIs for ContactUs?**

Follow-ups:
- Which HTTP methods and status codes did you use?
- How did you validate request payloads?
- How did you version or protect the contract?

Deep checks:
- What is the difference between DTO, entity, and POJO in your project?
- How did you handle null or invalid fields?
- What error response format did you use?

Traps:
- Do not say POST for everything.
- Do not expose entity classes directly if asked about clean API design; prefer DTOs.

Good answer:
"We kept controller methods thin, used DTOs for request/response, Bean Validation for mandatory fields, service classes for business logic, and consistent HTTP codes like 200, 201, 400, 401/403, 404, and 500 depending on the scenario."

**Q4. What did you personally implement in ContactUs?**

Follow-ups:
- Which classes did you change?
- What bug did you fix?
- What test did you write?

Deep checks:
- Explain one method line by line: controller to service to repository/client.
- What exception path did you handle?
- What edge case did production reveal?

Traps:
- Avoid "team did everything." Interviewers want ownership.

Good answer:
"My contribution was implementing API endpoints, service-layer validation/business rules, request/response models, tests, and supporting CI/CD changes. In code review I focused on keeping controller logic minimal and moving reusable logic to services/helpers."

### 2. Active Risk Questionnaire API Development

**Q5. Explain the Active Risk Questionnaire project.**

Expected answer:
Spring Boot microservice to manage risk questionnaire data with CRUD APIs integrated with AWS DynamoDB. Emphasize access patterns, validation, maintainable code, downstream integration, and reliability.

Follow-ups:
- What was a questionnaire record structure?
- What were the main CRUD endpoints?
- Why DynamoDB instead of MySQL?

Deep checks:
- What was your partition key and sort key?
- Did you use GSI/LSI? Why?
- How did you handle conditional updates or duplicate records?

Traps:
- DynamoDB is not relational. Do not describe joins or normalized relational design.

Good answer:
"The service managed questionnaire records where API access patterns were key-based and high-read/write friendly. DynamoDB was suitable because we needed scalable low-latency access, and the design was driven by query patterns rather than relational joins."

**Q6. How did you design DynamoDB access?**

Follow-ups:
- How did you choose partition key?
- How did you query by non-key attributes?
- How did you prevent hot partitions?

Deep checks:
- Explain eventual vs strongly consistent reads.
- What happens if an item grows too large?
- How did you handle pagination?

Traps:
- Do not say "DynamoDB automatically handles all performance." Bad key design can still fail.

Good answer:
"We started from access patterns: fetch by risk/questionnaire id, update a questionnaire, list records by a business grouping if needed. The primary key was selected for high-cardinality distribution. For alternate lookups we would use a GSI rather than scanning the table."

**Q7. How did you implement CRUD APIs with DynamoDB?**

Follow-ups:
- How did GET differ from query vs scan?
- What did PUT do compared to PATCH?
- How did DELETE behave: hard delete or soft delete?

Deep checks:
- How did you map Java objects to DynamoDB items?
- How did you handle not-found?
- How did you avoid overwriting fields accidentally?

Traps:
- Avoid using scan for normal production API retrieval.

Good answer:
"POST created validated records, GET used key-based retrieval or query, PUT updated known records with validation, and DELETE removed or marked records depending on business rule. We returned clear status codes and avoided scans in regular request paths."

**Q8. How did you ensure clean API design and maintainable structure?**

Follow-ups:
- What packages did you use?
- How did you separate controller, service, repository, DTO, config?
- How did you handle exception mapping?

Deep checks:
- What changed when a new field was added?
- How did you keep downstream compatibility?
- What did you do in code review?

Traps:
- "Clean code" must become concrete: layering, naming, DTOs, validation, tests, exception handling.

Good answer:
"We used layered design: controller for HTTP, service for business rules, repository/client for DynamoDB, DTOs for API contract, config for AWS properties, and centralized exception handling. That made changes localized and easier to test."

### 3. Microservices Platform Work

**Q9. You mention 10+ Spring Boot microservices and 500K+ daily requests. What was your architecture?**

Follow-ups:
- What were the services and their responsibilities?
- How did they communicate?
- How did you deploy and monitor them?

Deep checks:
- What made services loosely coupled?
- What failure happened between services and how did you handle it?
- How was configuration managed per environment?

Traps:
- Do not list technologies only. Explain responsibilities, interactions, deployment, and failure handling.

Good answer:
"The architecture had multiple domain-focused Spring Boot services, secured by OAuth2, containerized, deployed through CI/CD to AWS ECS, and integrated with databases/external services. Loose coupling came from clear API contracts, independent deployment, and keeping business ownership inside each service."

**Q10. How did microservices improve reliability and maintainability?**

Follow-ups:
- How did independent deployment help?
- What were the drawbacks?
- How did you handle distributed debugging?

Deep checks:
- What logs/correlation IDs did you use?
- How did you detect downstream failure?
- What timeout/retry strategy existed?

Traps:
- Microservices are not automatically better. Admit operational complexity.

Good answer:
"The benefit was smaller deployable units and clearer ownership. The trade-off was more operational complexity: inter-service failures, config management, tracing, and deployment coordination. We handled this through logging, CI/CD gates, code reviews, tests, and environment-specific configuration."

**Q11. How did you secure microservices using OAuth2?**

Follow-ups:
- OAuth2 vs JWT: what is the difference?
- Resource server vs authorization server?
- What is 401 vs 403?

Deep checks:
- How does a Spring Boot service validate a token?
- What token claims did you use?
- How did service-to-service auth work?

Traps:
- Do not say "OAuth2 encrypts data." It is an authorization framework, usually with bearer tokens; TLS protects transport.

Good answer:
"The client obtains an access token from the authorization server. Each microservice acts as a resource server, validates the JWT signature/issuer/audience/expiry, then maps scopes or roles to protected endpoints. 401 means unauthenticated or invalid token; 403 means authenticated but not authorized."

**Q12. How did you deploy microservices on AWS ECS?**

Follow-ups:
- What is ECS task definition?
- What is the difference between task and service?
- How did Bamboo fit in?

Deep checks:
- How did the Docker image reach ECS?
- How were environment variables/secrets handled?
- How did rollback work?

Traps:
- Avoid saying "uploaded jar to ECS." Usually jar is packaged into Docker image, pushed to registry, then ECS task definition is updated.

Good answer:
"The pipeline built the Spring Boot application, ran tests, created a Docker image, pushed it to the registry, updated ECS task definition/service, and monitored deployment health. ECS service maintained desired task count and replaced unhealthy tasks."

### 4. Async API Calls and Performance

**Q13. You used CompletableFuture and custom executors. Why?**

Follow-ups:
- What calls were parallelized?
- Why not just use parallel stream?
- How did you size the executor?

Deep checks:
- What is the default executor for CompletableFuture?
- What happens if you block common ForkJoinPool?
- How do you handle timeout and exception?

Traps:
- Do not use async to hide slow code. It helps when independent I/O calls can run concurrently.

Good answer:
"We had independent external service calls that did not depend on each other. Running them sequentially increased latency, so we used CompletableFuture with a named custom executor for controlled concurrency, added exception handling/timeouts, and combined results only after required futures completed."

**Q14. Explain CompletableFuture methods you used.**

Follow-ups:
- `supplyAsync` vs `runAsync`?
- `thenApply` vs `thenCompose`?
- `allOf` vs `anyOf`?

Deep checks:
- How do you collect results after `allOf`?
- How does exception propagation work?
- What is `handle` vs `exceptionally`?

Traps:
- `thenApply` creates nested futures if function itself returns a future; use `thenCompose`.

Good answer:
"For return values we used `supplyAsync`; for transformations `thenApply`; for dependent async calls `thenCompose`; and for combining independent calls `allOf`. Exceptions were handled through `exceptionally` or `handle`, and we avoided blocking until the final aggregation point."

**Q15. What did you do to improve performance by 30%?**

Follow-ups:
- What was the baseline?
- What metric improved: p95 latency, average latency, throughput, CPU?
- How did you know the change caused the improvement?

Deep checks:
- Which algorithm/data structure changed?
- What was the before/after complexity?
- Did it create memory overhead?

Traps:
- Do not quote numbers without measurement context.

Good answer:
"The improvement came from two areas: reducing sequential external-call wait time with async execution, and replacing inefficient lookup logic with HashMap/HashSet-based access where appropriate. We compared before/after latency or execution time in lower environment/performance testing and monitored production after deployment."

**Q16. When would you not use CompletableFuture?**

Follow-ups:
- What if calls depend on each other?
- What if downstream has strict rate limits?
- What if CPU-bound logic is already saturated?

Deep checks:
- How can async worsen a system?
- How do you apply backpressure?
- What happens if the executor queue grows?

Traps:
- Async can increase pressure on downstream systems.

Good answer:
"I would avoid it when the work is dependent, when concurrency would overload a downstream service, or when the executor is not bounded. In such cases sequential processing, batching, rate limiting, or a queue-based approach may be safer."

## Skill-Based Questions

### Java Core, Collections, and Java 8

**Q17. Why is HashMap faster for lookup than ArrayList?**

Follow-ups:
- What is average and worst-case complexity?
- What happens on hash collision?
- Why must keys be immutable?

Deep checks:
- Explain `hashCode` and `equals` contract.
- What changed in Java 8 HashMap collision handling?
- Can HashMap have null keys?

Trap:
- Average lookup is O(1), not guaranteed always.

Answer:
"HashMap uses hashing to locate a bucket, so average lookup is O(1). ArrayList requires scanning unless index is known, so contains/search is O(n). In Java 8, heavy bucket collisions can treeify into a balanced tree, improving worst-case bucket lookup."

**Q18. ArrayList vs LinkedList: when to use what?**

Follow-ups:
- Which is better for random access?
- Which is better for frequent middle insertions?
- Why is LinkedList often slower in practice?

Deep checks:
- Explain memory locality.
- What is resizing in ArrayList?
- How would you remove many elements efficiently?

Trap:
- "LinkedList is always faster for insertion" is incomplete; finding the position is still O(n).

**Q19. HashSet internally uses what?**

Follow-ups:
- How does uniqueness work?
- What if `equals` says true but `hashCode` differs?
- Can HashSet store null?

Deep checks:
- Difference between HashSet, LinkedHashSet, TreeSet.
- How to store custom objects correctly?

Trap:
- HashSet does not preserve order.

**Q20. Explain Streams and where you used them.**

Follow-ups:
- Stream vs collection?
- Intermediate vs terminal operation?
- `map` vs `flatMap`?

Deep checks:
- When can streams hurt readability/performance?
- What are side effects in streams?
- How does lazy evaluation work?

Trap:
- Do not use streams as proof of performance; they are mainly expressive unless carefully measured.

Good answer:
"I used streams for filtering, mapping DTOs, grouping, and reducing boilerplate. I avoided them where debugging, checked exceptions, or complex branching made a normal loop clearer."

**Q21. Optional: good use and bad use.**

Follow-ups:
- Is Optional serializable?
- Should entity fields be Optional?
- `orElse` vs `orElseGet`?

Deep checks:
- Why can `orElse` be expensive?
- How do you return 404 from Optional result?

Trap:
- Optional is not a replacement for all null checks; avoid Optional fields in DTO/entity models.

**Q22. Multithreading basics: Thread vs Runnable vs ExecutorService.**

Follow-ups:
- Why use executor instead of creating threads manually?
- Fixed thread pool vs cached thread pool?
- How do you shut down executor?

Deep checks:
- Race condition example.
- Volatile vs synchronized.
- Deadlock conditions.

Trap:
- Forgetting executor shutdown or using unbounded queues can cause production issues.

### Spring Boot and Spring MVC

**Q23. Explain Spring Boot request flow.**

Follow-ups:
- What does DispatcherServlet do?
- Controller vs Service vs Repository?
- How does validation happen?

Deep checks:
- How does Spring resolve JSON to Java object?
- What is `@ControllerAdvice`?
- How do filters/interceptors fit?

Trap:
- Do not put business logic in controllers.

**Q24. What is dependency injection and why use it?**

Follow-ups:
- Constructor vs field injection?
- What are bean scopes?
- What happens with circular dependency?

Deep checks:
- How does Spring create beans?
- How do you inject configuration properties?
- How do you mock dependencies in tests?

Trap:
- Prefer constructor injection for required dependencies.

**Q25. `@Component`, `@Service`, `@Repository`, `@Controller` differences.**

Follow-ups:
- Are they all beans?
- What extra behavior does `@Repository` provide?
- Why use semantic annotations?

Trap:
- They are stereotypes; semantic use improves readability and can enable exception translation.

**Q26. Spring Boot configuration: profiles and properties.**

Follow-ups:
- How did you separate dev/QA/prod?
- Environment variable vs property file?
- How do you avoid committing secrets?

Deep checks:
- Property precedence.
- `@Value` vs `@ConfigurationProperties`.
- How did this work in ECS?

Trap:
- Never say secrets are stored in plain application.properties.

**Q27. Exception handling in REST APIs.**

Follow-ups:
- How do you return consistent error response?
- Checked vs unchecked exceptions?
- How do you log errors?

Deep checks:
- What should not be exposed in error response?
- How do you map validation errors?
- How do you handle downstream timeout?

Trap:
- Avoid returning stack traces to clients.

### Spring Data JPA, Hibernate, and MySQL

**Q28. JPA vs Hibernate.**

Follow-ups:
- What is an entity?
- What is persistence context?
- What is dirty checking?

Deep checks:
- First-level cache.
- Entity states: transient, persistent, detached, removed.
- Lazy loading issue.

Trap:
- JPA is specification; Hibernate is implementation.

**Q29. Lazy vs eager loading.**

Follow-ups:
- What is N+1 problem?
- How do you fix it?
- What is fetch join?

Deep checks:
- Why not make everything eager?
- How does transaction boundary affect lazy loading?

Trap:
- Eager loading can cause large unnecessary queries.

**Q30. Transaction management in Spring.**

Follow-ups:
- What does `@Transactional` do?
- Rollback for checked vs unchecked exceptions?
- Propagation types?

Deep checks:
- Why does self-invocation not trigger transactional proxy?
- Read-only transaction benefit?
- Isolation levels?

Trap:
- `@Transactional` works through proxy; internal method calls can bypass it.

### REST API Design and Security

**Q31. How do you design a production-grade REST API?**

Follow-ups:
- Naming conventions?
- Pagination/filtering/sorting?
- Idempotency?

Deep checks:
- PUT vs PATCH.
- 400 vs 422 vs 409.
- How do you handle duplicate requests?

Trap:
- REST is not only URL design; it includes resource modeling, methods, status codes, cacheability, and consistent contracts.

**Q32. JWT structure and validation.**

Follow-ups:
- Header, payload, signature?
- Is JWT encrypted?
- What claims matter?

Deep checks:
- How to handle expiry?
- What is audience claim?
- How to revoke JWT?

Trap:
- JWT is signed, not encrypted by default.

**Q33. OAuth2 grant types.**

Follow-ups:
- Authorization code vs client credentials?
- Which one for service-to-service?
- What is refresh token?

Deep checks:
- Scope vs role.
- Access token vs ID token.
- Why PKCE?

Trap:
- ID token is for authentication/user identity in OIDC, not general API authorization.

### AWS, Docker, and CI/CD

**Q34. Explain your Bamboo CI/CD pipeline.**

Follow-ups:
- What stages did it have?
- Where did unit tests run?
- What happened after build failure?

Deep checks:
- Artifact versioning.
- Deployment approvals.
- Rollback process.

Trap:
- CI/CD is not only "auto deploy"; quality gates matter.

**Q35. Dockerize a Spring Boot app. What goes in the Dockerfile?**

Follow-ups:
- JAR copy and entrypoint?
- How do you pass profile/env variables?
- How do you reduce image size?

Deep checks:
- JVM memory in containers.
- Health checks.
- Logs in containers.

Trap:
- Do not bake environment-specific secrets into the image.

**Q36. AWS ECS fundamentals.**

Follow-ups:
- Cluster vs service vs task?
- Task definition vs container definition?
- Desired count?

Deep checks:
- How does rolling deployment work?
- What happens when a task becomes unhealthy?
- How are logs collected?

Trap:
- ECS does not run raw source code; it schedules containers.

**Q37. IAM basics.**

Follow-ups:
- User vs role vs policy?
- Why use IAM role for ECS task?
- Least privilege example?

Deep checks:
- How would service access S3/DynamoDB securely?
- What is resource-based policy?

Trap:
- Avoid long-lived access keys in app config.

**Q38. S3 and EC2 questions.**

Follow-ups:
- S3 vs EBS?
- S3 consistency?
- EC2 vs ECS?

Deep checks:
- How to secure S3 bucket?
- How to handle pre-signed URLs?

Trap:
- S3 is object storage, not a file system or relational database.

### DynamoDB

**Q39. DynamoDB partition key and sort key.**

Follow-ups:
- Why high cardinality?
- When use composite key?
- What is hot partition?

Deep checks:
- Query vs scan.
- GSI vs LSI.
- Provisioned vs on-demand capacity.

Trap:
- Bad key design cannot be fixed only by increasing capacity.

**Q40. DynamoDB update and concurrency.**

Follow-ups:
- Conditional expression?
- Optimistic locking?
- Atomic counter?

Deep checks:
- How to prevent lost update?
- What happens on conditional check failure?
- How to model audit history?

Trap:
- Blind overwrite with PUT can lose fields.

### Kafka and Event-Driven Basics

**Q41. What is Kafka used for?**

Follow-ups:
- Topic, partition, offset?
- Consumer group?
- Why partitioning matters?

Deep checks:
- At-least-once vs exactly-once?
- How do you handle duplicate messages?
- What is consumer lag?

Trap:
- Kafka is not a database replacement for every use case.

**Q42. How would you integrate Kafka with microservices?**

Follow-ups:
- When event-driven is better than REST?
- How do you design event schema?
- What happens if consumer is down?

Deep checks:
- Retry/DLT pattern.
- Idempotent consumer.
- Schema evolution.

Trap:
- Never assume a message is processed exactly once unless the full design supports it.

### Testing and Code Quality

**Q43. JUnit and Mockito: how did you test services?**

Follow-ups:
- What did you mock?
- What did you avoid mocking?
- How did you test exceptions?

Deep checks:
- `@Mock` vs `@MockBean`.
- Unit test vs integration test.
- How do you test private methods?

Trap:
- Test behavior through public methods; do not overfocus on private implementation.

**Q44. Integration testing for Spring Boot microservices.**

Follow-ups:
- `@SpringBootTest` vs sliced tests?
- Test database strategy?
- How to test REST endpoints?

Deep checks:
- Testcontainers?
- MockMvc vs WebTestClient?
- How to keep integration tests stable in CI?

Trap:
- Integration tests are useful but slower; choose scope carefully.

**Q45. Mutation testing.**

Follow-ups:
- What is mutation testing?
- Why high coverage is not enough?
- What kinds of mutants survive?

Deep checks:
- How did mutation tests improve quality?
- What did you do when a mutant survived?

Trap:
- Do not claim coverage alone proves correctness.

**Q46. Code review questions.**

Follow-ups:
- What do you check first?
- How do you handle disagreement?
- What bad code smell did you catch?

Deep checks:
- API compatibility, transaction boundaries, null handling, security, tests.
- How do you give feedback constructively?

Trap:
- Code review is not formatting only.

### System Design and Scenario Questions

**Q47. Design a risk questionnaire backend for 500K daily requests.**

Follow-ups:
- APIs?
- Database?
- Authentication?
- Deployment?

Deep checks:
- Estimate read/write ratio.
- Caching strategy.
- Scaling bottlenecks.

Answer outline:
Use Spring Boot microservice, OAuth2 resource server, DynamoDB for key-based questionnaire records, paginated list APIs, validation, centralized exception handling, ECS autoscaling, CI/CD gates, structured logs, metrics, and tests.

**Q48. A downstream service is slow. What do you do?**

Follow-ups:
- Timeout?
- Retry?
- Circuit breaker?

Deep checks:
- How to avoid retry storms?
- What status should API return?
- How to monitor p95 latency?

Trap:
- Retrying every failure blindly can worsen outage.

**Q49. Production API returns intermittent 500 errors. How do you debug?**

Follow-ups:
- Logs?
- Correlation ID?
- Recent deployment?
- DB metrics?

Deep checks:
- How do you reproduce?
- How do you separate client error from server bug?
- How do you verify fix?

Answer:
"Start from impact and timeline, check logs/metrics/traces by correlation ID, compare with recent deployments/config changes, inspect downstream dependencies, reproduce with same request shape, patch with tests, and monitor after release."

**Q50. Duplicate records are created in DynamoDB. How do you fix?**

Follow-ups:
- Idempotency key?
- Conditional write?
- Unique constraint equivalent?

Deep checks:
- What if client retries after timeout?
- How to return same result for retry?
- How to detect existing item?

Trap:
- DynamoDB has no relational unique constraint across arbitrary fields; model uniqueness with keys/conditional writes.

## Accenture-Style Behavioral Questions

**Q51. Tell me about yourself.**

Answer angle:
"I am a Java backend developer with around 5 years of experience, mainly in Spring Boot microservices, REST APIs, OAuth2-secured services, AWS deployments, and testing. At Capgemini, I worked on modernization and risk questionnaire APIs, including DynamoDB integration, CI/CD with Bamboo, and performance improvements using Java 8 and asynchronous processing."

Follow-ups:
- Why Accenture?
- Why change now?
- What kind of backend work do you prefer?

Trap:
- Keep it professional and role-aligned, not a full biography.

**Q52. Explain a difficult production issue.**

Structure:
Issue, impact, investigation, root cause, fix, prevention.

Follow-ups:
- Who was impacted?
- How did you communicate?
- What did you learn?

Trap:
- Do not blame another team. Show ownership.

**Q53. Tell me about mentoring or knowledge sharing.**

Use resume claim:
Internal sessions on Java best practices, Stream API, backend concepts; onboarding new team members.

Follow-ups:
- How did you explain complex topics?
- Did mentoring slow delivery?
- What changed after the session?

Trap:
- Give concrete session examples.

**Q54. Conflict in code review.**

Answer:
"I focus on objective criteria: readability, testability, performance, security, and team standards. If disagreement remains, I suggest a small experiment, benchmark, or senior review instead of making it personal."

Follow-ups:
- Example?
- Did you ever accept feedback?
- How do you handle urgent deadlines?

## Resume Claim Defense Checklist

Before interview, prepare one real story for each claim:
- 10+ microservices: names/responsibilities, one API from each broad area.
- 500K+ daily requests: source of number, peak behavior, scaling setup.
- 99.9% uptime: how measured, what incidents happened.
- 30% latency/performance improvement: baseline and exact change.
- 25% infrastructure cost reduction: what AWS resource was optimized.
- 40% deployment time reduction: old pipeline vs new pipeline.
- OAuth2 security: token validation flow and authorization rules.
- DynamoDB: table design, keys, access patterns.
- CompletableFuture: executor sizing, timeout, exception handling.
- JUnit/Mockito/mutation testing: one test example and one bug prevented.

## Quick Trap Answers

**If asked "Did you design everything yourself?"**
Say: "It was a team design, and I contributed to HLD/LLD discussions and implemented specific backend components. My ownership was around API implementation, service logic, testing, and deployment support."

**If asked "What exactly was your role?"**
Say: "I was hands-on in Java/Spring Boot development: controllers, service layer, DTOs, validations, repository/client integration, unit/integration tests, code reviews, and CI/CD support."

**If asked "Why DynamoDB?"**
Say: "Because the access patterns were key-value/document style and required scalable low-latency reads/writes. We designed around partition keys and avoided relational assumptions."

**If asked "What is your weakness?"**
Say: "Earlier I used to focus deeply on implementation before documenting assumptions. I improved by writing clearer notes in story refinement and adding API/test cases early so others could review direction sooner."

**If asked "Why should we hire you?"**
Say: "I bring practical backend experience across Java, Spring Boot, secure REST APIs, AWS deployment, testing, and modernization. I can contribute to delivery while also improving code quality, performance, and maintainability."

## Final Revision Plan

1. Practice the two project explanations until each fits in 2 minutes.
2. Prepare one diagram each for ContactUs and Active Risk Questionnaire.
3. Memorize DynamoDB key/access-pattern story.
4. Prepare one CompletableFuture code-level explanation.
5. Prepare one OAuth2 resource-server explanation.
6. Prepare one CI/CD deployment flow from commit to ECS.
7. Prepare one testing story with JUnit, Mockito, integration test, and mutation test.
8. Prepare STAR answers for production issue, code review conflict, mentoring, and performance improvement.


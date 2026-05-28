# Accenture Application Support Engineer Question Bank

Role focus: Application Support Engineer, Spring Boot, RESTful web services, microservices, SQL databases, Git, monitoring, defect management, technical documentation, ALM, release management, and SQA.

Interview theme: This role is not only development. The interviewer will check whether you can investigate production issues independently, communicate clearly, document fixes, coordinate releases, and become an SME for critical business applications.

## How To Frame Yourself

Best positioning:
"I am a Java/Spring Boot backend developer with strong production-support readiness. I understand REST APIs, microservices, SQL/database troubleshooting, logs, incident analysis, release coordination, Git, and test-driven fixes. I can debug issues across application, database, deployment, and integration layers."

Avoid:
- Speaking only like a feature developer.
- Saying "I will ask dev team" for every issue.
- Ignoring documentation, RCA, SLA, monitoring, and release process.
- Giving generic "restart the service" answers without root cause.

## Application Support And Incident Handling

**Q1. What does an Application Support Engineer do?**

Follow-ups:
- How is support different from development?
- What does "software detective" mean in this role?
- What does becoming an SME mean?

Deep checks:
- How do you handle repeated incidents?
- How do you communicate with business users?
- What is the difference between workaround and permanent fix?

Trap:
- Do not say support means only monitoring or restarting services.

**Q2. A production Spring Boot API is returning 500 errors. How will you investigate?**

Follow-ups:
- What logs will you check first?
- How will you identify the exact failing request?
- What if the issue is intermittent?

Deep checks:
- How do you use correlation id/request id?
- How do you separate application issue from database/downstream issue?
- What information will you include in the incident ticket?

Trap:
- Do not jump directly to code changes without impact analysis.

**Q3. A user reports that data is not visible in the UI. Backend team says API is working. What do you do?**

Follow-ups:
- How do you verify API response?
- How do you check database records?
- How do you coordinate with frontend team?

Deep checks:
- How do you compare browser network response with Postman/curl result?
- How do you detect authorization or filtering issues?
- What if data exists in DB but not in API response?

Trap:
- Do not assume the user is wrong.

**Q4. What steps do you follow during a P1 or high-priority incident?**

Follow-ups:
- Who do you inform?
- How do you reduce impact quickly?
- When do you escalate?

Deep checks:
- How do you maintain timeline?
- How do you communicate ETA without guessing?
- How do you prepare RCA after resolution?

Trap:
- Do not work silently during critical incidents.

**Q5. Explain incident, problem, and change in IT support.**

Follow-ups:
- What is RCA?
- What is a known error?
- What is a change request?

Deep checks:
- When does an incident become a problem record?
- How do you prevent recurrence?
- How do you document workaround?

Trap:
- Incident restoration and permanent problem resolution are different.

**Q6. How do you prioritize multiple support tickets?**

Follow-ups:
- Severity vs priority?
- Business impact vs technical complexity?
- How do SLAs affect your work?

Deep checks:
- What if a low-severity ticket comes from a senior stakeholder?
- How do you handle blocked tickets?
- How do you update ticket status?

Trap:
- Do not prioritize only based on who shouted the loudest.

**Q7. What information should be captured in a defect/incident ticket?**

Follow-ups:
- What screenshots/logs are useful?
- What reproduction steps do you need?
- What environment details matter?

Deep checks:
- How do you write expected vs actual behavior?
- How do you capture business impact?
- How do you link code fix, release, and test evidence?

Trap:
- A vague ticket slows resolution.

**Q8. How do you perform root cause analysis?**

Follow-ups:
- What is 5 Why analysis?
- How do you verify root cause?
- What is corrective vs preventive action?

Deep checks:
- How do you avoid blaming people?
- How do logs, metrics, DB checks, and deployments help RCA?
- What should an RCA document contain?

Trap:
- Root cause is not "application failed"; it must be specific.

## Spring Boot Support Questions

**Q9. Explain Spring Boot application startup flow.**

Follow-ups:
- What is auto-configuration?
- What happens if a bean fails to create?
- How do profiles affect startup?

Deep checks:
- How do you debug `ApplicationContext` startup failure?
- What is the role of `application.properties` or `application.yml`?
- How do you check active profile in logs?

Trap:
- Do not ignore configuration and dependency injection issues.

**Q10. A Spring Boot application is not starting. What will you check?**

Follow-ups:
- Port already in use?
- Database connection failure?
- Bean creation exception?

Deep checks:
- How do you identify the root exception in a long stack trace?
- How do you validate environment variables?
- How do you check profile-specific config?

Trap:
- The first error shown may not be the root cause; read the "Caused by" chain.

**Q11. What are Spring Boot Actuator endpoints and how are they useful in support?**

Follow-ups:
- Which actuator endpoints have you used?
- What is `/actuator/health`?
- How do you secure actuator endpoints?

Deep checks:
- How can `/actuator/metrics` help?
- What should not be exposed publicly?
- How do readiness/liveness probes use actuator?

Trap:
- Do not expose sensitive actuator endpoints without security.

**Q12. How do you handle exceptions in Spring Boot REST APIs?**

Follow-ups:
- What is `@ControllerAdvice`?
- How do you return validation errors?
- How do you avoid exposing stack traces?

Deep checks:
- Difference between 400, 401, 403, 404, 409, 500?
- How do you log exceptions?
- How do you map database exceptions?

Trap:
- Returning 200 with error message is poor API design.

**Q13. What is dependency injection and how can it cause production issues?**

Follow-ups:
- Constructor vs field injection?
- What is circular dependency?
- What is missing bean exception?

Deep checks:
- How do profiles affect bean creation?
- How do conditional beans work?
- How do you mock beans in tests?

Trap:
- DI is not only theory; wrong config can break startup.

**Q14. How do you troubleshoot slow Spring Boot APIs?**

Follow-ups:
- Application logs?
- Database query time?
- Downstream API latency?

Deep checks:
- How do you identify p95 latency?
- How do you add timing logs?
- What is thread pool exhaustion?

Trap:
- Do not optimize code before locating bottleneck.

**Q15. What causes memory issues in Spring Boot applications?**

Follow-ups:
- OutOfMemoryError?
- Memory leak?
- Large response payloads?

Deep checks:
- How do heap dumps help?
- How do you detect high GC?
- What coding patterns can leak memory?

Trap:
- Increasing heap may be a temporary workaround, not root cause.

**Q16. How do you troubleshoot high CPU in a Java application?**

Follow-ups:
- Infinite loop?
- Heavy GC?
- Expensive query processing?

Deep checks:
- What is thread dump?
- How do you identify hot threads?
- How can logging cause CPU overhead?

Trap:
- High CPU is not always application logic; GC or container limits may be involved.

## REST API And Microservices

**Q17. Explain RESTful web services.**

Follow-ups:
- What are HTTP methods?
- What is statelessness?
- What are proper status codes?

Deep checks:
- PUT vs PATCH?
- Idempotency?
- API versioning?

Trap:
- REST is not just any JSON API.

**Q18. A REST API returns 404 for an endpoint that worked yesterday. How will you debug?**

Follow-ups:
- Wrong URL or method?
- Deployment changed route?
- API gateway/proxy issue?

Deep checks:
- How do you check controller mapping?
- How do you compare versions?
- What if only one environment has the issue?

Trap:
- 404 can be app route, gateway route, or authorization masking depending on setup.

**Q19. What is the difference between 401 and 403?**

Follow-ups:
- Token missing?
- Token expired?
- Insufficient role?

Deep checks:
- How do you validate JWT?
- What logs help diagnose auth failures?
- What should be returned to client?

Trap:
- 401 is authentication failure; 403 is authorization failure.

**Q20. How do microservices communicate?**

Follow-ups:
- REST vs messaging?
- Synchronous vs asynchronous?
- What happens if downstream service is unavailable?

Deep checks:
- Timeouts and retries?
- Circuit breaker?
- Correlation IDs?

Trap:
- Microservices introduce network failure; design must expect it.

**Q21. A downstream service timeout is causing your API to fail. What will you do?**

Follow-ups:
- Increase timeout or reduce it?
- Retry or no retry?
- What if downstream is business-critical?

Deep checks:
- How do you avoid retry storms?
- What fallback can be used?
- How do you monitor downstream health?

Trap:
- Blind retries can make outage worse.

**Q22. How do you debug inconsistent data across microservices?**

Follow-ups:
- Check event/API flow?
- Transaction boundary?
- Delayed sync?

Deep checks:
- How do you trace a business transaction?
- How do you compare source of truth?
- What if eventual consistency is expected?

Trap:
- Not all inconsistency is a bug; sometimes it is timing/eventual consistency.

**Q23. What are common microservice production issues?**

Follow-ups:
- Config mismatch?
- Service discovery failure?
- Database connection pool exhaustion?

Deep checks:
- How do deployments cause compatibility issues?
- What is cascading failure?
- How do you isolate blast radius?

Trap:
- Microservices need operational discipline.

## SQL And Database Support

**Q24. How do you troubleshoot database connection issues?**

Follow-ups:
- Wrong URL/credentials?
- Network/firewall?
- Connection pool exhausted?

Deep checks:
- How do you validate DB connectivity?
- What logs indicate authentication failure?
- What is max pool size?

Trap:
- Do not expose DB credentials in logs or tickets.

**Q25. A query is slow in production. What will you check?**

Follow-ups:
- Indexes?
- Execution plan?
- Table size?

Deep checks:
- What is full table scan?
- How do joins affect performance?
- What is selectivity?

Trap:
- Adding an index blindly can hurt writes and storage.

**Q26. Explain joins in SQL.**

Follow-ups:
- Inner join vs left join?
- When use right join?
- What causes duplicate rows after join?

Deep checks:
- How do you debug missing records in join output?
- What is many-to-many join explosion?
- How do nulls behave in joins?

Trap:
- Left join keeps all rows from left table, not both tables.

**Q27. How do you find duplicate records in SQL?**

Follow-ups:
- `GROUP BY` and `HAVING`?
- How do you delete duplicates safely?
- How do you prevent future duplicates?

Deep checks:
- Unique constraint?
- Transaction and backup?
- Which record should be retained?

Trap:
- Never delete production data without approval, backup, and verified query.

**Q28. What are transactions and ACID properties?**

Follow-ups:
- Commit and rollback?
- Isolation levels?
- Deadlock?

Deep checks:
- Dirty read, non-repeatable read, phantom read?
- How do long transactions affect performance?
- How do you troubleshoot deadlocks?

Trap:
- Transactional fixes can reduce data bugs but increase locking if misused.

**Q29. How do you troubleshoot data mismatch between application and database?**

Follow-ups:
- Is application using correct environment?
- Is cache involved?
- Is transaction committed?

Deep checks:
- How do you verify filters and joins?
- What if app reads replica DB?
- How do time zones affect data?

Trap:
- Always verify environment before concluding data is missing.

## Git, ALM, Release, And Defect Management

**Q30. What Git commands do you use in support work?**

Follow-ups:
- How do you check recent changes?
- How do you compare branches?
- How do you revert safely?

Deep checks:
- `git log`, `git diff`, `git blame`, `git cherry-pick`?
- How do you handle merge conflicts?
- How do you avoid overwriting others' work?

Trap:
- Do not make direct production hotfixes without process.

**Q31. How do you investigate whether a recent release caused an issue?**

Follow-ups:
- Check release notes?
- Compare commit history?
- Verify deployment version?

Deep checks:
- How do you identify affected module?
- How do you perform rollback decision?
- What evidence do you collect?

Trap:
- Correlation is not always causation; verify with logs and reproduction.

**Q32. What is release management?**

Follow-ups:
- What is deployment plan?
- What is rollback plan?
- What is release note?

Deep checks:
- How do approvals work?
- How do you validate post-deployment?
- What is change freeze?

Trap:
- Release management is controlled delivery, not just pushing code.

**Q33. What is ALM?**

Follow-ups:
- Requirements to development to testing to deployment?
- How are defects tracked?
- How does ALM help support?

Deep checks:
- Traceability from requirement to test case?
- Link incident to problem/change?
- Audit and compliance?

Trap:
- ALM covers full application lifecycle, not only coding.

**Q34. How do you write technical documentation for a support issue?**

Follow-ups:
- What should runbook include?
- How do you document workaround?
- Who is the audience?

Deep checks:
- How do you keep documentation updated?
- What diagrams are useful?
- How do you document known errors?

Trap:
- Documentation should be actionable, not essay-like.

**Q35. What is System Defect Management?**

Follow-ups:
- Defect lifecycle?
- Severity vs priority?
- How do you verify fix?

Deep checks:
- How do you prevent duplicate defects?
- How do you write reproducible steps?
- How do you close a defect?

Trap:
- A defect is not closed just because code is changed; it needs verification.

## Monitoring And Performance Tools

**Q36. What application performance monitoring tools have you used or know?**

Follow-ups:
- Splunk, ELK, Grafana, Prometheus, AppDynamics, Dynatrace, CloudWatch?
- What metrics matter?
- What alerts should be configured?

Deep checks:
- Error rate, latency, throughput, CPU, memory, GC, DB pool?
- How do you avoid alert fatigue?
- What is p95/p99 latency?

Trap:
- Monitoring is useful only when alerts are actionable.

**Q37. What logs are useful for application support?**

Follow-ups:
- Error logs?
- Access logs?
- Audit logs?

Deep checks:
- What is correlation id?
- What should not be logged?
- How do log levels help?

Trap:
- Do not log sensitive customer data, tokens, passwords, or secrets.

**Q38. What is a health check?**

Follow-ups:
- Liveness vs readiness?
- What should health endpoint check?
- How can health checks cause false positives?

Deep checks:
- Should health check test database?
- What happens if readiness fails?
- How does load balancer use it?

Trap:
- A shallow health check may say app is up while dependencies are broken.

**Q39. How do you handle recurring alerts?**

Follow-ups:
- Tune threshold?
- Fix root cause?
- Suppress alert?

Deep checks:
- What is alert fatigue?
- How do you link alert to incident/problem?
- How do you define actionable alert?

Trap:
- Do not simply disable alerts to reduce noise.

## Software Quality Assurance

**Q40. What is SQA in support context?**

Follow-ups:
- How does testing reduce incidents?
- What is regression testing?
- What is smoke testing?

Deep checks:
- How do you validate hotfix?
- How do you test production-like scenarios?
- How do you document test evidence?

Trap:
- Support fixes still need quality checks.

**Q41. What tests are important for Spring Boot support fixes?**

Follow-ups:
- Unit test?
- Integration test?
- Regression test?

Deep checks:
- How do you test a bug fix?
- How do you mock downstream dependency?
- How do you test database query changes?

Trap:
- Do not fix production bug without adding a regression test if code change is needed.

**Q42. How do you perform smoke testing after deployment?**

Follow-ups:
- Which endpoints do you test?
- What data do you use?
- How do you confirm deployment version?

Deep checks:
- How do you test without impacting production data?
- How do you document smoke result?
- Who signs off?

Trap:
- Smoke testing should be targeted and safe.

## Scenario-Based Questions

**Q43. After deployment, login API fails for some users only. What do you check?**

Follow-ups:
- Role/permission issue?
- Token issue?
- Specific user data issue?

Deep checks:
- How do you compare failing and successful users?
- How do you check authorization mapping?
- How do you rollback or hotfix?

Trap:
- "Some users only" often means data, role, tenant, or config issue.

**Q44. API works in QA but fails in production. Why?**

Follow-ups:
- Config differences?
- Data differences?
- Network/firewall?

Deep checks:
- How do profiles differ?
- How do you compare environment variables?
- How do you validate DB/schema version?

Trap:
- Never assume QA and production are identical.

**Q45. Database connection pool is exhausted. What will you do?**

Follow-ups:
- Long-running queries?
- Connection leak?
- Pool size too small?

Deep checks:
- How do you detect leaked connections?
- How do you tune HikariCP?
- How do transactions impact pool usage?

Trap:
- Increasing pool size without fixing leak can damage DB.

**Q46. A batch job or scheduled task failed overnight. What do you check?**

Follow-ups:
- Logs?
- Input file/data?
- Last successful run?

Deep checks:
- How do you rerun safely?
- How do you avoid duplicate processing?
- How do you notify stakeholders?

Trap:
- Rerun can duplicate data if idempotency is not handled.

**Q47. A customer says API response is slow only during peak hours. What is your approach?**

Follow-ups:
- Traffic pattern?
- DB load?
- Thread pool?

Deep checks:
- How do you compare peak vs non-peak metrics?
- How do you identify bottleneck?
- What short-term and long-term fixes are possible?

Trap:
- Peak-hour slowness often needs capacity and query analysis, not only code changes.

**Q48. A release needs to go tonight, but testing found a medium defect. What do you do?**

Follow-ups:
- Business impact?
- Workaround?
- Go/no-go decision?

Deep checks:
- Who approves risk?
- How do you document known issue?
- How do you plan hotfix?

Trap:
- Do not independently decide to hide the defect.

**Q49. You receive a vague ticket: "Application not working." What do you do?**

Follow-ups:
- What details will you ask?
- How do you reproduce?
- How do you avoid delaying user?

Deep checks:
- Browser/user/environment/time?
- Exact error?
- Screenshot/log/request id?

Trap:
- Do not close vague tickets without attempting clarification.

**Q50. How would you become an SME for an application?**

Follow-ups:
- What documents will you study?
- How do you learn system flows?
- How do you share knowledge?

Deep checks:
- How do you create runbooks?
- How do you identify recurring issues?
- How do you reduce dependency on senior members?

Trap:
- SME means ownership, not just knowing one module.

## Spring Boot Coding And Debugging Questions

**Q51. Write a basic Spring Boot REST controller.**

Follow-ups:
- Where will validation go?
- How do you return proper status?
- How do you write unit test?

Deep checks:
- `@RestController`, `@RequestMapping`, `@GetMapping`, `@PostMapping`.
- DTO and service injection.
- `ResponseEntity` usage.

Trap:
- Do not put database code inside controller.

**Q52. How do you validate request payload in Spring Boot?**

Follow-ups:
- `@Valid`?
- `@NotNull`, `@NotBlank`, `@Size`?
- Custom validator?

Deep checks:
- How do validation errors return to client?
- Difference between null and blank?
- How do you validate nested objects?

Trap:
- Validation must be enforced at API boundary and business layer where needed.

**Q53. How do you call another REST service from Spring Boot?**

Follow-ups:
- RestTemplate vs WebClient?
- Timeout configuration?
- Error handling?

Deep checks:
- How do you log request failure safely?
- How do you retry?
- How do you test external call?

Trap:
- Do not call downstream service without timeout.

**Q54. How do you secure a Spring Boot endpoint?**

Follow-ups:
- JWT/OAuth2?
- Roles/scopes?
- Method-level security?

Deep checks:
- How do you troubleshoot 401/403?
- How do you avoid exposing public endpoints?
- How do you secure actuator?

Trap:
- Security must be configured and tested, not assumed.

## HR And Role-Fit Questions

**Q55. Why do you want Application Support Engineer role when your profile is Java backend?**

Follow-ups:
- Are you comfortable with support shifts?
- Can you handle production pressure?
- Will you still code?

Deep checks:
- How will development experience help support?
- How do you deal with repetitive issues?
- How do you communicate with non-technical users?

Trap:
- Do not sound like support is a backup option.

**Q56. Tell me about a time you solved an issue independently.**

Follow-ups:
- What was the issue?
- What evidence did you collect?
- What was the final fix?

Deep checks:
- What did you document?
- How did you prevent recurrence?
- What would you do differently?

Trap:
- Independence includes communication and process, not silent work.

**Q57. How do you handle pressure during production issues?**

Follow-ups:
- Prioritization?
- Communication?
- Escalation?

Deep checks:
- How do you avoid mistakes under pressure?
- How do you manage multiple stakeholders?
- How do you keep timeline?

Trap:
- Do not say "I never feel pressure."

**Q58. How do you document and communicate findings?**

Follow-ups:
- Email vs ticket vs knowledge base?
- Technical vs business audience?
- What details should be included?

Deep checks:
- How do you write RCA summary?
- How do you write handover notes?
- How do you keep documentation concise?

Trap:
- Good support requires written clarity.

**Q59. What are your strengths for this role?**

Follow-ups:
- Spring Boot strength?
- Debugging strength?
- Communication strength?

Deep checks:
- Give examples.
- How did your strength help team?
- How does it map to JD?

Trap:
- Avoid generic "hardworking" only.

**Q60. What should you learn before joining this role?**

Follow-ups:
- Monitoring tools?
- ITIL basics?
- Support process?

Deep checks:
- How quickly can you become productive?
- How do you learn a new application?
- What documents do you ask for?

Trap:
- Show learning mindset without sounding unprepared.

## One-Minute Pitch For This JD

"My background is Java and Spring Boot backend development, which fits the must-have skill for this Application Support Engineer role. I have worked on REST APIs, microservices, database-backed services, CI/CD, Git, testing, and production-quality troubleshooting. Because this role requires acting like a software detective, I can use my development knowledge to read logs, debug code paths, analyze database issues, verify deployments, and document RCA or fixes clearly. I am comfortable collaborating with multiple teams and gradually becoming an SME for the application."

## Final Revision Checklist

- Spring Boot startup, actuator, exception handling, validation.
- REST status codes, 401 vs 403, PUT vs PATCH.
- Microservices failures: timeout, retry, circuit breaker, correlation id.
- SQL troubleshooting: slow query, joins, duplicates, transactions, connection pool.
- Incident management: severity, priority, SLA, RCA, workaround vs permanent fix.
- Git: log, diff, blame, branch, merge, revert concepts.
- Release management: deployment plan, rollback plan, smoke testing.
- Documentation: runbook, RCA, known error, ticket updates.
- Monitoring: logs, metrics, alerts, p95/p99, CPU, memory, DB pool.
- HR fit: backend experience helps support because you can debug deeply.


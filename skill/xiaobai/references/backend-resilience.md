# Backend Resilience and Architecture

Use this reference to explain backend concepts and choose practical backend architecture.

## HTTP and API Basics

GET:

- Read data.
- Example: get article list, task status, user profile.
- Should not change server state.

POST:

- Create or submit data.
- Example: login, create article, start AI generation task.

PUT:

- Replace a full resource.
- Example: update full profile.

PATCH:

- Update part of a resource.
- Example: change nickname only.

DELETE:

- Delete resource.

RESTful API:

- Resource-oriented API style using URL + HTTP method.
- Example: `GET /api/articles`, `POST /api/tasks`.

GraphQL:

- Frontend requests exactly the fields it wants.
- Useful for complex data views, not default for beginners.

WebSocket:

- Long connection for chat, realtime task updates, dashboards.

SSE:

- Server pushes events to browser. Simpler than WebSocket for one-way updates.

Polling:

- Frontend checks status every few seconds.
- Good MVP option for AI task progress.

## Backend Default Modules

For a multi-user AI/media platform:

```txt
auth
user
role-permission
content/article
ai-task
file-asset
admin
quota-plan
audit-log
notification
```

Keep this as a modular monolith first unless scale or team structure requires microservices.

## Concurrency Terms

QPS:

- Requests per second.

TPS:

- Business transactions per second.

Throughput:

- How much work the system handles per unit time.

Latency:

- How long one request takes.

High concurrency:

- Many requests at the same time.

Connection pool:

- Reuse database/Redis/HTTP connections.

Thread pool:

- Reuse worker threads for tasks.

Async processing:

- Put slow work in background so the user does not wait forever.

Backpressure:

- Downstream is busy, so upstream slows down instead of crashing everything.

## Message Queue / Async Work

Use a queue when:

- AI generation takes seconds/minutes.
- Images/videos need processing.
- Traffic spikes can overload backend.
- Notifications, emails, audit logs, or reports can be delayed.
- Paid users need priority handling.

Core concepts:

- Producer: sends messages.
- Consumer/worker: processes messages.
- Topic/Queue: message channel.
- Retry: failed messages are tried again.
- Dead-letter queue: messages that keep failing are saved for inspection.
- Delayed queue: run later, such as order timeout.
- Priority queue: VIP/paid users get faster processing.
- Idempotency: processing the same message twice must not duplicate effects.

AI task pattern:

```txt
POST /api/tasks
  -> create task row: pending
  -> push queue message
  -> return taskId

worker consumes task
  -> running
  -> call AI provider
  -> store result file/content
  -> succeeded or failed

frontend
  -> poll GET /api/tasks/:id
```

## Priority Handling

Use priority only when business needs it:

- Paid users before free users.
- Admin urgent tasks before batch reports.
- Short text generation before long video generation.

Do not overbuild priority for small MVPs. Start with normal queue and add priority later if needed.

## Cache

Redis:

- Store hot data, sessions, rate limits, task counters, verification codes.

Cache penetration:

- Requests for data that does not exist keep hitting database.
- Mitigation: cache empty result, validation, Bloom filter for large systems.

Cache breakdown:

- A hot key expires and many requests hit database at once.
- Mitigation: mutex lock, refresh ahead, no-expire for hot keys with background refresh.

Cache avalanche:

- Many keys expire together.
- Mitigation: random expiration, multi-level cache, graceful degradation.

## Rate Limiting

Use rate limits for:

- Login attempts.
- AI generation.
- Uploads.
- Public APIs.
- Expensive search/report endpoints.

Algorithms:

- Token bucket: allows bursts within a limit.
- Leaky bucket: smooths request flow.

Plain explanation:

"不是不让用户用，而是防止某个人或某个功能把服务器打爆。"

## Fault Tolerance

Timeout:

- Every external call needs a timeout.

Retry:

- Retry temporary failures, but not forever.

Circuit breaker:

- If a downstream service keeps failing, stop calling it temporarily.

Degradation:

- Disable non-core features to keep core features alive.

Bulkhead/isolation:

- Separate resources so one heavy feature does not kill the whole system.

Idempotency:

- Same request/message repeated should not create duplicate orders/tasks/payments.

## Database

Indexes:

- Needed on frequent query fields such as user_id, task status, created_at.

Transactions:

- Use when multiple changes must succeed/fail together.

Optimistic lock:

- Version-based update for low-conflict cases.

Pessimistic lock:

- Lock first when conflicts are common.

Distributed lock:

- Coordinate across multiple backend instances.

Read/write separation:

- Reads go to replicas, writes go to primary. Later-stage optimization.

Sharding:

- Split huge tables/databases. Late-stage option.

## High Availability and Disaster Recovery

HA:

- Keep service available when one instance fails.

Failover:

- Switch to another instance when the current one fails.

Health check:

- Detect unhealthy services and remove them from traffic.

Backup:

- Save database/files regularly.

Restore:

- Test that backups can actually be restored.

RTO:

- How long it can take to recover.

RPO:

- How much data loss is acceptable.

Active-standby:

- One active, one standby.

Multi-active:

- Multiple regions serve traffic at the same time. Expensive and complex; not beginner default.

## Beginner Backend Staging

Stage 1:

- Modular monolith.
- MySQL/PostgreSQL.
- Basic auth.
- File upload limit.
- Logs.

Stage 2:

- Redis.
- Queue for slow tasks.
- Object storage for large files.
- Admin audit.
- Backups.

Stage 3:

- Workers scale separately.
- Rate limiting.
- Monitoring and alerts.
- Read replicas if needed.

Stage 4:

- Microservices/API gateway/K8s/sharding/multi-region only when justified.


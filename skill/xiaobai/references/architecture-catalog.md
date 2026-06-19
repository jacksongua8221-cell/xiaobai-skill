# Architecture Catalog

Use this file to select practical architecture by product type. Always present staged architecture: beginner/MVP first, then upgrade path.

## Universal Decision Model

Judge architecture from these factors:

1. Product type: display, business workflow, transaction, real-time, AI/media, SaaS, internal admin.
2. Endpoints: website, H5, App, mini-program, admin console.
3. User roles: guest, registered user, paid user, admin, operator, merchant, tenant owner.
4. Data importance: casual content, business data, money/accounting, regulated data.
5. Traffic pattern: steady, bursty, scheduled batch, real-time.
6. Budget: free/low-cost, moderate, enterprise.
7. Team ability: beginner, small team, professional backend/devops team.

## Recommended Development Order

Default for most new products:

1. Commander clarifies requirements and writes architecture plan.
2. UI Design creates page map and interactive mock/prototype.
3. Frontend builds homepage/user/admin with mock data.
4. Backend designs API contract, database, auth, and task model.
5. Frontend and backend integrate.
6. Deploy prepares environment, build, domain, Nginx/Docker/CI.
7. Ops adds logs, monitoring, health checks, backups, alerts.
8. Commander verifies all reports and issues next plan.

## Static Website / Corporate Site

Examples: official website, brand site, product landing page, documentation, blog.

Frontend:

- Astro, Nuxt, Next, Vite static app.
- SSG or SSR if SEO matters.
- Image compression, WebP, lazy loading.
- Simple form and analytics.
- CDN optional, not mandatory.

Backend:

- Often no full backend.
- Use CMS, serverless form handler, email service, or lightweight API.

MVP:

- Static pages + contact form + image compression + basic SEO.

Upgrade:

- CMS, multi-language, CDN, image processing service, search.

## H5 / Campaign Page / Product Display

Examples: mobile promotion, product gallery, event registration.

Frontend:

- Vite/Vue/React or static HTML.
- Strict image size control.
- Convert large PNG/JPG to WebP before upload.
- Lazy-load below-fold images.
- Use skeleton/loading states.

Backend:

- Optional form API, activity API, short link tracking.
- Redis only if traffic spikes or anti-spam is needed.

Cost rule:

- Recommend compression and WebP first.
- Ask before CDN because it creates traffic cost.

## Enterprise Admin System

Examples: CRM, ERP, OA, order management, internal operations.

Frontend:

- Vue 3/React + Vite + TypeScript.
- Router, Pinia/Redux, API layer.
- RBAC menu/route/button permissions.
- Table/form/modal components.
- Mock API for early UI preview.

Backend:

- Monolith first for small teams.
- Modules: user, auth, role, menu, audit, business modules.
- MySQL/PostgreSQL, Redis if needed.
- API gateway optional until there are multiple services.

MVP:

- Login, dashboard, core CRUD, role permission, audit basics.

Upgrade:

- Workflow engine, data permissions, service split, monitoring.

## E-Commerce / Marketplace / Mini-Program Mall

Frontend:

- Product list/detail, cart, order, payment, profile, admin.
- Image lazy loading, search filters, cache.
- Mini-program subpackage loading if using WeChat mini program.

Backend:

- Product, order, payment, inventory, user, coupon, file modules.
- Redis cache for hot product data.
- Queue for order timeout, notification, inventory sync.
- Idempotency for payment and order creation.

MVP:

- Product browsing, cart, order, manual/admin fulfillment.

Upgrade:

- Payment, inventory lock, coupon, queue, search engine, CDN optional.

## AI Text/Image/Video Platform

Examples: public-account rewriting, AI poster generation, video generation, content studio.

Frontend:

- Homepage, user workspace, generation history, task progress, admin.
- Mock task flow first.
- Polling or WebSocket for task status.
- Upload limit and preview compression.

Backend:

- Auth, user quota, content/project, generation task, file asset, billing/package.
- Queue for slow AI generation.
- Priority queue if paid users get faster processing.
- Retry and dead-letter handling for failed tasks.
- Object storage for generated images/videos if files are large.

MVP:

- Login, text generation, task history, admin user/task view, local or low-cost storage.

Upgrade:

- Queue workers, paid tiers, priority scheduling, object storage, CDN optional, content moderation.

## SaaS / Multi-Tenant Product

Frontend:

- Tenant-aware UI, admin/user roles, billing/settings pages.
- Feature flags by plan.

Backend:

- Tenant model, RBAC, data isolation, subscription/plan limits.
- Audit logs.
- Database options:
  - Shared tables with tenant_id for MVP.
  - Separate schemas/databases for enterprise isolation later.

MVP:

- One database, tenant_id everywhere, strict backend data filtering.

Upgrade:

- Tenant isolation levels, billing, usage metering, enterprise SSO.

## Real-Time Chat / Collaboration

Frontend:

- WebSocket, reconnection, local pending state, virtual list.

Backend:

- WebSocket gateway, message service, conversation service.
- ACK, offline messages, unread count.
- Queue for notifications.

MVP:

- Basic WebSocket + message table + retry.

Upgrade:

- Distributed gateway, message ordering, push service, sharding.

## IoT / Monitoring Dashboard

Frontend:

- Charts, maps, realtime panels, alert list.
- WebSocket/SSE for realtime updates.

Backend:

- MQTT/device gateway, queue, time-series storage, rule engine.

MVP:

- Device data ingest + dashboard + alert rules.

Upgrade:

- Stream processing, time-series database, alert escalation, multi-region.

## Architecture Stages

Stage 1: MVP / Low Cost

- One frontend app or monorepo.
- One backend monolith.
- One database.
- Local/file storage or simple object storage if files are large.
- Basic logs.
- Image compression/WebP/lazy loading.

Stage 2: Real Launch

- Redis cache.
- Background queue for slow tasks.
- Object storage for user files.
- Admin console.
- Docker/Nginx deployment.
- Health checks and backups.

Stage 3: Growth

- CDN optional.
- Workers autoscaling.
- Monitoring/alerts.
- Read/write separation if database reads grow.
- Search engine if search becomes important.

Stage 4: Enterprise Scale

- Service split/microservices only when boundaries are real.
- API gateway.
- K8s.
- Multi-zone failover.
- Sharding.
- Disaster recovery drills.


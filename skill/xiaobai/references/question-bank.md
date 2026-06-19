# Question Bank

Use these questions to turn a rough idea into a workable architecture. Ask one question at a time unless the user explicitly asks for a full checklist.

## Plain-Language Question Style

Use simple wording first:

- "这个东西主要给谁用？"
- "用户进来第一件事要做什么？"
- "要不要注册登录？"
- "有没有管理员后台？管理员要管什么？"
- "有没有图片、视频、文件、AI 生成这种比较耗时间的功能？"
- "你是想先做一个能演示的版本，还是一开始就要上线赚钱？"

Then translate answers into professional architecture terms:

- 注册登录 -> authentication, authorization, JWT/session.
- 管理员后台 -> admin console, RBAC, audit logs.
- 图片视频 -> object storage, transcoding, CDN optional, background tasks.
- AI 生成 -> async task queue, status polling, retry, rate limits.
- 多用户 -> multi-user auth, data ownership, possible multi-tenancy.

## First Three Questions

Start with these unless the user already answered them:

1. "这个产品是给谁用的：普通用户、企业员工、商家、管理员，还是多种角色都有？"
2. "你想先做能演示的 MVP，还是直接按真实上线的版本规划？"
3. "你是否愿意使用会额外付费的服务，例如 CDN、对象存储、短信、云数据库、AI API、视频转码？如果不确定，我会先按低成本方案设计。"

## Product Scope Questions

- 需要官网吗？官网主要展示什么？
- 需要用户端吗？用户端有哪些核心页面？
- 需要管理端吗？管理员要看哪些数据、审核哪些内容、管理哪些用户？
- 需要 App、小程序、H5、PC Web 哪些端？
- 是内部使用还是对外开放注册？
- 有没有多语言、SEO、公开分享页面？
- 是否需要支付、会员、套餐、积分、优惠券？
- 是否需要内容审核、风控、举报、黑名单？
- 是否需要导入导出 Excel、PDF、图片、视频？

## Traffic and Scale Questions

Ask with friendly ranges:

- "刚开始大概多少用户？几十、几百、几千，还是不确定？"
- "会不会有活动高峰，比如秒杀、批量生成、集中上传？"
- "图片/视频多不多？一天大概上传多少？"
- "AI 生成任务是偶尔用，还是每个用户都会频繁用？"

Map answers:

- Small: single backend, database, low-cost image optimization.
- Medium: Redis cache, object storage, background queue, basic monitoring.
- High: queue scaling, CDN optional, read/write separation, autoscaling.
- Critical: disaster recovery, multi-zone, strict observability, capacity planning.

## Data and Security Questions

- 用户数据是否敏感？
- 有没有手机号、邮箱、身份证、付款信息？
- 用户生成内容要保存多久？
- 删除账号时数据怎么处理？
- 管理员操作要不要留审计日志？
- 有没有企业客户之间数据隔离的要求？
- 密钥、Token、服务器账号是否已经提供？如果提供，只记录安全索引，不保存明文。

## AI/Image/Video Questions

- 文本生成、图片生成、视频生成分别需要吗？
- 生成任务是实时返回，还是可以排队等待？
- 用户需要看到进度吗？
- 失败后是否自动重试？
- 不同会员是否有不同生成次数和优先级？
- 是否要保存生成历史？
- 是否需要内容审核？

## Development Order Questions

- 你想先看 UI 原型，还是先把后端跑起来？
- 能不能接受前端先用 mock 数据做可交互预览？
- 是否需要多个 agent 并行？
- 你更在意速度、成本、稳定性，还是后期可扩展？

## Stop Asking When

Stop asking and produce a proposal when you know:

- Product type and users.
- Required sides: homepage/user/admin/App/mini-program/H5.
- MVP goal.
- Core data and core workflow.
- Whether AI/media/payment/queue is needed.
- Expected scale range.
- Paid infrastructure preference.
- Whether multi-agent execution is wanted.


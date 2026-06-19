# xiaobai 小白架构师：Codex Skill 网站 / App / 小程序前后端架构规划

> 调用方式：`$xiaobai`

`xiaobai` 是一个中文 Codex Skill，专门帮新手把“我想做一个网站 / App / 小程序 / SaaS / 后台系统”的想法，整理成能开工的前端架构、后端架构、开发顺序、多 Agent 分工和项目记忆体。

它适合搜索这些关键词的人：

```txt
Codex Skill
小白架构师
AI Agent
多 Agent 协作
前端架构
后端架构
网站架构
App 架构
小程序架构
SaaS 架构
Vue 前端架构
项目记忆体
PROJECT_MANUAL
```

[下载一键安装工具](tools/XiaobaiSkillInstaller.exe)  
[查看 Skill 主文件](skill/xiaobai/SKILL.md)

---

## 痛点：新手做项目最难的不是写代码，而是不知道怎么开局

很多新手做项目时，经常卡在这些问题上：

- 我这个项目到底先做前端，还是先做后端？
- 官网、用户端、管理端应该怎么拆？
- 图片太大导致网页加载慢，是不是一定要买 CDN？
- 懒加载、预加载、gzip、JS 分层、雪碧图这些到底什么时候用？
- 后端要不要 Redis、消息队列、异步任务、并发处理、容灾？
- 小项目是不是一开始就要微服务、K8s、分库分表？
- 多个 Agent 一起开发时，谁负责 UI，谁负责前端，谁负责后端？
- 前端做完页面后，怎么把接口需求交给后端？
- 后端做完接口后，怎么告诉前端怎么调用？
- 项目做到一半，前面定过的规则和决定忘了怎么办？

更麻烦的是，很多教程一上来就堆专业词：

```txt
微服务、分布式、负载均衡、消息队列、容灾、多活、缓存击穿、链路追踪、CI/CD、K8s
```

这些不是没用，而是对新手来说太容易变成负担。  
很多时候，一个小项目根本不需要一开始就上重架构。

---

## 解决方案：先讲人话，再出专业方案

`xiaobai` 的核心思路是：

```txt
先问清楚你要做什么
再判断项目类型
再规划前端和后端
再拆开发顺序
再安排多个 Agent 协作
最后建立项目记忆体，防止后续跑偏
```

比如你可以这样问：

```txt
$xiaobai 我想做一个公众号洗稿网站，
可以用户注册，
可以生成图片和视频，
有官网、用户端、管理端，
可以容纳多用户，
帮我规划架构。
```

它不会马上乱写代码，而是先用大白话问你：

```txt
这个产品主要给谁用？
你是想先做演示版，还是直接上线运营？
图片和视频生成是每个用户都频繁用，还是少量用户使用？
你能不能接受前端先用 mock 数据做可交互 UI？
CDN、对象存储、短信、AI API 这些会产生费用，你愿意用吗？
```

问清楚以后，它会输出：

- 推荐开发顺序
- 前端架构
- 后端架构
- 数据库和缓存建议
- 消息队列和异步任务建议
- 图片、视频、文件存储建议
- 登录、权限、多用户方案
- 前端加载性能方案
- 后端并发和容灾方案
- 哪些现在必须做
- 哪些低成本建议做
- 哪些是付费可选项
- 哪些等用户量上来以后再做
- 多 Agent 怎么分工
- 项目记忆体怎么建立

---

## 适合什么项目？

`xiaobai` 可以帮你规划这些类型：

- 企业官网
- H5 活动页
- 用户端网站
- 后台管理系统
- SaaS 系统
- 小程序商城
- App 产品
- AI 文本生成平台
- AI 图片生成平台
- AI 视频生成平台
- 多用户内容平台
- CRM / ERP / OA 类管理系统

---

## 核心能力

### 1. 新手友好的需求追问

它不会一上来问你“是否需要分布式一致性”。  
它会先问：

```txt
用户登录后主要做什么？
管理员要管什么？
图片视频多不多？
一开始大概有多少用户？
要不要付费会员？
```

然后再把你的回答翻译成专业架构。

### 2. 前端架构规划

覆盖常见前端问题：

- 懒加载 Lazy Loading
- 预加载 Preload
- 预取 Prefetch
- gzip / Brotli
- JS 分层 / JS 分包
- 路由分包
- 图片懒加载
- PNG / JPG 转 WebP
- 雪碧图 Sprite
- SVG Icon / IconFont
- CDN 是否需要
- 请求拦截器
- 请求去重
- 请求取消
- 防抖节流

对 H5、商品图、宣传图这类项目，`xiaobai` 会优先建议：

```txt
先压缩图片
再转 WebP
限制上传尺寸
生成缩略图
做图片懒加载
```

而不是一上来就让你买 CDN。

### 3. 后端架构规划

覆盖常见后端问题：

- GET / POST / PUT / PATCH / DELETE
- RESTful API
- 登录鉴权
- RBAC 权限
- 多用户 / 多租户
- 并发请求
- 限流
- 优先级队列
- 异步任务
- 消息队列 MQ
- 失败重试
- 死信队列
- 幂等
- Redis 缓存
- 数据库索引
- 容灾
- 熔断
- 降级
- 监控
- 日志
- 链路追踪

它会提醒你：消息队列、K8s、微服务、异地多活这些不是默认必选，而是根据项目规模和预算逐步升级。

### 4. 固定多 Agent 协作

只允许这 6 个角色：

```txt
总指挥 Agent
UI 设计 Agent
前端 Agent
后端 Agent
部署 Agent
运维 Agent
```

不乱拆更多角色，避免项目越做越乱。

### 5. 项目记忆体 PROJECT_MANUAL

每个具体项目都会建立：

```txt
docs/PROJECT_MANUAL.md
```

它像项目大脑，记录：

- 用户要做什么
- 当前架构怎么定
- 前端怎么请求接口
- 后端提供哪些接口
- 每个 Agent 做了什么
- 下一步谁接手
- 哪些是付费服务
- 哪些密钥只记录变量名，不保存明文

每个 Agent 开工前必须先读，干完后必须写报告。

### 6. 安全处理密钥

如果用户发了 Token、密码、服务器账号、API Key，`xiaobai` 的规则是：

- 不原文照抄
- 不写进 Markdown
- 只记录用途和环境变量名
- 提醒放到 `.env.local`、部署平台环境变量或密钥管理工具里

---

## 安装方式

### 方法一：使用一键安装工具

下载并运行：

```txt
tools/XiaobaiSkillInstaller.exe
```

这个小工具会：

1. 自动检测当前解压的 Skill 文件夹
2. 自动检测 Codex 的 skills 目录
3. 判断是否已经安装
4. 如果没有安装，点击按钮一键完整剪切过去
5. 如果目标目录已有同名文件夹，自动改成 `xiaobai1`、`xiaobai2`

安装完成后会提示：

```txt
现在你可以在对话中用 $xiaobai 加上你的想法去调用这个 skill 了。
如果没有生效，请重启 Codex。
```

### 方法二：手动复制

把这个文件夹：

```txt
skill/xiaobai
```

复制到你的 Codex skills 目录：

```txt
C:\Users\你的用户名\.codex\skills\xiaobai
```

然后重启 Codex。

---

## 使用示例

```txt
$xiaobai 我想做一个 AI 图片生成网站，
有官网、用户端、管理端，
用户可以注册登录，
可以购买套餐，
帮我规划前后端架构和开发顺序。
```

```txt
$xiaobai 我想做一个小程序商城，
有商品、购物车、订单、后台管理，
我是新手，先帮我用大白话问清楚需求。
```

```txt
$xiaobai 我想做一个企业内部管理系统，
需要权限、表格、审批、日志，
帮我判断前端后端需要什么架构。
```

---

## 仓库结构

```txt
.
├─ README.md
├─ skill/
│  └─ xiaobai/
│     ├─ SKILL.md
│     ├─ agents/
│     ├─ assets/
│     └─ references/
├─ tools/
│  ├─ XiaobaiSkillInstaller.exe
│  └─ XiaobaiSkillInstaller_README.txt
└─ installer-source/
   ├─ installer_app.py
   ├─ installer_core.py
   ├─ make_icon.py
   └─ xiaobai-ui-skill.ico
```

---

## GitHub 搜索关键词

```txt
codex skill
openai codex skill
codex plugin
ai agent workflow
multi agent development
frontend architecture
backend architecture
product architecture
vue architecture
saas architecture
mini program architecture
小白架构师
前端架构
后端架构
多 Agent 协作
项目记忆体
```

---

## 一句话总结

`xiaobai` 是一个帮新手把项目从“我有个想法”整理成“能开工的前后端架构方案”的 Codex Skill。  
它会先问清楚，再规划，再拆 Agent，再建立项目记忆体，让后续开发不容易跑偏。

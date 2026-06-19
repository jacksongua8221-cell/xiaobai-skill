# Output Templates

Use these shapes for user-facing plans and architecture documents.

## Short User-Facing Architecture Answer

```md
## 我先判断
这是一个【产品类型】项目，核心难点不是/是【主要难点】。

## 推荐先这样做
1. 先做【阶段一】。
2. 再做【阶段二】。
3. 最后补【阶段三】。

## 当前必须做
- ...

## 低成本建议做
- ...

## 可选但会产生费用
- ...

## 后期再做
- ...

## 前端架构
- ...

## 后端架构
- ...

## 多 Agent 建议
- 建议使用【数量】个 agent。
- 原因：...
```

## Full Architecture Proposal

```md
# 项目架构方案

## 1. 产品理解
- 产品类型：
- 目标用户：
- 核心流程：
- 端类型：首页 / 用户端 / 管理端 / H5 / App / 小程序：
- MVP 目标：

## 2. 用户需求摘要
- 已确认：
- 未确认：
- 关键约束：

## 3. 推荐开发顺序
1. ...

## 4. 前端架构
- 技术栈：
- 页面分区：
- 路由策略：
- 状态管理：
- API 请求层：
- Mock 策略：

## 5. 前端加载性能
- 懒加载：
- 预加载/预取：
- Gzip/Brotli：
- JS 分层：
- 图片优化：
- 雪碧图/SVG/IconFont：
- CDN 是否使用：

## 6. 后端架构
- 技术栈：
- 模块划分：
- API 风格：
- 鉴权：
- 权限：
- 异步任务：

## 7. 数据库/缓存/队列/文件
- 数据库：
- Redis：
- 消息队列：
- 文件存储：
- AI 任务表：

## 8. 并发、容灾、稳定性
- 限流：
- 幂等：
- 重试：
- 熔断/降级：
- 备份：
- 监控：
- RTO/RPO：

## 9. 成本分级
### 当前必须做
### 低成本建议做
### 可选增强
### 付费项，先问用户
### 后期再做

## 10. 多 Agent 协作
- 是否建议并行：
- Agent 数量：
- Commander：
- UI Design：
- Frontend：
- Backend：
- Deploy：
- Ops：

## 11. 项目记忆体
- 是否创建 `docs/PROJECT_MANUAL.md`：
- 报告目录：
- 当前 Commander 下一步派单：
```

## Commander Status Summary

```md
## 总指挥验收

### 我读取了
- PROJECT_MANUAL.md
- UI Design report
- Frontend report
- Backend report
- Deploy report
- Ops report

### 当前状态
- ...

### 验证结果
- 架构一致性：
- API 对接：
- 成本约束：
- 敏感信息：
- Superpowers 验证证据：

### 问题和风险
- ...

### 下一步派单
Role:
Task:
Scope:
Acceptance:
Verification:
```

## Beginner Explanation Pattern

Use this pattern for professional terms:

```md
专业词：消息队列 MQ
大白话：先把任务放到排队区，后端慢慢处理，避免用户一点击就把服务器压垮。
什么时候用：AI 生成、视频处理、发短信、订单超时、批量任务。
什么时候不用：只有简单表单和普通 CRUD 的小项目，先不用。
```


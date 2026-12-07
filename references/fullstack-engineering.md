# 企业级全栈项目工程化与代码规范

本文用于企业级项目的设计方案、开发、重构、代码评审和交付。新建项目选用此基线时，前端采用 Vue 3 与 JavaScript，后端采用 Java 21 与 Spring Boot。维护已有项目时，优先遵循其语言、依赖、结构、公共封装和接口契约。其他技术栈可复用分层、请求与错误处理、接口契约、测试和交付原则。

先看当前改动涉及的章节，再按需补读相关部分。性能设计、监控和验收要求见[全栈性能优化规范](performance.md)。

## 目录

- [核心要求](#核心要求)
- [前端代码规范](#前端代码规范)
- [前端标准工程化架构](#前端标准工程化架构)
  - [HTTP 请求封装](#http-请求封装)
- [Java 后端代码规范](#java-后端代码规范)
- [前后端接口工程化规范](#前后端接口工程化规范)
  - [中文接口文档](#中文接口文档)
- [工程化质量与交付规范](#工程化质量与交付规范)
  - [交付检查](#交付检查)

## 核心要求

- 针对改动确认所属模块、现有公共能力、接口契约与数据模型。涉及数据迁移、权限或兼容性时，先确认影响范围。
- 业务逻辑、界面与基础设施各自承担明确职责。优先复用现有实现，按实际复用价值抽取公共能力。
- 已有项目采用渐进式改造，验证受影响的原有行为。新项目按所选基线和实际规模建立工程基础。

---

## 前端代码规范

### 规范依据

前端代码规范参考：

- 腾讯 AlloyTeam Code Guide
- Vue 官方风格指南
- ESLint 推荐规则
- 现代 JavaScript 最佳实践

以上来源作为代码风格参考。规则发生冲突时，优先遵从项目明确约定及其采用的 Vue 3 与 ESLint 配置。

采用本前端基线的新项目使用：

- Vue 3
- JavaScript。采用本前端基线的模块使用 JavaScript 与 `.vue` 单文件组件，组件模板使用 Vue 模板语法。
- Vite
- Pinia
- Vue Router
- Axios
- Tailwind CSS
- Ant Design Vue（需要时使用）
- Apache ECharts（需要新增图表库且方案未定时使用）
- Motion for Vue（`motion-v`，按需实现组件过渡）
- GSAP（按需编排多元素时序及滚动联动）

此基线使用 Vue 3 Composition API 和 `<script setup>`。

### JavaScript 编码规范

严格遵守：

1. 使用 ES Modules，禁止无特殊理由使用 CommonJS。
2. 优先使用 `const`，需要重新赋值时使用 `let`，禁止 `var`。
3. 变量、函数使用 camelCase。
4. 组件使用 PascalCase。
5. 常量使用 UPPER_SNAKE_CASE。
6. 文件命名遵循统一约定，Vue 组件采用 PascalCase，普通 JavaScript 模块采用 camelCase 或项目约定的统一风格。
7. 优先使用 async/await 处理异步逻辑。
8. 禁止无意义嵌套和过长函数。
9. 禁止魔法数字、重复硬编码。
10. 禁止在生产代码中残留调试语句。
11. 不允许忽略 Promise 错误。
12. 不允许直接修改组件 Props。
13. 避免不必要的响应式数据和监听器。
14. 注释解释设计原因及复杂业务规则，而不是简单重复代码含义。
15. 使用 ESLint 自动检查代码规范。

---

## 前端标准工程化架构

项目必须具备清晰的目录分层。

推荐目录：

```text
frontend/
├── public/
├── src/
│   ├── api/
│   │   ├── modules/
│   │   ├── request.js
│   │   └── endpoints.js
│   │
│   ├── assets/
│   │   ├── images/
│   │   ├── icons/
│   │   └── fonts/
│   │
│   ├── components/
│   │   ├── common/
│   │   └── business/
│   │
│   ├── composables/
│   ├── constants/
│   ├── directives/
│   ├── layouts/
│   ├── router/
│   │   ├── index.js
│   │   ├── guards.js
│   │   └── routes.js
│   │
│   ├── stores/
│   │   └── modules/
│   │
│   ├── styles/
│   │   ├── index.css
│   │   ├── variables.css
│   │   └── animations.css
│   │
│   ├── utils/
│   ├── views/
│   ├── App.vue
│   └── main.js
│
├── tests/
├── .env.development
├── .env.production
├── .editorconfig
├── eslint.config.js
├── vite.config.js
└── package.json
```

该目录是推荐基础，不要求为不存在的功能建立空目录。对于复杂业务，允许进一步按业务领域组织模块。

### HTTP 请求封装

在已有项目中沿用现有请求层、API 模块和错误处理方式。采用本 Vue 基线的新项目默认使用统一的 Axios 实例。

- 在请求层集中配置 Base URL、超时、公共请求头和错误映射。采用 Axios 时，用拦截器处理共用的请求、响应和按需使用的访问 Token。
- 区分业务错误、网络异常、401 登录失效和 403 权限不足。由请求层或页面负责提示，避免同一错误重复出现。敏感密钥留在服务端。
- 按业务需要支持请求取消、文件传输和幂等请求的可控重试。非幂等写操作默认关闭重试。
- 业务接口按模块封装。页面通过 API 模块或业务 Composable 调用。

### Vue 组件工程化

严格遵循单一职责原则：

- Views 负责页面组合。
- Components 负责可复用 UI。
- Composables 负责可复用的有状态逻辑。
- Stores 负责跨页面共享状态。
- API Modules 负责服务端通信。
- Utils 负责不依赖 Vue 响应式上下文的纯工具逻辑。

必须根据实际使用情况封装：

- 通用表格。
- 搜索表单。
- 分页组件。
- 通用弹窗。
- 状态标签。
- 空状态。
- 加载状态。
- 文件上传。
- 权限控制。
- 错误反馈。

注意：只有在具备明确复用价值时才进行组件抽象，禁止为了封装而封装。

### Pinia 状态管理

要求：

1. 按业务模块拆分 Store。
2. 禁止将所有状态集中到一个 Store。
3. 区分本地 UI 状态与全局共享状态。
4. 需要持久化的状态才进行持久化。
5. 登录状态、用户信息、权限信息统一管理。
6. 禁止将所有接口返回的数据无差别放入 Pinia。
7. 必须避免敏感信息的不安全持久化。
8. 异步操作需要明确加载、成功与错误状态。

### 路由与权限

统一管理：

- 静态路由。
- 动态路由。
- 登录守卫。
- 页面访问权限。
- 菜单权限。
- 按钮权限。
- 404 页面。
- 未授权页面。

前端权限控制仅用于交互与展示，真正的访问授权必须由后端验证。

### 样式工程化

要求：

- 统一设计 Token。
- 统一颜色、字号、间距、圆角、阴影。
- 优先复用项目的设计系统和样式方案。采用 Tailwind CSS 时，复用项目现有的主题配置与工具类。
- 避免任意值和重复硬编码。
- 优先使用响应式布局。
- 避免滥用 `!important`。
- 用项目样式方案定义控件状态与简单过渡，支持系统的减少动态效果偏好。[动效选型与验收](motion.md)

### 工程质量

项目必须配置：

- ESLint。
- EditorConfig。
- 环境变量管理。
- Git Ignore。
- 规范化提交信息。
- 构建与静态检查命令。
- 必要的单元测试。
- 核心业务流程测试。

推荐根据项目需要引入：

- Husky。
- lint-staged。
- Vitest。
- Playwright。
- CI 自动检查。

禁止把所有依赖、检查工具和测试工具无差别引入小型项目，应按项目规模合理配置。

---

## Java 后端代码规范

### 规范依据

后端以《阿里巴巴 Java 开发手册》作为主要编码规范参考。

采用：

- Java 21
- Spring Boot
- Maven
- MyBatis-Plus
- MySQL
- Redis（按业务需要）
- Spring Security（涉及认证授权时）
- JWT（无状态认证场景）
- Spring Validation
- SLF4J + Logback
- OpenAPI

具体依赖版本必须遵循官方兼容矩阵。

### 后端工程目录

```text
backend/
├── pom.xml
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── com/
│   │   │       └── company/
│   │   │           └── project/
│   │   │               ├── ProjectApplication.java
│   │   │               ├── controller/
│   │   │               ├── service/
│   │   │               │   └── impl/
│   │   │               ├── mapper/
│   │   │               ├── entity/
│   │   │               ├── dto/
│   │   │               ├── vo/
│   │   │               ├── config/
│   │   │               ├── common/
│   │   │               ├── enums/
│   │   │               ├── exception/
│   │   │               ├── security/
│   │   │               ├── validation/
│   │   │               └── util/
│   │   │
│   │   └── resources/
│   │       ├── application.yml
│   │       ├── application-dev.yml
│   │       ├── application-prod.yml
│   │       └── mapper/
│   │
│   └── test/
│       └── java/
│
└── README.md
```

职责划分：

| 文件夹 | 职责 |
|---|---|
| controller | HTTP 接口、参数接收、输入校验 |
| service | 业务逻辑与业务编排 |
| service/impl | Service 接口实现 |
| mapper | 数据库访问 |
| entity | 数据库持久化实体 |
| dto | 请求和业务传输对象 |
| vo | 返回前端的视图对象 |
| config | 框架与基础设施配置 |
| common | 公共响应模型、分页模型等 |
| enums | 业务枚举 |
| exception | 业务异常与统一异常处理 |
| security | 身份认证与权限控制 |
| validation | 自定义参数校验 |
| util | 无状态通用工具类 |
| resources | 配置文件、SQL 映射、资源文件 |

以上是单体项目的基础分层结构。业务规模较大时，应按领域进一步拆分模块，避免所有业务类都集中在全局 controller、service、mapper 目录中。

### Controller 层规范

Controller 只负责：

- 接收 HTTP 请求。
- 参数绑定与校验。
- 调用 Service。
- 返回标准响应结果。

禁止：

- 在 Controller 中编写复杂业务逻辑。
- 在 Controller 中直接操作 Mapper。
- 在 Controller 中执行复杂数据库查询。
- 在 Controller 中处理事务。
- 在 Controller 中重复实现异常处理。

### Service 层规范

Service 负责：

- 业务规则处理。
- 业务流程编排。
- 数据一致性控制。
- 必要的事务管理。
- 业务异常抛出。

要求：

1. 复杂业务必须拆分为职责清晰的方法。
2. 事务边界必须明确。
3. 禁止滥用大事务。
4. 避免循环查询数据库造成 N+1 问题。
5. 严格控制业务模块之间的依赖。
6. Service 接口与实现类按实际需要组织，禁止无意义的空抽象。
7. 禁止重复编写相同业务规则。

### Mapper 层规范

Mapper 专注数据持久化。

要求：

- 优先使用参数化查询。
- 防止 SQL 注入。
- 查询字段明确。
- 大数据列表必须分页。
- 避免不必要的全表扫描。
- 对高频查询合理设计索引。
- 避免在业务循环中频繁访问数据库。
- SQL 映射文件与 Mapper 接口保持对应。

### DTO、VO、Entity 分离

必须明确三种对象的职责：

**DTO：** 接收和传输业务数据。

**VO：** 封装返回前端的数据。

**Entity：** 对应数据库持久化模型。

禁止：

- 无条件将 Entity 直接返回前端。
- 把数据库敏感字段暴露到响应中。
- 将请求 DTO 直接用于所有数据库操作。
- 让数据库实体承担复杂的 HTTP 请求处理逻辑。

合理使用 MapStruct 或明确的转换方法完成对象转换。

### 统一返回结果

必须封装统一响应对象，例如：

```json
{
  "code": "SUCCESS",
  "message": "操作成功",
  "data": {},
  "requestId": "..."
}
```

要求：

- 成功响应格式统一。
- 错误响应格式统一。
- 业务错误码集中管理。
- 使用正确的 HTTP 状态码。
- 分页返回结构统一。
- 不得通过 HTTP 200 掩盖所有服务端错误。
- 不得把堆栈和内部异常信息返回前端。

### 全局异常处理

必须实现统一异常处理机制。

至少包括：

- 参数校验异常。
- 业务异常。
- 未认证异常。
- 权限不足异常。
- 数据访问异常。
- 系统未知异常。

使用 Spring 的全局异常处理机制。

要求：

1. 禁止到处重复 try-catch。
2. 不得吞掉异常。
3. 业务异常与系统异常必须区分。
4. 错误日志应包含必要的上下文。
5. 对外错误信息必须安全。
6. 不得暴露 SQL、密码、Token 和敏感信息。

### 日志规范

统一使用 SLF4J 日志接口。

要求：

- 禁止使用 System.out.println 记录业务日志。
- 合理区分 DEBUG、INFO、WARN、ERROR。
- 重要业务操作应有必要的审计记录。
- 关键请求可通过 Request ID 关联日志。
- 禁止记录密码、完整 Token 等敏感数据。
- 避免重复记录相同异常。
- 日志内容必须有助于排查问题。

### 数据库规范

遵守阿里巴巴 Java 开发手册中适用的 MySQL 数据库规范。

包括：

- 表名与字段名统一采用 snake_case。
- 主键策略统一。
- 时间字段类型与时区约定统一。
- 需要金额精度的字段使用 DECIMAL。
- 重要业务数据建立必要约束。
- 合理建立索引。
- 明确逻辑删除规则。
- 避免无条件 SELECT *。
- 复杂查询分析执行计划。
- 数据库结构变更必须可追踪。

根据项目需要使用 Flyway 或 Liquibase 管理数据库迁移。

### 安全规范

要求：

- 密码采用安全的单向哈希算法。
- 严格校验 Token。
- 后端必须实施权限校验。
- 所有输入必须校验。
- 文件上传必须检查大小、类型与访问权限。
- 防止 SQL 注入。
- 采用合理的 CORS 白名单。
- 敏感配置通过环境变量或安全配置管理。
- 不得在 Git 中提交真实密码、私钥和生产密钥。
- Redis 不能作为绕过权限校验的依据。

---

## 前后端接口工程化规范

### API 设计

统一采用清晰、可维护的 RESTful API 风格。

要求：

- URL 命名一致。
- HTTP 方法语义正确。
- 查询条件规范化。
- 分页参数统一。
- 错误码统一。
- 响应结构统一。
- API 版本策略明确。
- 新增或修改接口时同步更新 OpenAPI，确保文档与实际实现一致。[中文接口文档](#中文接口文档)

### 前后端契约

必须统一：

- 请求参数名称。
- 日期时间格式及时区。
- 金额精度和单位。
- 空值处理规则。
- 业务枚举值。
- 分页结构。
- 错误码。
- 文件上传下载格式。

必须避免：

- 前后端字段名称不一致。
- 状态码无统一定义。
- 同一种业务数据出现多种返回结构。
- 前端猜测后端字段含义。
- 后端随意修改接口而不考虑兼容性。

### 中文接口文档

OpenAPI 和 Apifox 面向读者的标题、分组、业务说明和字段说明默认使用简体中文。补写现有文档时，保持 HTTP 方法、路径、参数与 JSON 字段名、枚举值、状态码、错误码和 `operationId` 的原值。新增接口按项目命名约定提供唯一的 `operationId`。[OpenAPI 规范](https://spec.openapis.org/oas/v3.1)

| 文档位置 | 写法 |
| --- | --- |
| `summary` | 用「动词 + 业务对象」写简短标题，例如「获取当前登录用户」「重置用户密码」。逐个核对接口都有可读的标题。 |
| `description` | 说明接口用途、调用条件、鉴权或权限要求，以及执行结果。涉及状态变更时说明变更及其影响。 |
| `tags` | 按业务分组，例如「认证与会话」「用户管理」。使用 Apifox 按标签导入目录时，将主分组置于 `tags` 首位。已有标签参与客户端代码生成时，先核对改名对生成代码的影响。 |
| 参数、请求体和响应字段的 `description` | 写明业务含义，并按需说明单位、格式、时区、默认值、允许为空的条件和枚举值含义。必填、类型和取值约束同时用对应的 OpenAPI 字段表达。 |
| `responses` 和示例 | 记录实际返回的 HTTP 状态码、业务错误码及其触发条件。请求和响应示例使用符合实际结构的虚构数据或脱敏数据。 |

- 以接口实现、DTO/VO、校验规则、鉴权配置和异常映射为依据。只有截图时，先列出 HTTP 方法与路径、拟定标题、建议分组和待确认项。将未知的参数、权限、响应和错误码标记为「待确认」。
- 由 Spring Boot + springdoc 生成 OpenAPI 时，用 `@Operation` 维护接口标题和说明，用 `@Tag` 维护分组，用 `@Parameter` 与 `@Schema` 维护参数和模型说明，用 `@ApiResponse` 说明实际响应。以生成的 OpenAPI 为准，核对注解是否生效。[springdoc 文档](https://springdoc.org/v2/)
- 使用 Apifox 可视化导入时，在预览中核对中文标题、目录、参数说明及对应的 HTTP 方法与路径。更新已有项目时，按需选择覆盖的文档字段，保留已有 Mock、示例和目录配置。`summary` 为空时，Apifox 默认使用 `operationId` 作为接口名称。[Apifox 导入规则](https://docs.apifox.com/doc-5174534) · [Apifox 分组规则](https://docs.apifox.com/6597992m0?nav=01JHMQ9DFDQ3G5JYCPTZE4EH3J)

以下为获取单条记录的示例。

```yaml
openapi: 3.1.0
info:
  title: 记录管理接口
  version: '1.0.0'
paths:
  /api/records/{id}:
    get:
      tags: [记录管理]
      summary: 获取记录详情
      description: 按记录 ID 查询单条记录的标题。
      operationId: getRecord
      parameters:
        - name: id
          in: path
          required: true
          description: 记录的唯一标识
          schema:
            type: string
      responses:
        '200':
          description: 查询成功
          content:
            application/json:
              schema:
                type: object
                required: [id, title]
                properties:
                  id:
                    type: string
                    description: 记录的唯一标识
                  title:
                    type: string
                    description: 记录标题
              example:
                id: rec_001
                title: 周会纪要
        '404':
          description: 指定的记录不存在
```

---

## 工程化质量与交付规范

### 测试要求

前端：

- 核心工具函数单元测试。
- 关键组件交互测试。
- 重要业务流程测试。

后端：

- Service 层单元测试。
- 核心 API 集成测试。
- 数据库访问测试。
- 权限与异常场景测试。

测试必须覆盖关键逻辑和重要边界条件，而不是单纯追求测试文件数量。

### 环境管理

区分：

- development。
- test。
- production。

禁止：

- 将本地数据库连接写死在代码中。
- 将生产地址直接硬编码在前端页面。
- 将敏感环境变量打包到浏览器端。
- 将生产密钥上传到代码仓库。

### 构建与交付

要求：

- 前后端可以独立构建。
- 提供明确的本地启动命令。
- 提供必要的环境变量示例。
- 提供 README。
- 提供生产部署说明。
- 支持自动化代码检查。
- 对关键构建与测试失败进行阻断。
- 不允许未经验证的代码直接作为完成结果。

### 交付检查

- 复核改动涉及的模块边界、接口兼容性、权限、错误处理和配置。涉及查询、请求、渲染或资源占用时，检查相关开销。[性能规范](performance.md)
- 执行项目已有的相关检查、构建与测试。前端基线通常使用 ESLint 和 Vite，后端基线通常使用 Maven。涉及生产交付时采用项目规定的验收流程。
- 记录改动范围、受影响的接口或迁移、实际验证结果及待验证项。

# Stock BI Agent

面向股票数据分析与商业智能问答的 AI Agent 示例项目。项目集成了 FastAPI 后端、MCP 工具服务、SQLite 数据持久化、OpenAI Agents SDK 对话流程，以及 Streamlit 演示前端，可用于学习和演示“股票数据 + 工具调用 + 智能问答”的完整应用链路。

> ⚠️ 本项目中的股票分析能力仅用于技术学习与演示，不构成任何投资建议。请勿将模型输出作为真实交易决策的唯一依据。

## 功能特性

- **用户管理**：注册、登录、密码重置、用户信息查询与修改、用户删除、用户列表。
- **股票数据服务**：股票搜索、指数数据、行业板块、大盘数据、股票排行、K 线数据、分时数据、股票基础信息。
- **自选股管理**：添加、删除、清空和查看用户收藏股票。
- **智能问答**：基于 OpenAI Agents SDK 的流式聊天接口，支持会话历史、任务提示词和工具选择。
- **MCP 工具服务**：将股票、新闻、语录、天气、地址解析、手机号归属地、汇率换算等能力暴露为 MCP 工具。
- **Streamlit 前端 Demo**：提供用户、股票、MCP 调试和聊天页面，便于快速体验后端接口。
- **SQLite 持久化**：保存用户信息、自选股、聊天会话和聊天消息。

## 技术栈

- Python 3.10+
- FastAPI / Uvicorn
- FastMCP
- OpenAI Agents SDK
- OpenAI-compatible API（默认示例为通义千问兼容模式）
- SQLAlchemy / SQLite
- Streamlit
- Pandas / NumPy / Plotly
- Jinja2

## 项目结构

```text
.
├── main_server.py              # FastAPI 后端入口，默认端口 8000
├── main_mcp.py                 # MCP Server 入口，默认 SSE 端口 8900
├── requirements.txt            # Python 依赖
├── api/                        # 外部 API 与底层工具服务
│   ├── autostock.py            # 股票数据 FastAPI 子应用
│   ├── news.py                 # 新闻类 MCP 工具
│   ├── saying.py               # 语录类 MCP 工具
│   └── tool.py                 # 天气、地址、汇率等 MCP 工具
├── routers/                    # FastAPI 业务路由
│   ├── chat.py                 # 智能问答路由
│   ├── stock.py                # 自选股路由
│   ├── user.py                 # 用户管理路由
│   └── data.py                 # 数据管理路由
├── services/                   # 业务服务层
│   ├── chat.py                 # Agent 对话与会话管理
│   ├── stock.py                # 自选股业务逻辑
│   └── user.py                 # 用户业务逻辑
├── models/                     # 数据模型
│   ├── data_models.py          # Pydantic 请求/响应模型
│   └── orm.py                  # SQLAlchemy ORM 与 SQLite 配置
├── templates/                  # Agent 系统提示词模板
│   └── chat_start_system_prompt.jinjia2
├── demo/                       # Streamlit 演示前端
│   ├── streamlit_demo.py
│   ├── chat/
│   ├── mcp/
│   ├── stock/
│   └── user/
├── test/                       # 测试与调试脚本
└── assert/                     # 本地 SQLite 数据库与运行时数据
```

## 快速开始

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd 06-stock-bi-agent
```

### 2. 创建并激活虚拟环境

Windows Git Bash / Bash：

```bash
python -m venv .venv
source .venv/Scripts/activate
```

macOS / Linux：

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

在项目根目录创建 `.env` 文件：

```env
OPENAI_API_KEY=your_openai_compatible_api_key
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

项目启动时会在 `main_server.py` 中设置：

```text
OPENAI_MODEL=qwen-max
OPENAI_VISON_MODEL=qwen-vl
```

如需使用其他 OpenAI-compatible 模型服务，请同步调整 `OPENAI_BASE_URL` 与模型名称。

> 安全提醒：请不要将真实 API Key、Token 或 `.env` 文件提交到公开仓库。

## 启动服务

### 1. 启动 MCP 工具服务

聊天接口在选择工具时会连接本地 MCP SSE 服务，因此建议先启动：

```bash
python main_mcp.py
```

默认地址：

```text
http://localhost:8900/sse
```

### 2. 启动 FastAPI 后端

打开另一个终端：

```bash
python main_server.py
```

默认地址：

```text
http://127.0.0.1:8000
```

接口文档：

- 主业务 API：<http://127.0.0.1:8000/docs>
- 股票底层 API：<http://127.0.0.1:8000/stock/docs>

### 3. 启动 Streamlit Demo

再打开一个终端：

```bash
streamlit run demo/streamlit_demo.py
```

Streamlit 页面默认会调用：

```text
http://127.0.0.1:8000
```

## 主要接口

### 健康检查

```http
GET /v1/healthy
```

### 用户接口

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | `/v1/users/register` | 用户注册 |
| POST | `/v1/users/login` | 用户登录 |
| POST | `/v1/users/reset-password` | 重置密码 |
| POST | `/v1/users/info` | 查询用户信息 |
| POST | `/v1/users/reset-info` | 修改用户信息 |
| POST | `/v1/users/delete` | 删除用户 |
| POST | `/v1/users/list` | 用户列表 |

### 自选股接口

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | `/v1/stock/list_fav_stock` | 查看用户自选股 |
| POST | `/v1/stock/add_fav_stock` | 添加自选股 |
| POST | `/v1/stock/del_fav_stock` | 删除自选股 |
| POST | `/v1/stock/clear_fav_stock` | 清空自选股 |

### 智能问答接口

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| POST | `/v1/chat/init` | 初始化会话，返回 `session_id` |
| POST | `/v1/chat/` | 流式聊天接口（SSE） |
| POST | `/v1/chat/get` | 获取指定会话消息 |
| POST | `/v1/chat/delete` | 删除会话 |
| POST | `/v1/chat/list` | 获取用户会话列表 |
| POST | `/v1/chat/feedback` | 消息反馈 |

### 股票底层接口

股票底层服务挂载在 `/stock`，可在 `/stock/docs` 查看完整 OpenAPI 文档。

常用接口包括：

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/stock/get_stock_code` | 股票代码/名称搜索 |
| GET | `/stock/get_index_code` | 指数列表 |
| GET | `/stock/get_industry_code` | 行业板块数据 |
| GET | `/stock/get_board_info` | 大盘数据 |
| GET | `/stock/get_stock_rank` | 股票排行 |
| GET | `/stock/get_day_line` | 日 K 线 |
| GET | `/stock/get_week_line` | 周 K 线 |
| GET | `/stock/get_month_line` | 月 K 线 |
| GET | `/stock/get_stock_info` | 股票基础信息 |
| GET | `/stock/get_stock_minute_data` | 分时数据 |

## MCP 工具说明

`main_mcp.py` 会将以下能力注册为 MCP 工具，并通过 SSE 暴露：

- 股票工具：由 `api/autostock.py` 中的 FastAPI 子应用转换而来。
- 新闻工具：每日新闻、抖音热点、GitHub 热榜、头条热点、体育/电竞新闻。
- 语录工具：每日名言、励志语录、工作语录。
- 通用工具：天气查询、地址解析、手机号归属地、景点信息、花语、汇率换算。

智能问答服务会根据请求中的 `tools` 字段决定是否启用 MCP 工具。例如：

```json
{
  "user_name": "demo",
  "session_id": "your-session-id",
  "task": "股票分析",
  "content": "帮我分析一下贵州茅台最近的走势",
  "tools": ["get_stock_info", "get_day_line"]
}
```

## 数据存储

项目默认使用 SQLite，数据库文件位于：

```text
assert/sever.db
assert/conversations.db
```

其中：

- `sever.db` 保存用户、自选股和聊天记录等业务数据。
- `conversations.db` 用于 OpenAI Agents SDK 的会话上下文存储。

首次导入 ORM 模型时会自动创建表结构。

## 开发与测试

运行单个测试/调试脚本示例：

```bash
python test/test_autostock.py
python test/test_jinja2_template.py
```

如果要调试 MCP 工具列表：

```bash
python main_mcp.py
```

也可以在 Streamlit 的“工具中心”页面查看或调试 MCP 工具。

## 注意事项

- 运行智能问答前，请确保 `.env` 已配置，并且 `main_mcp.py` 与 `main_server.py` 均已启动。
- 股票与新闻等外部数据接口依赖第三方服务，接口可用性、限流和数据准确性取决于外部服务。
- 项目中部分外部 API Token 当前写在源码中，公开发布前建议迁移到环境变量或密钥管理服务。
- `demo/` 中的页面主要用于教学和演示，生产环境请补充鉴权、参数校验、错误处理和日志审计。
- 本项目不提供投资建议，所有金融相关输出仅供学习参考。

## License

如需开源发布，建议在仓库中补充 `LICENSE` 文件并明确许可证类型。

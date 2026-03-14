# AgentHub - AI Agent 一键部署工具

## 项目概述

**AgentHub** - 整合最火的 AI Agent 框架，一键部署自己的 AI 助手。

## 核心功能

1. **多框架支持**
   - SuperAGI
   - VoltAgent
   - OpenAgentsControl
   - LightAgent

2. **一键部署**
   - Docker 一键启动
   - 配置简单
   - 支持多平台

3. **RAG 知识库**
   - 内置向量数据库
   - 支持多种文档格式
   - 快速索引

4. **API 接口**
   - RESTful API
   - WebSocket 实时通信
   - OpenAI 兼容

## 技术栈

- Python (核心)
- Docker (部署)
- FastAPI (API)
- LangChain (LLM)
- ChromaDB (向量数据库)

## 安装

```bash
pip install agenthub
```

## 快速开始

```bash
# 启动服务
agenthub serve

# 部署 Agent
agenthub deploy --framework superagi

# 查看状态
agenthub status
```

## 项目结构

```
agenthub/
├── core/           # 核心模块
├── adapters/      # 框架适配器
├── api/           # API 接口
├── rag/           # RAG 知识库
└── cli/           # 命令行工具
```

---

*用最火的框架，造自己的 Agent！* 🚀

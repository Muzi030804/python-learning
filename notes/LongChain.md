# LangChain入门

## **模型 (Models)**

LangChain支持现在市面上大部分常见的大语言模型（LLM），并且提供了各个模型的对应依赖库。

### 开发步骤

**1. 引入依赖**

```
uv add langchain
uv add langchain-deepseek
```



**2. 配置环境**

```
DEEPSEEK_API_KEY=sk-xxx
```



**3. 初始化模型**

```python
from langchain.chat_models import init_chat_model

model = init_chat_model(model="deepseek-chat")
```

## **记忆 (Memory)**

Agent的记忆 (Memory) 分两类：

- **短期记忆** (short-term memory)：当前任务或会话的上下文
- **长期记忆** (long-term memory)：跨任务或会话的经验与知识

### **短期记忆（short-term memory）**

LangChain提供了 **checkpointer** 对象来保存 AgentState，每一次用户与AI的交互都会生成一个快照，记录为一个 checkpoint。

## Agent开发步骤

1. 定义模型
2. 定义工具
3. 添加记忆管理
4. 定义智能体
5. 测试
6. 流式调用
7. 获取会话历史
8. 清空会话历史
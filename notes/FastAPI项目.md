# 命令

启动已有 MySQL 容器

**1.进入环境和目录**

```
conda activate agent_learning

cd "/home/unitree/Workspace/Python/python-learning/10_fastapi_engineering/FastAPI项目"
```

**2. 启动并检查 MySQL**

```
sudo docker start fastapi-mysql

sudo docker ps --filter "name=fastapi-mysql"
```

前端运行命令

```
cd "/home/unitree/Workspace/Python/python-learning/10_fastapi_engineering/FastAPI项目/项目物料/03-前端项目代码/xwzx-news"

npm run dev
```

后端运行命令

```
python -m uvicorn main:app --reload
```



# 知识点

## **跨域资源共享 CORS**

跨域资源共享（CORS）是一种浏览器安全机制，用于允许运行在一个源（Origin）的 Web 应用，通过浏览器向另一个源的服务器发起跨域 HTTP 请求，并在服务器授权的前提下获取资源。

CORS中间件

CORS:让后端主动告诉浏览器,这个前端"允许访问"

```python
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # 允许的源，开发阶段允许所有源，生产环境需要指定源
    allow_credentials=True, # 允许携带cookie
    allow_methods=["*"],    # 允许的请求方法
    allow_headers=["*"],    # 允许的请求头
)
```

## passlib加密

### 使用方法

导包 → 创建密码加密上下文，用于统一管理密码哈希算法和策略 → 密码加密或校验

python

```python
from passlib.context import CryptContext

# 创建密码加密上下文
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# 加密
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

# 密码校验
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

## 封装通用成功响应格式

流程:
1.抽取响应结果
2.定义数据类型
3.调用函数响应结果

utils/response.py

```python
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def success_response(message: str = "success", data = None):

    content = {
        "code": 200,
        "message": message,
        "data": data
    }
    # 目标: 把任何的FastAPI, Pydantic, ORM对象 都要正常想要 -> code, message, data
    return JSONResponse(content=jsonable_encoder(content))
```



```python
# user_info 对应的类: 基础类 + Info 类(id, 用户名)
class UserInfoBase(BaseModel):
    # 用户信息基础数据类型 ( 可选的那些 )
    nickname: Optional[str] = Field(None, max_length=50, description="昵称")
    avatar: Optional[str] = Field(None, max_length=200, description="头像URL")
    gender: Optional[str] = Field(None, max_length=10, description="性别")
    bio: Optional[str] = Field(None, max_length=500, description="个人简介")


class UserInfoResponse(UserInfoBase):
    id: int
    username: str
    # 模型类配置
    model_config = ConfigDict(
        from_attributes=True        # 允许从 ORM 对象属性中取值
    )

# data 数据类型
class UserAuthResponse(BaseModel):
    token: str
    user_info: UserInfoResponse = Field(...,alias="userInfo")    # 起别名serInfo

    # 模型类配置
    model_config = ConfigDict(
        populate_by_name=True,      # alias / 字段名兼容
        from_attributes=True        # 允许从 ORM 对象属性中取值
    )
```

router/users.py

```python
response_data = UserAuthResponse(token=token,userInfo=UserInfoResponse.model_validate(user))
return success_response(message="注册成功",data=response_data)
```

`model_validate()` 是 **Pydantic v2** 引入的核心类方法。它的核心作用是：**接收外部数据，执行类型与约束校验，并生成当前 Pydantic 模型的实例**。

在这段代码中，它具体完成了**从 SQLAlchemy ORM 对象到 Pydantic 模型的转换**，底层执行了三个动作：

1. **属性提取 🔍**：数据库查询返回的 `user` 是 ORM 实例，数据挂载在对象属性上（如 `user.id`），而非字典键（`user["id"]`）。结合模型配置中的 `from_attributes=True`，`model_validate()` 会通过读取对象属性（类似 `getattr`）的方式提取同名字段的值。
2. **类型与规则校验 🛡️**：检查提取出的值是否符合 `UserInfoResponse` 及其父类 `UserInfoBase` 定义的数据类型和限制（例如 `id` 是否为整数、`nickname` 是否超过 50 个字符）。
3. **字段过滤与实例化 📦**：仅保留模型中明确声明的字段，丢弃 ORM 对象中的其他字段（如密码哈希、内部追踪状态），最终返回一个纯粹的 `UserInfoResponse` 对象。

数据从数据库到达前端的流转路径如下：

| **阶段**                  | **核心代码**                                 | **数据形态变化**              |                         **核心作用**                         |
| ------------------------- | -------------------------------------------- | ----------------------------- | :----------------------------------------------------------: |
| **1. 提取与过滤** 🛡️       | `UserInfoResponse.model_validate(user)`      | ORM 对象 ➡️ Pydantic 模型      | 配置 `from_attributes=True` 后，Pydantic 可以直接读取 ORM 对象的属性（如 `user.id`），并**只保留模型中声明的字段**。 |
| **2. 组装与命名映射** 🔄   | `UserAuthResponse(token=..., userInfo=...)`  | 嵌套 Pydantic 模型            | 后端 Python 习惯下划线命名（`user_info`），通过 `alias="userInfo"` 输出前端习惯的驼峰命名；`populate_by_name=True` 允许实例化时使用原字段名或别名赋值。 |
| **3. 统一外壳与序列化** 📦 | `jsonable_encoder(content)` + `JSONResponse` | Pydantic 模型 ➡️ 纯字典 ➡️ JSON | `JSONResponse` 无法直接序列化 Pydantic 对象或 `datetime` 等复杂类型，`jsonable_encoder` 负责将它们递归转换为纯字典并应用 `alias`。 |

## **全局异常处理器**

全局异常处理器（Global Exception Handler）是注册在 FastAPI 应用级别的异常处理函数，用于捕获业务层、数据库层以及系统层抛出的异常，并以统一的响应格式返回给前端。

异常：

➢ SQL 错误
➢ 外键关联失败
➢ 数据库连接异常
➢ 提交事务失败
➢ ......

步骤1 : 定义异常处理器(函数)

步骤2 : 全局注册异常处理器

​	app.add_exception_hander( )

实例

main.py:10：

```
register_exception_handlers(app)
```

它在启动时执行一次，往 `app` 里登记四条映射：

```
HTTPException   → http_exception_handler
IntegrityError  → integrity_error_handler
SQLAlchemyError → sqlalchemy_error_handler
Exception       → general_exception_handler
```

注意这里传的是**函数对象本身**（`http_exception_handler`），不是调用结果（`http_exception_handler()`）。和 `Depends(get_db)` 是同一个道理。

```python
def register_exception_handlers(app):
    """
     注册全局异常处理
    """
    app.add_exception_handler(HTTPException,http_exception_handler) # 业务
    app.add_exception_handler(IntegrityError,integrity_error_handler)   # 数据完整性约束
    app.add_exception_handler(SQLAlchemyError,sqlalchemy_error_handler) # 数据库
    app.add_exception_handler(Exception,general_exception_handler)      # 兜底
    
```

## 获取用户信息

### 1. 客户端携带 Token
客户端发起请求时，在请求头（Headers）中携带 Token：
`Authorization: Bearer <token>`

### 2. 服务端接收与提取

Head( ) 用来从请求头重获取数据

后端通过依赖注入提取请求头中的 Token：
```python
authorization: str = Header(...)
```

### 3. 核心处理流程

1. **进入请求**：开始处理该 HTTP 请求。
2. **检查令牌有效性**：
   - **分支 A（失败）**：如果**无令牌**或**令牌已过期**，则直接中断流程，**返回 None**（通常表示未登录或认证失败）。
   - **分支 B（成功）**：如果**有令牌且未过期**，则继续向下执行。
3. **查找对应用户**：
   - 根据 Token 在数据库中查询对应的用户信息，底层执行 SQL 逻辑：`select().where(UserToken.token == token)`
   - **分支 A（失败）**：如果在数据库中找不到对应的用户或 Token 记录，**抛出异常**。
   - **分支 B（成功）**：如果成功查到对应用户，流程继续。
4. **响应结果**：将查找到的用户信息封装并返回给前端（即图片右侧的 JSON 数据）。

### 4. 流程总结

- **无令牌/过期** -> 返回 None
- **查不到用户** -> 抛出异常
- **校验全通过** -> 返回用户数据

## **ORM 联表查询的写法**

select( 查询的主体模型类, 字段重命名 ).join( jion 的模型类, join 的条件)

```python
select(
    News,
    Favorite.created_at.label("favorite_time"),
    Favorite.id.label("favorite_id")
)
.join(Favorite, Favorite.news_id == News.id)
```



## **模型类中，UniqueConstraint 的作用**

唯一约束

```python
class Favorite(Base):
    # 创建索引
    __table_args__ = (
        UniqueConstraint('user_id', 'news_id', name='user_news_unique')
        ......
    )
```

## **数据缓存**

缓存是一种存储机制，用于临时存储数据或计算结果，当再次需要这些数据时，可以快速从缓存中检索，而不是重新进行耗时或昂贵的获取和计算过程。

在网站开发中，缓存（Cache）是一个非常重要的概念，其核心作用是提高性能、降低延迟和减轻服务器负载。

主要优势：

1. 提升性能和用户体验
2. 减轻服务器/数据库负载
3. 降低网络延迟
4. 节省资源和成本

### **Redis**

Redis 是一种高性能的 Key-Value 存储系统，它将数据存储在内存中，因此读写速度极快，非常适合作为应用层的缓存服务。

在 FastAPI 这样的后端框架中，通常在应用层使用像 Redis 这样的内存数据存储作为缓存。

使用步骤: 安装 Redis 服务端 -> 配置 Redis 客户端 -> 封装缓存操作 -> 设计缓存策略

#### **配置 Redis 客户端**

```python
import redis.asyncio as redis

redis.Redis(...)
```



➢ `host`：Redis 服务器地址
➢ `port`：端口号 6379
➢ `db`：数据库编号 (0~15)
➢ `decode_responses`：是否将返回的数据从字节流解码为字符串

```python
import redis.asyncio as redis

REDIS_HOST = 'localhost'
REDIS_PORT = 6379
REDIS_DB = 0


# 创建 Redis 的连接对象
redis_client = redis.Redis(
    host=REDIS_HOST,        # Redis 服务器的主机地址
    port=REDIS_PORT,        # Redis 端口号
    db=REDIS_DB,            # Redis 数据库编号, 0~15
    decode_responses=True   # 是否将字节数据解码为字符串
)
```

#### **封装缓存操作**

缓存操作就是围绕 Redis 做“存、取、删、判断、过期”等操作，让数据访问更快、数据库压力更小。

Redis 存储数据：key - value

| 方法     | 参数                                         | 描述                                  |
| :------- | :------------------------------------------- | :------------------------------------ |
| `setex`  | `key: str,` `expire: int (秒),` `value: str` | 设置缓存并指定过期时间（秒）          |
| `get`    | `key: str`                                   | 获取缓存值。若缓存不存在，返回 `None` |
| `delete` | `key: str`                                   | 删除指定的缓存键                      |
| `exists` | `key: str`                                   | 检查缓存键是否存在，返回布尔值        |

#### **设计缓存策略**

最常见的策略 - **旁路策略**

➢ 读：先查缓存，有数据则返回，没有数据则查询数据库

➢ 写：更新数据库后，更新或删除缓存数据

旁路缓存策略（Cache-Aside）是一种常见的缓存策略，其核心概念是应用程序主动管理缓存，在读取数据时先检查缓存，如果缓存中没有数据，则从数据库或其他数据源加载数据，并将数据存入缓存；当数据更新或删除时，应用程序也负责更新或删除缓存中的数据

缓存 Key (唯一), 以新闻列表为例 : key =  news:list分类 ID:页码:每页数量
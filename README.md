服务于某个问答小程序的ai生成实例问题和评论
### 初始化
```
uv sync
```
### 配置
`config.json`
|字段|说明|示例|
|-|-|-|
|admin.username|管理员账号|admin|
|admin.token|管理员token|xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx|
|base_url|服务器地址|https://xxxx.work:8000|
|openai_base_url|ai端口|https://api.com/v1|
|openai_api_key|ai凭证|xxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx|
### 功能
#### 清除所有问题
```
uv run clear_data.py
```
#### ai 生成示例问题和解答（record.json已经有了数据，不必重新生成）
```
uv run generate_question.py
```
#### 填充示例问题和解答到平台
```
uv run put_to_server.py question
uv run put_to_server.py comment
```
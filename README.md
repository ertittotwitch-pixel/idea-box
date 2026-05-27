# 灵感盒子 API

给自己的脑子开个接口——存想法碎片、随机取一条、按标签筛选。

## 技术栈

- Python 3
- FastAPI
- JSON 文件存储

## 快速开始

```bash
pip install -r requirements.txt
python main.py
```

服务跑在 `http://localhost:8000`，打开浏览器访问即可看到交互式 API 文档（Swagger）。

## API

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | 欢迎页 |
| POST | `/ideas` | 存一条灵感 |
| GET | `/ideas` | 查看所有（支持 `?tag=xxx` 筛选） |
| GET | `/ideas/random` | 随机来一条 |
| GET | `/tags` | 查看所有标签 |

## 示例

```bash
# 存一条
curl -X POST http://localhost:8000/ideas \
  -H "Content-Type: application/json" \
  -d '{"content": "把个人主页的背景换成翻动的书页", "tag": "设计"}'

# 随机取一条
curl http://localhost:8000/ideas/random
```

---

跟 AI 一起写的，FastAPI 代码它写了 80%，调 bug 花了两倍时间。

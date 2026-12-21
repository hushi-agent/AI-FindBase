# AI-FindBase

## 团队开发环境

本项目统一使用 Miniconda 管理 Python 环境。

- Conda 环境：`ai-order-query`
- Python：`3.13`
- FastAPI：`0.168.3`
- Uvicorn：`0.58.0`

## 获取项目

```bash
git clone https://github.com/hushi-agent/AI-FindBase.git
cd AI-FindBase
```

## 创建环境

```bash
conda create -n ai-order-query python=3.13 -y
conda activate ai-order-query
```

如果环境已经存在，直接激活：

```bash
conda activate ai-order-query
```

## 安装依赖

```bash
python -m pip install fastapi==0.168.3 uvicorn==0.58.0
```

## 启动服务

```bash
python -m uvicorn app.main:app --reload
```

启动后访问：

- 首页：http://127.0.0.1:8000/
- 健康检查：http://127.0.0.1:8000/health

## 团队协作

开始开发前先同步远程代码：

```bash
git pull origin main
```

提交改动：

```bash
git add .
git commit -m "描述本次改动"
git push origin main
```

如果环境、依赖、启动方式或接口发生变化，请同步更新本 README。

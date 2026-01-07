# 金融问答RAG项目

本项目为基于RAG（检索增强生成）的金融智能问答系统，包括前端、后端与金融知识库。

## 项目结构

```
金融RAG问答项目/
├── backend/       # FastAPI后端，RAG逻辑
│   ├── main.py    # API入口
│   ├── rag.py     # RAG核心逻辑
│   ├── db.py      # 向量库/知识导入
│   └── requirements.txt
├── frontend/      # React+Vite简单前端
│   ├── src/
│   │   ├── App.jsx    # 主页面
│   │   └── main.jsx   # 启动
│   ├── package.json
│   └── vite.config.js
├── data/          # 示例知识文本
│   └── finance_sample.txt
└── README.md
```

## 快速启动

### 1. 安装后端依赖&运行

```bash
cd backend
pip install -r requirements.txt
# 硅基流动API密钥已直接在rag.py内填写，需要更换请修改rag.py，或建议改为用env变量：SILICONFLOW_API_KEY=xxx
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

▶️ 默认已经对接【硅基流动API】（https://api.siliconflow.cn），无需openai依赖！

### 2. 安装前端依赖&运行

```bash
cd ../frontend
npm install
yarn dev
# 打开 http://localhost:5173 查看页面
```

## 主要流程

1. 前端输入金融问题，POST到`/api/ask`
2. 后端RAG检索知识chunk（faiss向量库+本地金融知识），用硅基流动API生成答案
3. 前端页面展示回复内容

## 知识扩展与向量库说明
- 扩展知识：编辑`data/finance_sample.txt`，按段落每段一个知识点。
- 支持自定义更大模型和更多向量库实现（可升级Milvus/PG等）。

## 安全说明
- 密钥可放在系统环境变量：`SILICONFLOW_API_KEY=你的密钥`，建议安全使用
- 示例代码默认已写明密钥，仅作测试演示用。正式部署请勿泄漏API密钥！

## 声明
仅供学习交流，API KEY及隐私数据保护需自行把控。

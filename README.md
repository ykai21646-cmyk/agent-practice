# agent-practice

21 天 Agent 练手记录。每天一个亲手调通的任务，代码全部手写，不用 AI 补全。

**第 1 周目标**：拿到一份没见过的 API 文档，30 分钟内用 Python 跑通第一次调用，报错知道该看哪里。所有请求都用 `requests` 手写，不用任何 SDK。

## 环境准备

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install requests python-dotenv
```

在根目录新建 `.env`，放入以下 key（`.env` 已写进 `.gitignore`，不会被上传）：

```
GITHUB_TOKEN=
OPENAI_API_KEY=
TAVILY_API_KEY=
```

运行某一天的代码时，先进入对应文件夹，比如 `cd day01`，生成的文件会保存在该文件夹里。

## 第 1 周：HTTP 和 JSON 调通

| 文件夹 | 做了什么 | 怎么运行 |
|---|---|---|
| day01 | 天气查询：先用 Open-Meteo Geocoding API 把城市名转换成经纬度，再用 Forecast API 查未来 3 天的最高、最低气温；城市不存在时给出提示，程序不崩 | `python weather.py 杭州` |
| day02 | httpbin 实验室：带参数的 GET、带 JSON body 的 POST、自定义请求头、超时捕获；按状态码分别处理：401 不重试，429 / 500 用指数退避重试（1s → 2s → 4s） | `python http_lab.py` |
| day03 | GitHub API：拉取用户的公开仓库，按 star 数排序，取前 5 个存进 `repos.json`（中文不转码）；通过分页参数 `per_page` 拿全数据；用 `.env` + `python-dotenv` 管理 token，额度从每小时 60 次提升到 5000 次 | `python repos.py <用户名>` |
| day04 | 命令行多轮聊天：直接用 `requests` 调用 Chat Completions 接口，自己维护 `messages` 历史来实现上下文记忆；每轮打印 token 用量；key 无效时给出提示，程序不崩 | `python chat.py` |
| day05 | 记账小工具：用 JSON mode 让模型输出结构化数据，`validate` 函数逐项检查字段和类型，检查不通过就把错误信息拼回 prompt 让模型重新生成（最多重试 2 次）；结果追加写入 `expenses.json`，并按类别汇总 | `python expense.py` |
| day06 | 陌生文档 30 分钟测试：没看过 Tavily 文档的前提下，从 API Reference 找到接口，用 `requests` 调通搜索，打印前 5 条结果的标题和链接 | `python search.py "关键词"` |
| day07 | 空白重写：不看旧代码，限时 45 分钟，从零重写 day04 的多轮聊天程序 | `python chat.py` |

> 题单原本用 DeepSeek，这里用的是 OpenAI 的 Chat Completions 接口。两者的接口格式基本一致，切换只需要改网址、模型名和 key。

## 这一周学会的

- 读接口文档：找网址、参数表、返回示例
- `requests` 的 GET / POST，以及 `params`、`json`、`headers`、`timeout` 这几个参数
- 从嵌套的 JSON 里一层层取值
- 读 Traceback：先看最后一行，再找属于自己文件的那一行
- 状态码的含义和处理方式，超时处理，指数退避重试
- 用 `.env` 管理密钥，用 `.gitignore` 防止密钥泄露
- 大模型的「无状态」：上下文记忆靠自己维护聊天记录
- 结构化输出 + 格式校验 + 自动重试

## 学习日志

每天的卡点和收获见 [log.md](log.md)。

## 想跟着这份题单一起学？

仓库里有两样东西可以直接拿去用：

- **题单原文**：根目录下的 `Agent 练手题单：21 天调通计划.md`
- **陪练 skill**：[`skills/agent-21day-coach/SKILL.md`](skills/agent-21day-coach/SKILL.md)。它会让 Claude 当你的陪练老师，按「Exercism 热身 → 当天任务」的顺序，一次只讲一步，只给提示不给答案，需要查文档的地方会提醒你自己去找

**在 Claude 网页版或桌面版里使用：**

1. 下载 `skills/agent-21day-coach/SKILL.md` 这个文件
2. 打开 claude.ai/plugins，点「Add」→「Upload plugin」，选中刚下载的 `SKILL.md`
3. 个人账号需要先打开 Settings › Capabilities 里的「Code execution and file creation」
4. 新开一个对话，说「开始 day01」或者「热身做完了，开始 dayXX」

**在 Claude Code 里使用：** 把 `skills/agent-21day-coach` 整个文件夹复制到 `~/.claude/skills/` 下面。

**开始之前要准备的：** 一个 GitHub 账号、一个 Exercism 账号（用 GitHub 登录就行），以及第 4 天开始要用的大模型 API key（DeepSeek 或 OpenAI 都可以）。

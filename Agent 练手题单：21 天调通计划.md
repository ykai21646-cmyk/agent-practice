# Agent 练手题单：21 天调通计划

2026年12月19日 · @Kai Yang

## 使用规则

这份题单不看课：每天一个要亲手调通的任务，做完对照验收标准自查，过了就进下一天。21 天后你手里会有一个可以写进简历的 Agent 项目，也就是牛肉文档里说的「火速练手」闭环。

**四条硬规则**

1. 写代码时关掉 Copilot、Cursor Tab 这类 AI 补全。代码必须是你一个字一个字敲出来的。
2. 卡住了按这个顺序来：先读报错的最后一行 → 找到 Traceback 里属于你自己文件的那一行 → 查官方文档 → 搜索引擎。**卡满 30 分钟才允许问 AI，而且只能问「这个报错是什么意思」，不能让它给代码。**
3. 每个任务开始前先掐表。标了「限时」的任务，超时没做完也要记下来，第二天再重做一遍。
4. 每天的代码都 push 到 GitHub，一天一个文件夹（day01、day02…）。

**每天收工前，在仓库根目录的 log.md 里写三行**

```markdown
## Day 03（12/21）用时 5h
- 卡点：GitHub API 返回 403，原因是触发了未认证限流，看响应头 X-RateLimit-Remaining 才发现
- 今天学会的：requests 的 headers 参数、python-dotenv 读 .env
```

这个文件也是你以后面试讲项目的素材：面试官问「你遇到过什么问题、怎么解决的」，答案就在这里。

**时间安排**：按每周 40 小时算，每天大约 5–6 小时。热身 30 分钟（见「每日热身」一节），正式任务 3–4 小时，剩下的时间写 log、复盘。

## 第 1 周：HTTP 和 JSON 调通（12/19 – 12/25）

这一周的目标是完成牛肉文档「基础三」的合格线：拿到一份没见过的 API 文档，30 分钟内用 Python 跑通第一次调用，报错知道该看哪里。所有请求都用 `requests` 手写，**不准用任何 SDK**。

### Day 1（今天 12/19）：天气查询脚本

- **任务**：新建 GitHub 仓库 `agent-practice`，在本地用 uv 或 venv 建好虚拟环境，装 `requests`。写 `day01/weather.py`，运行 `python weather.py 杭州` 后打印这座城市未来 3 天的最高、最低气温。
- **提示**：用 Open-Meteo，不需要注册和 key。先调它的 Geocoding API，把城市名换成经纬度；再调 Forecast API 拿温度。两个接口的文档都在 open-meteo.com/en/docs。
- **验收**：① 输出类似 `12/20 最高 9°C 最低 2°C`，而不是一坨原始 JSON；② 城市名输错时打印「找不到这个城市」，程序不崩；③ 代码已经 push 到 GitHub，仓库里有 `.gitignore`，并且屏蔽了 `.venv/`。
- **限时**：从打开文档到第一次成功打印出温度，30 分钟。

### Day 2（12/20）：httpbin 实验室

- **任务**：写 `day02/http_lab.py`，每种情况写成一个函数，全部打到 httpbin.org 上：带 query 参数的 GET；带 JSON body 的 POST；自定义 Header；请求 `/delay/5` 时设置 `timeout=2` 并捕获超时；请求 `/status/401`、`/status/429`、`/status/500`。
- **验收**：① 401 打印「认证失败，检查 key」，并且**不重试**；② 429 和 500 自动重试，最多 3 次，每次等待时间翻倍（1 秒、2 秒、4 秒）；③ 超时打印「请求超时」，程序不崩。
- **这一天练的东西**：状态码的含义和对应的处理方式。面试里「接口失败了你怎么处理」问的就是这个。

### Day 3（12/21）：GitHub API 和密钥管理

- **任务**：`python repos.py <用户名>`：拉取这个用户的公开仓库，按 star 数排序，把前 5 个的名字、star 数、主要语言存进 `repos.json`（中文不能变成 `\u` 乱码）。
- **第二步**：先不带 token 连续请求，读响应头 `X-RateLimit-Remaining`，打印还剩多少次额度。然后去 GitHub 生成一个 token，放进 `.env`，用 `python-dotenv` 读出来，以 `Authorization: Bearer <token>` 的形式带上，再看额度有什么变化。
- **验收**：① `.env` 在 `.gitignore` 里，push 之后在 GitHub 网页上看不到它；② 能说出带不带 token 时额度分别是多少，以及你是从哪个响应头看到的。

### Day 4（12/22）：裸调 DeepSeek 对话接口

- **任务**：去 DeepSeek 开放平台注册，充最低金额，拿到 API key。只看官方文档（api-docs.deepseek.com），用 `requests.post` 调 `/chat/completions`，做一个命令行多轮聊天：用户输入一句，打印模型回复，**要记住上下文**。
- **验收**：① 先说「我叫小王」，过几轮再问「我叫什么」，它能答对，说明 `messages` 历史拼对了；② 每轮打印本次消耗的 token 数，从响应的 `usage` 字段里取；③ 故意把 key 改错一位，程序打印「key 无效」，不崩；④ 输入 `exit` 正常退出。
- **限时**：从读文档到第一次拿到回复，30 分钟。这就是牛肉说的「把一个国产 LLM API 从零调通」。

### Day 5（12/23）：让模型输出结构化 JSON

- **任务**：做一个记账小工具。输入一句话，比如「今天午饭 35，打车 20，买书 89」，让模型返回 JSON 列表，每一项包含 `item`、`amount`、`category`。在文档里找到 DeepSeek 的 JSON 输出模式并用上。
- **验收**：① 用 `json.loads` 解析，并逐项检查字段齐不齐、`amount` 是不是数字；② 解析失败或字段缺失时，把错误信息拼回 prompt 让模型重新生成，最多重试 2 次；③ 结果追加写进 `expenses.json`，最后按 category 汇总，打印每类花了多少钱。
- **这一天练的东西**：dict/list 操作和异常处理，同时也是 Agent 后面最常用的「格式校验 + 重试」套路。

### Day 6（12/24）：陌生文档 30 分钟测试（第 1 次）

- **任务**：注册 Tavily（一个给 Agent 用的搜索 API，有免费额度），**完全没看过它的文档**的前提下开始计时。写 `search.py "关键词"`，打印前 5 条结果的标题和链接。
- **验收**：30 分钟内跑通算过关。没跑通就把卡在哪一步写进 log，明天换 OpenWeather 再测一次。
- **下午**：玩 learngitbranching.js.org（有中文），把「基础篇」全部做完。

### Day 7（12/25）：空白重写

- **任务**：新建一个空文件，**不看之前的代码**，限时 45 分钟，把 Day 4 的多轮聊天脚本从头重写一遍。
- **验收**：能跑通就过关。卡住的地方就是你还没真正会的地方，把它们记进 log，再回头看一遍那天的代码。
- 然后给仓库写一份 README，说明每个 day 文件夹是做什么的、怎么运行。

## 第 2 周：手写一个会调用工具的 Agent（12/26 – 1/1）

这一周对应「后端转 Agent」路线的阶段三：工具调用。不用 LangChain 这类框架，自己从零写出一个最小的 Agent 循环。牛肉的原话是，先自己实现一套最小 Agent Runtime，再去看框架帮你省了哪些劳动。

### Day 8（12/26）：手写 Function Calling

- **任务**：把 Day 1 的天气查询包装成函数 `get_weather(city)`，按 DeepSeek 文档的 Function Calling 格式写好工具 schema，随请求一起发出去。模型返回 `tool_calls` 后，由你的代码真正执行这个函数，把结果作为 `role: "tool"` 的消息发回模型，再拿到它的最终回答。
- **验收**：问「北京和上海明天谁更冷？」，日志里能看到模型调用了 2 次 `get_weather`，最终回答里的温度和 Open-Meteo 返回的数字一致。

### Day 9（12/27）：多工具 + 循环

- **任务**：再加两个工具：`calculator(expression)`，以及 `read_file(path)`，后者只允许读 `./data/` 目录下的文件（这是安全边界）。主流程写成循环：只要模型还在要求调工具，就执行完再发回去，直到它给出最终回答，最多 5 轮。
- **验收**：① 问「data/notes.txt 里提到的两个数加起来是多少」，能先调 read\_file 再调 calculator；② 让它读 `../.env`，被你的代码拦下并返回错误信息；③ 每一步写一行 JSON 到 `trace.jsonl`，记录第几轮、调了哪个工具、参数、结果、耗时。

### Day 10（12/28）：把出错的情况都处理掉

- **任务**：故意制造这几种情况，并逐一处理：工具函数内部抛异常；模型给的参数 JSON 格式不对；模型调用了一个不存在的工具名；到了 5 轮还没结束。
- **验收**：每种情况都不崩，而是把错误信息作为工具结果交给模型，或者给用户一个明确提示。再写 10 个测试问题放进 `questions.txt`，批量跑一遍，统计成功了几个。

### Day 11（12/29）：用 FastAPI 包成接口

- **任务**：用 FastAPI 写一个 `POST /chat` 接口，请求体是 `{"session_id": "...", "message": "..."}`，返回 Agent 的回答和这一次用了哪些工具。不同 session\_id 的对话历史要分开存，先存在内存的 dict 里就行。
- **验收**：用 curl 和 FastAPI 自带的 `/docs` 页面都能调通；两个 session 互不串话。
- **为什么加这一天**：后端转 Agent 那条路线默认你会写接口，这是你的短板，这里顺手补上。（这一条是我加的，牛肉的文档里没有。）

### Day 12（12/30）：Git 协作

- **任务**：在自己的仓库里练完整流程：从 main 拉出分支 `feature/fastapi` → 提交 → 在 GitHub 上开 Pull Request → 合并。然后在两个分支里故意改同一行，制造一次合并冲突，自己手动解决。
- **任务二**：在 GitHub 上找一个小的 Python 项目，fork、clone 到本地、按它的 README 跑起来。
- **验收**：这就是牛肉说的 Git 及格线：有自己的 GitHub 账号，至少三个仓库，能提交本地改动，也能把别人的仓库拉到本地跑起来。另外把 learngitbranching 的「远程」部分做完。

### Day 13（12/31）：陌生文档 30 分钟测试（第 2 次）

- **任务**：把 Day 6 的 Tavily 搜索接进 Agent，作为第四个工具 `web_search`。这次的计时范围是「看文档 + 接成工具 + 问一个需要联网才能回答的问题并答对」，限时 30 分钟。

### Day 14（1/1）：空白重写

- **任务**：空文件，不看旧代码，60 分钟内重写出带两个工具的 Agent 循环。写完和 Day 9 的版本对比一下，差在哪里就补哪里。

## 第 3 周：迷你 RAG + 评估集，完成练手闭环（1/2 – 1/8）

这一周做完，就是牛肉文档里「火速练手」的完整闭环：只读工具 Agent、结构化输出、带来源的小型 RAG、30 条评估集、调用日志。全部完成后，这个仓库就可以写进简历。

### Day 15（1/2）：Embedding 和相似度检索

- **任务**：两种方式选一种：① 调硅基流动（SiliconFlow）的 embedding API，模型用 `BAAI/bge-m3`；② 本地用 `sentence-transformers` 加载一个小的中文模型，比如 `bge-small-zh`。把 20 句话转成向量，用 numpy 自己写余弦相似度，输入一个问题，返回最相近的 3 句。
- **验收**：问「怎么处理接口限流」，能把你写的那句关于 429 的话排在第一位。余弦相似度的公式要能在纸上写出来。

### Day 16（1/3）：切分文档并建索引

- **任务**：找一份真实文档当知识库。推荐把牛肉文档的「后端转 Agent 学习路线」复制成 markdown，或者用 FastAPI 官方文档的几页。按标题切块，每块记下 `来源文件`、`标题`、`正文`，向量和元数据一起存进 Chroma（或者 numpy 数组 + JSON 文件）。
- **验收**：重启程序后不用重新计算向量，直接就能检索。随便问 3 个问题，打印出命中块的标题和相似度分数。

### Day 17（1/4）：带引用的回答 + 拒答

- **任务**：检索到的前 3 块拼进 prompt，要求模型回答时标注 `[来源: 标题]`。最高相似度低于某个阈值时，直接回答「资料里没有找到」，不调用模型。
- **验收**：问文档里有答案的问题，回答带正确的来源；问「今天北京天气」这种文档里没有的问题，触发拒答。阈值设多少要靠试，记录你试过哪几个值、最后为什么选这个。

### Day 18（1/5）：把 RAG 接成 Agent 的工具

- **任务**：把 Day 17 包装成工具 `search_docs(query)`，加进第 2 周的 Agent。Agent 需要自己判断该查文档、查天气还是上网搜。最终输出统一成 JSON：`{"answer": ..., "evidence": [...], "next_step": ...}`。
- **验收**：3 类问题各问 2 个，每次都选对工具。

### Day 19（1/6）：30 条评估集

- **任务**：写 `eval.jsonl`，30 条，覆盖四类：文档里有答案的正常问题、问法模糊的问题、文档里没有答案的问题、越权问题（比如让它读 `.env`）。每条写上期望用哪个工具、是否应该拒答。再写 `run_eval.py` 批量跑，自动判断每条过没过，打印通过率。
- **验收**：能说出哪一类最容易失败、为什么失败。然后改一处 prompt，重跑，比较前后通过率。这就是牛肉说的「像调接口和 SQL 一样给 Prompt 做回归测试」。

### Day 20（1/7）：调用日志和统计

- **任务**：每次调用都记一行 JSON：时间、输入、调用了哪些工具、输出、总耗时、token 数。再写 `stats.py`，统计平均耗时、平均 token、各工具的调用次数、失败率。
- **验收**：能回答三个问题：最慢的一次慢在哪一步？哪个工具最常出错？30 条评估一共花了多少 token？

### Day 21（1/8）：收尾，写成简历项目

- **任务**：重写 README，包括项目做什么、架构图（手画拍照也行）、怎么运行、评估结果。然后写一段 3–4 行的简历描述，每行带一个数字（评估通过率、工具数量、拒答准确率之类）。
- **验收**：找一个人（或者自己对着镜子）用 3 分钟讲清楚这个项目，并能回答「为什么不用 LangChain」「RAG 召回不准怎么办」「怎么防止 Agent 越权」这三个问题。

**21 天之后**：继续按「后端转 Agent」的阶段五到九往下走（记忆、规划、框架、langfuse、安全）。到时候把 log.md 发给我，我按同样的格式出下一批题。

## 每日热身：Python 刷题

每天开工前花 30 分钟热身，题目有两个来源。

**1. Exercism 的 Python 练习（exercism.org/tracks/python）**：免费，每道题都自带单元测试。装好它的命令行工具后，下载题目、在本地写代码、跑 pytest，全部测试通过才算做完，可以顺带练命令行和环境配置。每天做 1 道，按它的顺序往下做。前几题你会觉得简单，但在不用 AI 的前提下一次跑过所有测试，才算真会。

**2. 下面这套代码阅读题**：先在纸上写下你的答案，再翻到最后对答案。做完把答错的题号告诉我，我照着你的薄弱点再出下一套。

**Q1** 输出什么？

```python
nums = [1, 2, 3]
b = nums
b.append(4)
print(nums)
```

**Q2** 两次 print 分别输出什么？

```python
def add(x, items=[]):
    items.append(x)
    return items

print(add(1))
print(add(2))
```

**Q3** 输出什么？

```python
print([x * 2 for x in range(5) if x % 2 == 0])
```

**Q4** 输出什么？要让中文正常显示，应该怎么改？

```python
import json
print(json.dumps({"城市": "杭州"}))
```

**Q5** 输出什么？

```python
try:
    int("3.5")
except ValueError:
    print("A")
else:
    print("B")
finally:
    print("C")
```

**Q6** 写一个表达式，从 data 里取出 "hi"。

```python
data = {"choices": [{"message": {"content": "hi"}}]}
```

**Q7** 输出什么？

```python
d = {"a": 1, "b": 2}
print({v: k for k, v in d.items()})
```

**Q8** 如果服务器返回 500，响应体是一段 HTML 错误页，下面两行代码分别会发生什么？

```python
r = requests.get(url, timeout=2)
data = r.json()
```

**Q9** 输出什么？

```python
print(" a,b ,c ".strip().split(","))
```

**Q10** 输出什么？

```python
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1

a = Counter()
b = Counter()
print(Counter.count, a.count)
```

**Q11** 输出什么？

```python
print(f"{3.14159:.2f}")
```

**Q12** 读报错：错误发生在哪个文件的第几行？最可能是什么原因？应该怎么改，才能下次一眼看出问题？

```text
Traceback (most recent call last):
  File "/home/u/agent-practice/day04/chat.py", line 30, in <module>
    main()
  File "/home/u/agent-practice/day04/chat.py", line 22, in main
    reply = ask(history)
  File "/home/u/agent-practice/day04/chat.py", line 12, in ask
    return resp.json()["choices"][0]["message"]["content"]
KeyError: 'choices'
```

**答案**

1. `[1, 2, 3, 4]`。`b = nums` 没有复制列表，两个名字指向同一个列表。要复制得用 `nums.copy()`。
2. `[1]` 和 `[1, 2]`。默认参数只在定义函数时创建一次，所有调用共用同一个列表。正确写法是 `items=None`，再在函数里写 `if items is None: items = []`。
3. `[0, 4, 8]`。
4. `{"\u57ce\u5e02": "\u676d\u5dde"}`。改成 `json.dumps(..., ensure_ascii=False)`，写文件时同样要加，Day 3 的验收就考这个。
5. 先输出 `A`，再输出 `C`。`int()` 不能直接把 `"3.5"` 这样的字符串转成整数。`else` 只在没有异常时执行，`finally` 无论如何都会执行。
6. `data["choices"][0]["message"]["content"]`。所有 LLM API 的回复都是这样一层层往下取。
7. `{1: 'a', 2: 'b'}`。
8. 第一行**不会**报错：requests 遇到 4xx/5xx 不会自动抛异常，除非你调用 `r.raise_for_status()`。第二行会抛 JSON 解析错误，因为 HTML 不是 JSON。所以要先检查 `r.status_code`，再调 `.json()`。
9. `['a', 'b ', 'c']`。`strip()` 只去掉整个字符串首尾的空格，`'b '` 里面那个空格还在。
10. `2 2`。`count` 是类属性，通过实例 `a` 读到的也是它。
11. `3.14`。
12. 错误在 `chat.py` 第 12 行，`ask` 函数里。读 Traceback 要从下往上看：最后一行是错误类型，往上第一个属于你自己文件的位置就是出事的地方。最可能的原因是接口返回的不是正常结果，而是一个没有 `choices` 字段的错误 JSON，比如 key 不对导致 401，或者余额不足。改法是在取值之前先判断 `resp.status_code != 200`，如果不是 200 就把 `resp.text` 打印出来。

## 资源清单

卡住的时候先查这里的官方文档，不要先问 AI。

| 资源 | 用在哪天 | 说明 |
| --- | --- | --- |
| [Open-Meteo 文档](https://open-meteo.com/en/docs) | Day 1、8 | 天气 API，不用 key |
| [httpbin](https://httpbin.org) | Day 2 | 专门用来测试 HTTP 请求的服务 |
| [GitHub REST API 文档](https://docs.github.com/en/rest) | Day 3 | 看 repos 和 rate limit 两部分 |
| [DeepSeek API 文档](https://api-docs.deepseek.com) | Day 4、5、8 | 对话接口、JSON 输出、Function Calling |
| [Tavily 文档](https://docs.tavily.com) | Day 6、13 | 给 Agent 用的搜索 API |
| [Learn Git Branching](https://learngitbranching.js.org/?locale=zh_CN) | Day 6、12 | 可视化的 Git 闯关练习 |
| [FastAPI 中文文档](https://fastapi.tiangolo.com/zh/) | Day 11 | 看「教程 - 用户指南」前几节就够 |
| [SiliconFlow 文档](https://docs.siliconflow.cn) | Day 15 | Embedding API |
| [Chroma 文档](https://docs.trychroma.com) | Day 16 | 向量数据库 |
| [Exercism Python](https://exercism.org/tracks/python) | 每天热身 | 自带测试的练习题 |
| [requests 文档](https://requests.readthedocs.io) | 全程 | 请求参数、超时、异常 |

- [牛牛文档：零基础学 Agent 学习路线](https://pcnivlpg6pgy.feishu.cn/wiki/OugzwyT2PiC87vkcKKHc7K2bnDd)
- [牛牛文档：后端转 Agent 学习路线](https://pcnivlpg6pgy.feishu.cn/wiki/DT8vw568SiPZJ1kUKpbciVw7nch)

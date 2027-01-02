# 学习日志

## Day 01（12/20）
- 卡点：城市不存在时报 `KeyError: 'results'`，在出错的那一行前面 print 了 data，才发现 API 根本没返回 results 字段；`if "result" not in data` 少写了一个 s，导致正常的城市也被判成不存在；天气接口的坐标一开始写死成了杭州，查别的城市结果也一样
- 今天学会的：API 和接口文档（网址、参数表、返回示例）、URL 参数拼接（`?` 和 `&`）、`requests.get` 的 params 和 timeout、字典 / 列表一层层取值、for + range、f-string、`sys.argv`、读 Traceback（先看最后一行，再找自己的文件）、`.gitignore`、git init / commit / push

## Day 02（12/21）
- 卡点：`test_status` 一开始没有发请求，判断的是自己传进去的数字，而不是服务器返回的 `r.status_code`；404 走进 else 之后没有 return，结果又请求了 3 次
- 今天学会的：GET 和 POST 的区别（params 会全部变成字符串，json body 能保留类型）、请求头和 User-Agent、`timeout` 加 `try/except requests.Timeout`、状态码分类（401 不重试，429 / 500 重试）、指数退避重试（`time.sleep` + `wait *= 2`）

## Day 03（12/22）
- 卡点：只拿到 30 个仓库，查 GitHub 文档才知道默认分页 `per_page=30`，最大能设到 100；append 的时候把一个仓库拆成了 3 个字典；文件名又少写了一个 s（repo.json）
- 今天学会的：分页、`sorted(key=函数, reverse=True)` 加切片取前 5、`json.dump` 的 `ensure_ascii=False` 和 `encoding="utf-8"`、响应头 `X-RateLimit-Limit` / `X-RateLimit-Remaining`（不带 token 每小时 60 次，带 token 5000 次）、`.env` + `python-dotenv` + `Authorization: Bearer`

## Day 04（12/23）
- 卡点：一开始每轮都是新请求，模型记不住名字；AI 的回答 append 进去时 role 写成了 user；key 错误时报的是 `KeyError: 'choices'`，原因是 401 返回的是错误 JSON，里面没有 choices；`int + str` 报 TypeError，改用 f-string 解决
- 今天学会的：大模型是无状态的，上下文记忆要靠自己维护 messages（放在循环外面，user 和 assistant 都要 append）、`usage` 里的 token 统计（发送的 token 会越来越多，因为每轮都重发整段聊天记录）、`input` + `while True` + `break` / `continue`、失败时用 `messages.pop()` 删掉刚才那句

## Day 05（12/26 – 12/27）
- 卡点：JSON mode 只能返回对象，不能直接返回列表，要在 prompt 里写明格式 `{"items": [...]}`；`"category" in [...]` 检查的是 "category" 这个字符串，而不是它对应的值；validate 通过时返回了 "校验通过" 而不是 None；system 和 user 的指令冲突时，模型听 system 的，所以重试修不好 prompt 本身写错的问题；`append` 和 `extend` 用混了，导致列表套列表
- 今天学会的：system 角色、`response_format: json_object`、`json.loads`、`isinstance`、`enumerate`、`JSONDecodeError`、用自己造的错误数据做单元测试、「格式校验 + 错误信息拼回 prompt + 重试」、`for...else`、`os.path.exists` + `json.load` 追加写文件、用字典按类别汇总
- 待优化：validate 只返回第一个错误，导致模型要一个一个地改，多花了重试次数

## Day 06（12/28）
- 卡点：第一次用了 Tavily 的 Python SDK，违反了第 1 周不用 SDK 的规定，后来在 API Reference 里找到网址、POST 和 Bearer 的写法，用 requests 重写；把文档示例里的参数全抄了过来，跑通后删到只剩 query 和 max_results；`"query": "question"` 变量名外面多加了引号（第三次犯这类错误：变量名外面不要加引号）
- 今天学会的：拿到陌生文档先找 API Reference（网址、请求方法、key 放在哪里、参数）；照着示例跑通之后，删掉自己不懂的参数；learngitbranching 基础篇

## Day 07（12/28）
- 卡点：（待补）
- 今天学会的：不看旧代码，从零重写了 Day 04 的多轮聊天程序；写了第 1 周的 README

## Day 08（12/29）
- 卡点：`get_weather` 的 return 写在了 for 循环里面，只返回了 1 天的天气；第一次带 tools 请求报 400，读错误信息发现这个模型的 tools 和 `reasoning_effort` 冲突，加上 `"reasoning_effort": "none"` 解决；`arguments` 是字符串不是字典，要先 `json.loads`；问「北京和上海谁更冷」时打印出 None，打印整个 response 才发现模型一次只查一个城市，第二次请求又返回了纸条，所以改成了循环；循环里 append 成了 `response["content"]`，报错 `messages[1]` 是 null
- 今天学会的：Function Calling 的完整流程（模型写 tool_calls → 代码执行函数 → 用 `role: "tool"` + `tool_call_id` 把结果交回 → 模型给出最终回答）、函数永远是自己的代码执行的、tools schema 的写法、`**args` 解包传参、工具出错时把错误当结果返回而不是退出、最小 Agent 循环（最多 5 轮，没有 tool_calls 就 break，`for...else` 处理超出轮数）、看不懂返回结果就打印整个对象

## Day 09（12/30）
- 卡点：calculator 的 eval 写在了 for 循环的 else 里，只检查了第一个字符就执行，`1+__import__('os').getcwd()` 能绕过检查（安全漏洞）；return 的是传进来的表达式而不是计算结果；`except: Exception` 写法错误，函数返回了 None；read_file 里 `open("path")` 变量名外面又加了引号，而且 except 把错误写死成「文件不存在」，把真正的问题藏起来了；计时用 `perf_counter` 开始、`time.time` 结束，两块表混用，算出了 57 年
- 今天学会的：`eval` 很危险，要先逐个字符检查白名单、全部检查完再执行；`try / except Exception as e` 把真实错误信息返回给模型；用 `os.path.abspath` 把 `..` 算掉，再用 `startswith(base + os.sep)` 判断路径是否在 data 文件夹里；安全边界必须写在工具代码里，不能指望模型自己拒绝（模型真的去读了 `../.env`）；用字典 `TOOLS[name](**args)` 分发工具；jsonl 每行一个 JSON，用 `"a"` 模式追加；`time.perf_counter()` 测耗时，网络请求比本地操作慢上千倍

## Day 10（12/31）
- 卡点：工具不存在时，通用的 try/except 虽然接住了，但模型收到的只是 `'get_weather'`（KeyError 的报错信息），根本看不懂，所以要单独检查并写清楚错误说明；JSON 解析失败时，终端日志没打印、trace 里 args 是 null，事后看不出模型传了什么，要记录原始的 arguments 字符串；测试用的临时代码忘了删；批量跑 10 个问题全是 True，但仔细看发现：模型有时不调计算器自己心算、把「阿斯顿发生的」截成「阿斯顿」查到了一个真实的地方、夸大自己的能力（说会翻译写代码）
- 今天学会的：Agent 永远不能崩，出错时把清楚的错误说明作为工具结果交给模型，模型会自己补救（JSON 坏了会重新生成，还换成了 Beijing）；在循环层统一加 try/except 作为最后一道防线；每一张 tool_call 都必须有对应 tool_call_id 的回复；`MAX_ROUNDS` 常量 + 给用户看得懂的提示；把 Agent 包装成 `run_agent(question)` 函数，用元组返回（回答, 是否成功）；读 questions.txt 批量测试并统计；「程序没崩」不等于「回答正确」，要判断对错得事先写好期望；同一个问题每次跑的结果可能不一样

## Day 11（1/1）
- 卡点：`python main.py` 和直接输入 `main.py` 都没能启动服务器，要用 `fastapi dev main.py`；第一版直接 `return request`，没有按要求组装返回的字典；少了字段时一开始猜是 401，实际测试是 422；Windows PowerShell 里 `curl` 是别的命令的别名，要写 `curl.exe`，JSON 放进 body.json 用 `-d "@body.json"` 发送，避免引号问题；问「今天」的天气时模型说查不到，原因是 get_weather 用 `range(1, 4)` 跳过了今天，是工具给的信息不够，不是模型的错
- 今天学会的：从调用别人的 API 变成自己提供 API；FastAPI 的 `@app.post`、用 `class ...(BaseModel)` 定义请求体，FastAPI 会自动校验，格式不对返回 422；`/docs` 是自动生成的接口文档，可以直接在网页上测试；用了 `requests` 这种同步库就写 `def` 而不是 `async def`；服务器里不能 `sys.exit()`，否则整个服务都停了；被 import 的文件里不能留 `input` 这类顶层代码；用全局字典 `sessions` 按 session_id 分开存聊天记录，列表传进函数不会复制（热身题 Q1），所以函数里 append 的内容会留在字典里；内存里的 sessions 重启就没了，正式上线要存数据库

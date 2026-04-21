[
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> \*\*“使用 skill-creator 帮我优化这个虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * \*\*第三步：Claude虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  \*\*修虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”）。
      * **不该触发却触发了**：增加否定限制（如：“本技能不适用于数据库操作”）。

### 总结
虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”）。
      * **不该触发却触发了**：增加否定限制（如：“本技能不适用于数据库操作”）。

### 总结

`skill-creator` 的用法不是“写代码”，而是\*\*“喂数据”\*\*。你只要给它足够好的真实案例（包含噪音、路径、虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”）。
      * **不该触发却触发了**：增加否定限制（如：“本技能不适用于数据库操作”）。

### 总结

`skill-creator` 的用法不是“写代码”，而是\*\*“喂数据”\*\*。你只要给它足够好的真实案例（包含噪音、路径、口语），它就能利用 [Claude 的推理能力](https://agentskills.io/skill-creation/optimizing-descriptions#the-optimization-loop)虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”）。
      * **不该触发却触发了**：增加否定限制（如：“本技能不适用于数据库操作”）。

### 总结

`skill-creator` 的用法不是“写代码”，而是\*\*“喂数据”\*\*。你只要给它足够好的真实案例（包含噪音、路径、口语），它就能利用 [Claude 的推理能力](https://agentskills.io/skill-creation/optimizing-descriptions#the-optimization-loop) 帮你把那段 1024 字符以内的 `description` 磨练到最完美的状态。

你现在是手头已经虽然在文档中提到的 `skill-creator` 听起来像是一个黑盒工具，但它本质上是一个 **“元技能”（Meta-Skill）**——即一个专门用来生成和优化其他技能的智能体助手。

如果你想使用它，或者手动模仿它的工作流程，可以参考以下步骤：

### 1\. 准备你的“试卷” (Eval Queries)

首先，你需要像文档里说的那样，创建一个 `eval_queries.json` 文件。这是 `skill-creator` 运行的基础。

  * **格式要求**：必须包含 `query`（用户的提问）和 `should_trigger`（是否应该触发，布尔值）。
  * **例子**：
    ```json
    [
      { "query": "帮我把这个CSV转成图表", "should_trigger": true },
      { "query": "写一个斐波那契数列函数", "should_trigger": false }
    ]
    ```

### 2\. 调用 skill-creator

在支持 [Agent Skills](https://agentskills.io) 协议的客户端（如 [Claude Code](https://www.google.com/search?q=https://agentskills.io/client-showcase)）中，你可以直接通过对话指令来启动它：

> **“使用 skill-creator 帮我优化这个技能的描述，测试用例在 eval\_queries.json 里。”**

### 3\. 它背后的“全自动”流程

当你启动 `skill-creator` 后，它会按照以下逻辑自动运行：

  * **第一步：切分（Split）**
    它会把你的 JSON 文件随机打乱，分出 **60% 的训练集**（用来发现问题）和 **40% 的验证集**（用来最后考试）。
  * **第二步：并行压测（Parallel Eval）**
    它会疯狂调用你的 Agent，把训练集里的问题全问一遍（通常每个问题问 3 次），看 Agent 到底有没有根据你现在的 `description` 捡起这个技能。
  * **第三步：Claude 诊断（Improvement）**
    这是最智能的地方。它把“失败案例”丢给 Claude。Claude 会分析：“哦，用户提到‘表格’时 Agent 没反应，是因为你的描述里只写了‘CSV’。” 然后 Claude 会**自动改写**一段更牛的描述。
  * **第四步：生成 HTML 报告**
    它会给你一个链接，打开后你能看到像仪表盘一样的界面，显示触发率（Trigger Rate）的变化曲线。

### 4\. 手动“模拟”用法（如果你想自己来）

如果你不使用这个自动化工具，你也可以手动应用这套逻辑：

1.  **写描述**：先按 [Best Practices](https://agentskills.io/skill-creation/best-practices) 写一个初版。
2.  **跑测试**：手动输入 10 个测试词，看 Agent 反应。
3.  **修边界**：
      * **该触发没触发**：在 `description` 里增加场景描述（如：“即使没提到关键词也请使用”）。
      * **不该触发却触发了**：增加否定限制（如：“本技能不适用于数据库操作”）。

### 总结

`skill-creator` 的用法不是“写代码”，而是\*\*“喂数据”\*\*。你只要给它足够好的真实案例（包含噪音、路径、口语），它就能利用 [Claude 的推理能力](https://agentskills.io/skill-creation/optimizing-descriptions#the-optimization-loop) 帮你把那段 1024 字符以内的 `description` 磨练到最完美的状态。

你现在是手头已经有一个写好的 `SKILL.md` 想要优化，还是正准备从零开始创建一个？
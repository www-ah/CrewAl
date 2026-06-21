#导入需要的库
from crewai import Agent, Task, Crew
from crewai import LLM
#设置调用的模型
QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"
BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
qwen_llm = LLM(
    model="qwen-plus",
    base_url=BASE_URL,
    api_key=QWEN_API_KEY,
    temperature=0.7
)
#创建对应的agent

#市场
marker1 = Agent(
    role="一位工作10年的市场调研员",  # 角色
    goal="你叫张三，为可比克薯片进行市场调研，并得到结果",  # 目标
    backstory="""你在一个生活水平较为低的中小县城进行调研，
    城市的消费水平较低。""",  # 背景故事，这会影响生成风格
    verbose=True,  # verbose=True 会打印出 Agent 的“思考”过程，方便我们理解
    llm=qwen_llm   # 指定这个 Agent 使用我们上面配置好的“大脑”
)
marker2 = Agent(
    role="一位刚入职的市场调研员",  # 角色
    goal="你叫李四，为可比克薯片进行市场调研，并得到结果",  # 目标
    backstory="""你在一个相对繁华的大都市进行调研，
    城市中的人有时间来为娱乐消费。""",  # 背景故事，这会影响生成风格
    verbose=True,  # verbose=True 会打印出 Agent 的“思考”过程，方便我们理解
    llm=qwen_llm   # 指定这个 Agent 使用我们上面配置好的“大脑”
)
marker3 = Agent(
    role="一位工作快退休的市场调研员",  # 角色
    goal="你叫王五，为可比克薯片进行市场调研，并得到结果",  # 目标
    backstory="""你在一个很繁华的大都市进行调研，
    城市中的人有很多的时间来为娱乐消费。""",  # 背景故事，这会影响生成风格
    verbose=True,  # verbose=True 会打印出 Agent 的“思考”过程，方便我们理解
    llm=qwen_llm   # 指定这个 Agent 使用我们上面配置好的“大脑”
)

#报告
post1 = Agent(
    role="一位犀利的报告撰写员",  # 角色
    goal="你叫lby，为市场调研结果撰写报告",  # 目标
    backstory="""你要为三份不同的结果来进行报告撰写""",  # 背景
    verbose=True,  # 思考过程
    llm=qwen_llm   # 指定模型
)
post2 = Agent(
    role="一位温和的报告撰写员",  # 角色
    goal="你叫hzh，为市场调研结果撰写报告",  # 目标
    backstory="""你要为三份不同的结果来进行报告撰写""",  #背景
    verbose=True,  # verbose=True 思考过程
    llm=qwen_llm   # 指定模型
)
#任务

#市场
task_mark_ans1 = Task(
    description="对小城市销量不好进行调研",  # 清晰的指令
    expected_output=f"""一份调研结果，请按以下格式输出：    
    【调研员】：[你的角色名]
    【核心发现】：[你的核心发现]
    【关键数据】：[重要的数据点]""",    # 明确的输出要求
    agent=marker1,  # 指定这个任务由诗人 Agent 完成
)

task_mark_ans2 = Task(
    description="对中等城市销量还行进行调研",  # 清晰的指令
    expected_output=f"""一份调研结果，请按以下格式输出：    
    【调研员】：[你的角色名]
    【核心发现】：[你的核心发现]
    【关键数据】：[重要的数据点]""",    # 明确的输出要求
    agent=marker2,  # 指定这个任务由诗人 Agent 完成
)

task_mark_ans3 = Task(
    description="对大城市销量很好进行调研",  # 清晰的指令
    expected_output=f"""一份调研结果，请按以下格式输出：    
    【调研员】：[你的角色名]
    【核心发现】：[你的核心发现]
    【关键数据】：[重要的数据点]""",    # 明确的输出要求
    agent=marker3,  # 指定这个任务由诗人 Agent 完成
)


#crew

#市场
marker_crew = Crew(
    agents=[marker2, marker3,marker1],          # 所有参与的 Agent
    tasks=[task_mark_ans1, task_mark_ans2,task_mark_ans3], # 所有需要完成的任务
    verbose=True,                   # 开启团队协作的详细日志
    process="sequential"            # 设定流程：异步
)
result1 = marker_crew.kickoff()
# ===== 显式提取并拼接所有调研任务的输出 =====
# 通过 marker_crew.tasks 获取每个任务的独立输出
task1_output = marker_crew.tasks[0].output.raw if marker_crew.tasks[0].output else "无数据"
task2_output = marker_crew.tasks[1].output.raw if marker_crew.tasks[1].output else "无数据"
task3_output = marker_crew.tasks[2].output.raw if marker_crew.tasks[2].output else "无数据"

# 手动组合成一份完整的调研结果文本
research_text = f"""
===== 调研结果1（小城市） =====
{task1_output}

===== 调研结果2（中等城市） =====
{task2_output}

===== 调研结果3（大城市） =====
{task3_output}
"""
print("调研结果")
print(research_text)
#报告
#报告

task_post_res1 = Task(
    description=f"""
    请基于以下所有调研结果，撰写一份完整的市场总结报告。
    你的报告需要体现你犀利的风格，注重建设性意见。

    ===== 全部调研成果 =====
    {research_text}
    ===== ========== =====
    """,  # 清晰的指令
    expected_output=f"""一份报告，请按以下格式输出：    
    【报告员】：[你的角色名]
    【报告内容】：[报告结果]""",    # 明确的输出要求
    agent=post1,  # 指定这个任务由诗人 Agent 完成
)

task_post_res2 = Task(
    description=f"""
    请基于以下所有调研结果，撰写一份完整的市场总结报告。
    你的报告需要体现你温和的风格，注重建设性意见。

    ===== 全部调研成果 =====
    {research_text}
    ===== ========== =====
    """,  # 清晰的指令
    expected_output=f"""一份报告，请按以下格式输出：    
    【报告员】：[你的角色名]
    【报告内容】：[报告结果]""",    # 明确的输出要求
    agent=post2,  # 指定这个任务由诗人 Agent 完成
)

post_crew = Crew(
    agents=[post1, post2],  # 两个报告员
    tasks=[task_post_res1 , task_post_res2],  # 两个任务顺序执行
    verbose=True,
    process="sequential"  # 顺序执行
)
result2 = post_crew.kickoff()
# ===== 显式提取并拼接所有调研任务的输出 =====
# 通过 marker_crew.tasks 获取每个任务的独立输出
task4_output = post_crew.tasks[0].output.raw if post_crew.tasks[0].output else "无数据"
task5_output = post_crew.tasks[1].output.raw if post_crew.tasks[1].output else "无数据"
# 手动组合成一份完整的调研结果文本
report_text = f"""
===== 报告结果1（小城市） =====
{task4_output}

===== 报告结果2（中等城市） =====
{task5_output}
"""
print("报告内容")
print(report_text)

# 3. 写入调研结果文件
with open("调研结果.txt", "w", encoding="utf-8") as f:
    f.write("="*50 + "\n")
    f.write("可比克薯片市场调研原始结果\n")
    f.write("="*50 + "\n\n")
    f.write(research_text)

# 4. 写入最终报告文件
with open("市场报告.txt", "w", encoding="utf-8") as f:
    f.write("="*60 + "\n")
    f.write("可比克薯片市场调研最终报告\n")
    f.write("="*60 + "\n\n")
    f.write(report_text)

print("\n📁 文件已保存：")
print("   - 调研结果.txt")
print("   - 市场报告.txt")
from crewai import Task, Agent


def create_debate_task(agent: Agent, topic: str, history: list, side: str) -> Task:
    """生成一轮辩论任务"""
    history_text = "\n".join(history) if history else "（这是第一轮，暂无历史发言）"
    description = f"""
    议题：{topic}

    之前的发言记录：
    {history_text}

    请作为{agent.role}，发表你的观点。
    要求：
    1. 观点鲜明，逻辑清晰
    2. 如果已有历史发言，请针对对方的观点进行回应
    3. 为你的立场提供有力论证
    """
    return Task(
        description=description,
        expected_output="一段结构清晰、论据充分的辩论发言。",
        agent=agent
    )


def create_judge_task(judge_agent: Agent, topic: str, full_history: list) -> Task:
    """生成裁判任务"""
    history_text = "\n".join(full_history)
    description = f"""
    议题：{topic}

    以下是整场辩论的全部发言记录：
    {history_text}

    请作为裁判，给出你的最终裁决。你的裁决应包括：
    1. 对正反双方整体表现的评价
    2. 指出双方论点的优点和不足
    3. 给出明确的胜负判断
    4. 总结这场辩论的价值
    """
    return Task(
        description=description,
        expected_output="一份结构完整、有洞察力的裁决书。",
        agent=judge_agent
    )
# src/crew.py
from crewai import Crew
from .agents import create_debater, create_judge
from .tasks import create_debate_task, create_judge_task


def run_debate_stream(topic: str, pro_personas: list, con_personas: list):
    """
    流式执行辩论，每轮结束后 yield 结果
    """
    rounds = len(pro_personas)
    judge = create_judge()
    history = []

    for i in range(rounds):
        # 1. 先发送"思考中"状态
        yield {
            "type": "thinking",
            "round": i + 1,
            "total_rounds": rounds,
            "side": "pro",
            "persona": pro_personas[i],
            "history": history.copy()
        }

        # 2. 创建并执行正方辩手
        pro_agent = create_debater("pro", i + 1, pro_personas[i])
        pro_task = create_debate_task(pro_agent, topic, history, "pro")
        pro_crew = Crew(agents=[pro_agent], tasks=[pro_task], verbose=False)  # 关闭verbose减少日志
        pro_result = pro_crew.kickoff()
        pro_text = pro_result.raw if hasattr(pro_result, 'raw') else str(pro_result)

        # 3. 发送"反方思考中"状态
        yield {
            "type": "thinking",
            "round": i + 1,
            "total_rounds": rounds,
            "side": "con",
            "persona": con_personas[i],
            "history": history.copy()
        }

        # 4. 创建并执行反方辩手
        con_agent = create_debater("con", i + 1, con_personas[i])
        con_task = create_debate_task(con_agent, topic, history, "con")
        con_crew = Crew(agents=[con_agent], tasks=[con_task], verbose=False)
        con_result = con_crew.kickoff()
        con_text = con_result.raw if hasattr(con_result, 'raw') else str(con_result)

        # 5. 更新历史
        history.append(f"【正方{i + 1}辩】{pro_text}")
        history.append(f"【反方{i + 1}辩】{con_text}")

        # 6. 发送本轮完整结果
        yield {
            "type": "round_complete",
            "round": i + 1,
            "total_rounds": rounds,
            "pro_text": pro_text,
            "con_text": con_text,
            "history": history.copy()
        }

    # 7. 所有轮次结束后，进行裁决
    yield {
        "type": "judge_thinking",
        "history": history.copy()
    }

    judge_task = create_judge_task(judge, topic, history)
    judge_crew = Crew(agents=[judge], tasks=[judge_task], verbose=False)
    verdict_result = judge_crew.kickoff()
    verdict_text = verdict_result.raw if hasattr(verdict_result, 'raw') else str(verdict_result)

    yield {
        "type": "final",
        "verdict": verdict_text,
        "history": history.copy(),
        "topic": topic,
        "rounds": rounds
    }
import json
from src.crew import run_debate
from datetime import datetime


def main():
    print("\n" + "=" * 50)
    print("🎯 多智能体辩论系统")
    print("=" * 50)

    topic = input("\n📌 请输入辩论议题：")
    rounds = int(input("请输入辩论轮数（通常为4轮）: ") or "4")

    print("\n🤖 请设定正方各辩手人设（每行一个）:")
    pro_personas = []
    for i in range(1, rounds + 1):
        persona = input(f"  正方{i}辩（如：激进的技术乐观派）: ") or f"默认正方{i}辩"
        pro_personas.append(persona)

    print("\n🤖 请设定反方各辩手人设:")
    con_personas = []
    for i in range(1, rounds + 1):
        persona = input(f"  反方{i}辩（如：保守的伦理学家）: ") or f"默认反方{i}辩"
        con_personas.append(persona)

    print(f"\n🚀 开始辩论：{topic}")
    print(f"   轮数：{rounds}轮")
    print(f"   正方人设：{pro_personas}")
    print(f"   反方人设：{con_personas}")

    result = run_debate(topic, pro_personas, con_personas)

    # 保存结果
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/debate_result_{timestamp}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 辩论结束，结果已保存至 {filename}")
    print("\n📜 裁决结果：")
    print(result["verdict"])


if __name__ == "__main__":
    main()
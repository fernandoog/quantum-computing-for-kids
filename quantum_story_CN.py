#!/usr/bin/env python3
"""
🌟 神奇量子比特的冒险 🌟

关于量子计算的儿童互动故事
"""

import time
import random
import subprocess
import sys
from pathlib import Path

def print_slow(text, delay=0.03):
    """缓慢打印文本以创造讲故事的效果"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_centered(text, width=60):
    """在屏幕上居中显示文本"""
    print(f"{text:^{width}}")

def print_header():
    """打印故事标题"""
    print("\n" + "="*60)
    print_centered("🌟 神奇量子比特的冒险 🌟")
    print_centered("进入量子计算世界的旅程")
    print("="*60 + "\n")

def chapter_1_qubits():
    """第1章：什么是量子比特？"""
    print_header()
    print_centered("📖 第1章：神奇的发现 📖")
    print()
    
    print_slow("从前，在一个非常特殊的实验室里...")
    print_slow("科学家们发现了一些令人难以置信的东西：")
    print_slow("量子比特！🎉")
    print()
    
    print_slow("你知道什么是量子比特吗？🤔")
    print_slow("想象你有一枚神奇的硬币...")
    print_slow("普通硬币只能是正面（0）或反面（1）")
    print_slow("但是神奇的硬币可以同时处于两种状态！✨")
    print()
    
    print_centered("🎭 演示：神奇硬币 🎭")
    print()
    
    # 模拟量子硬币
    for i in range(3):
        print_slow(f"抛掷神奇硬币 #{i+1}...")
        time.sleep(1)
        result = random.choice(["正面（0）", "反面（1）", "同时处于两种状态！✨"])
        print_slow(f"结果：{result}")
        print()
    
    print_slow("这就是量子叠加态！")
    print_slow("量子比特可以同时处于多种状态")
    print()

def chapter_2_superposition():
    """第2章：量子叠加态"""
    print_header()
    print_centered("📖 第2章：薛定谔的猫 📖")
    print()
    
    print_slow("现在让我们认识著名的薛定谔的猫... 🐱")
    print_slow("想象你有一只猫在一个神奇的盒子里")
    print_slow("盒子里有一个可以激活毒药的装置")
    print_slow("但是在你打开盒子之前，猫是...")
    print_slow("同时活着和死去的！😱")
    print()
    
    print_centered("🔬 实验：量子猫 🔬")
    print()
    
    print_slow("让我们用cuQuantum模拟这个实验...")
    print_slow("我们将创建一个代表猫的量子比特")
    print()
    
    # 模拟猫的实验
    print_slow("打开盒子前猫的状态：")
    print_slow("🐱 = 50% 活着 + 50% 死去")
    print()
    
    print_slow("打开盒子...")
    time.sleep(2)
    
    result = random.choice(["🐱 猫还活着！", "💀 猫已经死去"])
    print_slow(f"结果：{result}")
    print()
    
    print_slow("测量使叠加态坍缩了！")
    print_slow("猫现在要么活着要么死去")
    print()

def chapter_3_entanglement():
    """第3章：量子纠缠"""
    print_header()
    print_centered("📖 第3章：量子心灵感应 📖")
    print()
    
    print_slow("现在是最神奇的部分... 🧙‍♂️")
    print_slow("量子纠缠！")
    print_slow("想象你有两个双胞胎量子比特...")
    print_slow("无论它们相距多远，它们都神奇地连接着")
    print_slow("如果一个改变，另一个会瞬间改变")
    print_slow("就像量子心灵感应！✨")
    print()
    
    print_centered("🔗 演示：纠缠的量子比特 🔗")
    print()
    
    print_slow("创建两个纠缠的量子比特...")
    time.sleep(1)
    print_slow("量子比特A：🟢")
    print_slow("量子比特B：🔴")
    print()
    
    print_slow("量子比特是纠缠的...")
    print_slow("如果A变成蓝色，B会瞬间变成蓝色")
    print()
    
    # 模拟纠缠
    for i in range(3):
        color = random.choice(["🟢", "🔴", "🔵", "🟡"])
        print_slow(f"量子比特A变成：{color}")
        print_slow(f"量子比特B变成：{color}（瞬间！）")
        print()

def chapter_4_quantum_computing():
    """第4章：实用量子计算"""
    print_header()
    print_centered("📖 第4章：量子超级计算机 📖")
    print()
    
    print_slow("现在你理解了基本概念...")
    print_slow("让我们看看它们如何在实际中工作！🚀")
    print_slow("我们将使用cuQuantum进行真实实验")
    print()
    
    print_centered("🧪 使用CUQUANTUM的实验 🧪")
    print()
    
    print_slow("1. GHZ态 - 一种特殊的量子态")
    print_slow("2. 量子傅里叶变换 - 神奇的数学")
    print_slow("3. QAOA - 量子优化算法")
    print()
    
    print_slow("你想看到其中一个实验在行动吗？")
    print_slow("（我们将使用nv-quantum-benchmarks）")
    print()

def run_quantum_experiment():
    """运行真实的量子实验"""
    print_centered("🔬 运行真实实验 🔬")
    print()
    
    print_slow("让我们创建一个4量子比特的GHZ态...")
    print_slow("这是一个非常特殊的量子态！")
    print()
    
    try:
        # 运行GHZ基准测试
        command = "nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark ghz --nqubits 4 --verbose"
        print_slow(f"命令：{command}")
        print()
        
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print_slow("✅ 实验成功！")
            print_slow("GHZ态被正确创建")
            print()
            
            # 提取相关信息
            output_lines = result.stdout.split('\n')
            for line in output_lines:
                if 'elapsed time:' in line:
                    print_slow(f"⏱️  执行时间：{line.split('elapsed time:')[1].strip()}")
                elif 'GPU device name:' in line:
                    print_slow(f"🎮 使用的GPU：{line.split('GPU device name:')[1].strip()}")
                elif 'CPU' in line and 'Averaged elapsed time:' in line:
                    print_slow(f"💻 使用的CPU：{line.split('Averaged elapsed time:')[1].strip()}")
        else:
            print_slow("❌ 实验没有成功，但这没关系！")
            print_slow("有时量子实验是不可预测的")
            
    except Exception as e:
        print_slow("❌ 无法运行实验")
        print_slow("但你已经学到了重要的概念！")

def chapter_5_real_world():
    """第5章：现实世界的应用"""
    print_header()
    print_centered("📖 第5章：现实世界的超能力 📖")
    print()
    
    print_slow("现在你理解了量子计算...")
    print_slow("让我们看看它将如何改变世界！🌍")
    print()
    
    applications = [
        ("💊 医学", "在几秒钟内发现新药物"),
        ("🌱 农业", "创造抗气候变化的作物"),
        ("🚗 交通", "瞬间找到最佳路线"),
        ("🔐 安全", "创建无法破解的代码"),
        ("🌍 气候", "完美准确地预测天气"),
        ("🚀 太空", "更快地导航宇宙")
    ]
    
    for app, description in applications:
        print_slow(f"{app}：{description}")
        time.sleep(0.5)
    
    print()
    print_slow("量子计算将给我们超能力！")
    print_slow("而你已经理解了它是如何工作的")
    print()

def chapter_6_quiz():
    """第6章：有趣的测验"""
    print_header()
    print_centered("📖 第6章：你学到了多少？📖")
    print()
    
    print_slow("是时候测试你的知识了！")
    print_slow("回答这些关于量子计算的问题")
    print()
    
    questions = [
        {
            "question": "什么是量子比特？",
            "options": [
                "A) 普通的计算机比特",
                "B) 可以同时处于多种状态的神奇比特",
                "C) 一种机器人",
                "D) 一个视频游戏"
            ],
            "correct": "B"
        },
        {
            "question": "什么是量子叠加态？",
            "options": [
                "A) 当某物在一个地方时",
                "B) 当某物可以同时存在于多个地方时",
                "C) 当某物消失时",
                "D) 当某物快速移动时"
            ],
            "correct": "B"
        },
        {
            "question": "什么是量子纠缠？",
            "options": [
                "A) 当两个事物分离时",
                "B) 当两个量子比特神奇地连接时",
                "C) 当某物破裂时",
                "D) 当某物开启时"
            ],
            "correct": "B"
        }
    ]
    
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        print_slow(f"问题 {i}：{q['question']}")
        print()
        
        for option in q['options']:
            print_slow(option)
        
        print()
        answer = input("你的答案（A、B、C或D）：").upper().strip()
        
        if answer == q['correct']:
            print_slow("✅ 正确！你是个量子天才！")
            score += 1
        else:
            print_slow(f"❌ 不正确。正确答案是 {q['correct']}")
        
        print()
        time.sleep(1)
    
    print_centered("🎯 最终结果 🎯")
    print()
    print_slow(f"得分：{score}/{total}")
    
    if score == total:
        print_slow("🏆 完美！你是量子计算的大师！")
    elif score >= total * 0.7:
        print_slow("🥇 优秀！你很好地理解了概念")
    elif score >= total * 0.5:
        print_slow("🥈 很好！你有良好的基础")
    else:
        print_slow("🥉 好！继续学习，你做得很好")
    
    print()

def main():
    """主要故事函数"""
    print_header()
    
    print_slow("欢迎来到宇宙中最神奇的冒险！")
    print_slow("让我们探索量子计算的世界")
    print_slow("在这里正常规则不适用...")
    print_slow("而魔法是真实的！✨")
    print()
    
    input("按回车键开始冒险...")
    
    # 故事章节
    chapter_1_qubits()
    input("按回车键继续...")
    
    chapter_2_superposition()
    input("按回车键继续...")
    
    chapter_3_entanglement()
    input("按回车键继续...")
    
    chapter_4_quantum_computing()
    
    # 询问是否想看实验
    response = input("你想看一个真实实验吗？（是/否）：").lower().strip()
    if response in ['是', 'y', 'yes', 's', 'si', 'sí']:
        run_quantum_experiment()
    
    input("按回车键继续...")
    
    chapter_5_real_world()
    input("按回车键继续...")
    
    chapter_6_quiz()
    
    # 结尾
    print_header()
    print_centered("🎉 恭喜！🎉")
    print()
    print_slow("你已经完成了到量子世界的旅程！")
    print_slow("现在你理解了以下基础知识：")
    print_slow("• 量子比特和叠加态")
    print_slow("• 量子纠缠")
    print_slow("• 现实世界的应用")
    print()
    print_slow("你是一个正在训练的量子科学家！")
    print_slow("量子计算的未来掌握在你手中")
    print()
    print_centered("🚀 愿量子力与你同在！🚀")
    print()

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
🌟 Quantum Computing for Kids - Multilingual Version 🌟

Ejecuta el proyecto educativo en múltiples idiomas
Runs the educational project in multiple languages
以多种语言运行教育项目
"""

import os
import sys
import subprocess
import time

def print_slow(text, delay=0.03):
    """Imprime texto lentamente / Prints text slowly / 缓慢打印文本"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_centered(text, width=60):
    """Centra el texto / Centers text / 居中显示文本"""
    print(f"{text:^{width}}")

def print_header():
    """Imprime encabezado principal / Prints main header / 打印主标题"""
    print("\n" + "="*60)
    print_centered("🌟 QUANTUM COMPUTING FOR KIDS 🌟")
    print_centered("COMPUTACIÓN CUÁNTICA PARA NIÑOS")
    print_centered("儿童量子计算")
    print_centered("¡Aprende el futuro de la computación!")
    print_centered("Learn the future of computing!")
    print_centered("学习计算的未来！")
    print("="*60 + "\n")

def show_language_menu():
    """Muestra el menú de idiomas / Shows language menu / 显示语言菜单"""
    print_slow("🌍 Choose your language / Elige tu idioma / 选择你的语言:")
    print()
    
    languages = [
        ("🇪🇸 Español", "Spanish", "西班牙语"),
        ("🇺🇸 English", "English", "英语"),
        ("🇨🇳 中文", "Chinese", "中文")
    ]
    
    for i, (name, name_en, name_cn) in enumerate(languages, 1):
        print_slow(f"{i}. {name} / {name_en} / {name_cn}")
    
    print()

def get_language_choice():
    """Obtiene la elección de idioma / Gets language choice / 获取语言选择"""
    while True:
        try:
            choice = int(input("Your choice / Tu elección / 你的选择 (1-3): "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print_slow("❌ Invalid choice. Please choose 1, 2, or 3.")
                print_slow("❌ Opción inválida. Por favor elige 1, 2 o 3.")
                print_slow("❌ 无效选择。请选择1、2或3。")
        except ValueError:
            print_slow("❌ Please enter a number / Por favor ingresa un número / 请输入一个数字")

def show_activities_menu(language):
    """Muestra el menú de actividades en el idioma seleccionado"""
    if language == 1:  # Spanish
        activities = [
            ("📖 Cuento Interactivo", "La Aventura de los Qubits Mágicos"),
            ("🎮 Juegos Cuánticos", "Aprende jugando"),
            ("🧪 Experimentos Reales", "Usa cuQuantum para experimentar"),
            ("🎨 Páginas para Colorear", "Conceptos cuánticos para colorear"),
            ("📝 Quiz Cuántico", "Pon a prueba tu conocimiento"),
            ("🚀 Todo Junto", "Experiencia completa")
        ]
        print_slow("¿Qué quieres hacer hoy?")
    elif language == 2:  # English
        activities = [
            ("📖 Interactive Story", "The Adventure of the Magical Qubits"),
            ("🎮 Quantum Games", "Learn while playing"),
            ("🧪 Real Experiments", "Use cuQuantum to experiment"),
            ("🎨 Coloring Pages", "Quantum concepts to color"),
            ("📝 Quantum Quiz", "Test your knowledge"),
            ("🚀 Everything Together", "Complete experience")
        ]
        print_slow("What would you like to do today?")
    else:  # Chinese
        activities = [
            ("📖 互动故事", "神奇量子比特的冒险"),
            ("🎮 量子游戏", "边玩边学"),
            ("🧪 真实实验", "使用cuQuantum进行实验"),
            ("🎨 着色页面", "量子概念着色"),
            ("📝 量子测验", "测试你的知识"),
            ("🚀 全部一起", "完整体验")
        ]
        print_slow("你今天想做什么？")
    
    print()
    
    for i, (name, description) in enumerate(activities, 1):
        print_slow(f"{i}. {name}")
        print_slow(f"   {description}")
        print()
    
    if language == 1:
        print_slow("0. Salir")
    elif language == 2:
        print_slow("0. Exit")
    else:
        print_slow("0. 退出")
    print()
    
    return activities

def run_story(language):
    """Ejecuta el cuento en el idioma seleccionado"""
    if language == 1:
        print_slow("📖 Iniciando el cuento interactivo...")
        script = "quantum_story.py"
    elif language == 2:
        print_slow("📖 Starting the interactive story...")
        script = "quantum_story_EN.py"
    else:
        print_slow("📖 启动互动故事...")
        script = "quantum_story_CN.py"
    
    print()
    
    try:
        subprocess.run([sys.executable, script])
    except Exception as e:
        if language == 1:
            print_slow("❌ Error al ejecutar el cuento")
        elif language == 2:
            print_slow("❌ Error running the story")
        else:
            print_slow("❌ 运行故事时出错")

def run_games(language):
    """Ejecuta los juegos en el idioma seleccionado"""
    if language == 1:
        print_slow("🎮 Iniciando los juegos cuánticos...")
    elif language == 2:
        print_slow("🎮 Starting the quantum games...")
    else:
        print_slow("🎮 启动量子游戏...")
    
    print()
    
    try:
        subprocess.run([sys.executable, "quantum_games.py"])
    except Exception as e:
        if language == 1:
            print_slow("❌ Error al ejecutar los juegos")
        elif language == 2:
            print_slow("❌ Error running the games")
        else:
            print_slow("❌ 运行游戏时出错")

def run_experiments(language):
    """Ejecuta los experimentos en el idioma seleccionado"""
    if language == 1:
        print_slow("🧪 Iniciando los experimentos cuánticos...")
    elif language == 2:
        print_slow("🧪 Starting the quantum experiments...")
    else:
        print_slow("🧪 启动量子实验...")
    
    print()
    
    try:
        subprocess.run([sys.executable, "quantum_experiments.py"])
    except Exception as e:
        if language == 1:
            print_slow("❌ Error al ejecutar los experimentos")
        elif language == 2:
            print_slow("❌ Error running the experiments")
        else:
            print_slow("❌ 运行实验时出错")

def show_coloring_pages(language):
    """Muestra páginas para colorear en el idioma seleccionado"""
    print_header()
    
    if language == 1:
        print_centered("🎨 PÁGINAS PARA COLOREAR 🎨")
        print_slow("¡Aquí tienes conceptos cuánticos para colorear!")
        concepts = [
            ("🪙 Qubit", "Un bit mágico que puede estar en múltiples estados"),
            ("🐱 Gato de Schrödinger", "Vivo y muerto al mismo tiempo"),
            ("🔗 Entrelazamiento", "Qubits conectados mágicamente"),
            ("✨ Superposición", "Múltiples estados simultáneos"),
            ("🚀 Computadora Cuántica", "La máquina del futuro"),
            ("🧙‍♂️ Científico Cuántico", "¡Tú en el futuro!")
        ]
        print_slow("💡 Consejo: Usa muchos colores para representar la magia cuántica!")
    elif language == 2:
        print_centered("🎨 COLORING PAGES 🎨")
        print_slow("Here are quantum concepts to color!")
        concepts = [
            ("🪙 Qubit", "A magical bit that can be in multiple states"),
            ("🐱 Schrödinger's Cat", "Alive and dead at the same time"),
            ("🔗 Entanglement", "Magically connected qubits"),
            ("✨ Superposition", "Multiple simultaneous states"),
            ("🚀 Quantum Computer", "The machine of the future"),
            ("🧙‍♂️ Quantum Scientist", "You in the future!")
        ]
        print_slow("💡 Tip: Use many colors to represent quantum magic!")
    else:
        print_centered("🎨 着色页面 🎨")
        print_slow("这里有量子概念可以着色！")
        concepts = [
            ("🪙 量子比特", "可以同时处于多种状态的神奇比特"),
            ("🐱 薛定谔的猫", "同时活着和死去"),
            ("🔗 量子纠缠", "神奇连接的量子比特"),
            ("✨ 量子叠加态", "多种同时状态"),
            ("🚀 量子计算机", "未来的机器"),
            ("🧙‍♂️ 量子科学家", "未来的你！")
        ]
        print_slow("💡 提示：使用多种颜色来表现量子魔法！")
    
    print()
    
    for concept, description in concepts:
        print_slow(f"{concept}: {description}")
        if language == 1:
            print_slow("   [Imagina y dibuja este concepto]")
        elif language == 2:
            print_slow("   [Imagine and draw this concept]")
        else:
            print_slow("   [想象并画出这个概念]")
        print()

def run_quiz(language):
    """Ejecuta el quiz en el idioma seleccionado"""
    if language == 1:
        print_slow("📝 Iniciando el quiz cuántico...")
        questions = [
            {
                "question": "¿Qué es un qubit?",
                "options": [
                    "A) Un bit normal de computadora",
                    "B) Un bit mágico que puede estar en múltiples estados",
                    "C) Un tipo de robot",
                    "D) Un juego de video"
                ],
                "correct": "B",
                "explanation": "¡Correcto! Un qubit es un bit cuántico que puede estar en superposición."
            },
            {
                "question": "¿Qué es la superposición cuántica?",
                "options": [
                    "A) Cuando algo está en un solo lugar",
                    "B) Cuando algo puede estar en múltiples lugares al mismo tiempo",
                    "C) Cuando algo desaparece",
                    "D) Cuando algo se mueve rápido"
                ],
                "correct": "B",
                "explanation": "¡Excelente! La superposición permite estar en múltiples estados simultáneamente."
            }
        ]
        print_slow("¡Es hora de poner a prueba tu conocimiento!")
        print_slow("Responde estas preguntas sobre computación cuántica:")
    elif language == 2:
        print_slow("📝 Starting the quantum quiz...")
        questions = [
            {
                "question": "What is a qubit?",
                "options": [
                    "A) A normal computer bit",
                    "B) A magical bit that can be in multiple states",
                    "C) A type of robot",
                    "D) A video game"
                ],
                "correct": "B",
                "explanation": "Correct! A qubit is a quantum bit that can be in superposition."
            },
            {
                "question": "What is quantum superposition?",
                "options": [
                    "A) When something is in one place",
                    "B) When something can be in multiple places at the same time",
                    "C) When something disappears",
                    "D) When something moves fast"
                ],
                "correct": "B",
                "explanation": "Excellent! Superposition allows being in multiple states simultaneously."
            }
        ]
        print_slow("It's time to test your knowledge!")
        print_slow("Answer these questions about quantum computing:")
    else:
        print_slow("📝 启动量子测验...")
        questions = [
            {
                "question": "什么是量子比特？",
                "options": [
                    "A) 普通的计算机比特",
                    "B) 可以同时处于多种状态的神奇比特",
                    "C) 一种机器人",
                    "D) 一个视频游戏"
                ],
                "correct": "B",
                "explanation": "正确！量子比特是可以处于叠加态的量子比特。"
            },
            {
                "question": "什么是量子叠加态？",
                "options": [
                    "A) 当某物在一个地方时",
                    "B) 当某物可以同时存在于多个地方时",
                    "C) 当某物消失时",
                    "D) 当某物快速移动时"
                ],
                "correct": "B",
                "explanation": "优秀！叠加态允许同时处于多种状态。"
            }
        ]
        print_slow("是时候测试你的知识了！")
        print_slow("回答这些关于量子计算的问题：")
    
    print()
    
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        if language == 1:
            print_slow(f"Pregunta {i}: {q['question']}")
        elif language == 2:
            print_slow(f"Question {i}: {q['question']}")
        else:
            print_slow(f"问题 {i}：{q['question']}")
        print()
        
        for option in q['options']:
            print_slow(option)
        
        print()
        if language == 1:
            answer = input("Tu respuesta (A, B, C o D): ").upper().strip()
        elif language == 2:
            answer = input("Your answer (A, B, C or D): ").upper().strip()
        else:
            answer = input("你的答案（A、B、C或D）：").upper().strip()
        
        if answer == q['correct']:
            if language == 1:
                print_slow("✅ ¡Correcto!")
            elif language == 2:
                print_slow("✅ Correct!")
            else:
                print_slow("✅ 正确！")
            score += 1
        else:
            if language == 1:
                print_slow(f"❌ Incorrecto. La respuesta correcta es {q['correct']}")
            elif language == 2:
                print_slow(f"❌ Incorrect. The correct answer is {q['correct']}")
            else:
                print_slow(f"❌ 不正确。正确答案是 {q['correct']}")
        
        print_slow(f"💡 {q['explanation']}")
        print()
        time.sleep(1)
    
    print_centered("🎯 RESULTADOS FINALES / FINAL RESULTS / 最终结果 🎯")
    print()
    
    if language == 1:
        print_slow(f"Puntuación: {score}/{total}")
        if score == total:
            print_slow("🏆 ¡PERFECTO! Eres un maestro de la computación cuántica!")
        elif score >= total * 0.5:
            print_slow("🥇 ¡EXCELENTE! Entiendes muy bien los conceptos")
        else:
            print_slow("🥈 ¡MUY BIEN! Tienes una buena base")
    elif language == 2:
        print_slow(f"Score: {score}/{total}")
        if score == total:
            print_slow("🏆 PERFECT! You're a master of quantum computing!")
        elif score >= total * 0.5:
            print_slow("🥇 EXCELLENT! You understand the concepts very well")
        else:
            print_slow("🥈 VERY GOOD! You have a good foundation")
    else:
        print_slow(f"得分：{score}/{total}")
        if score == total:
            print_slow("🏆 完美！你是量子计算的大师！")
        elif score >= total * 0.5:
            print_slow("🥇 优秀！你很好地理解了概念")
        else:
            print_slow("🥈 很好！你有良好的基础")
    
    print()

def run_complete_experience(language):
    """Ejecuta la experiencia completa en el idioma seleccionado"""
    if language == 1:
        print_slow("🚀 Iniciando experiencia completa de computación cuántica...")
        print_slow("¡Vamos a hacer todo paso a paso!")
        print_slow("1. Primero el cuento para entender los conceptos")
        print_slow("2. Luego los juegos para practicar")
        print_slow("3. Después los experimentos reales")
        print_slow("4. Finalmente el quiz para verificar")
    elif language == 2:
        print_slow("🚀 Starting complete quantum computing experience...")
        print_slow("Let's do everything step by step!")
        print_slow("1. First the story to understand the concepts")
        print_slow("2. Then the games to practice")
        print_slow("3. After that the real experiments")
        print_slow("4. Finally the quiz to verify")
    else:
        print_slow("🚀 启动完整的量子计算体验...")
        print_slow("让我们一步一步地做所有事情！")
        print_slow("1. 首先是故事，理解概念")
        print_slow("2. 然后是游戏，练习")
        print_slow("3. 接着是真实实验")
        print_slow("4. 最后是测验，验证")
    
    print()
    
    if language == 1:
        input("Presiona ENTER para comenzar la experiencia completa...")
    elif language == 2:
        input("Press ENTER to begin the complete experience...")
    else:
        input("按回车键开始完整体验...")
    
    # Ejecutar en secuencia
    run_story(language)
    
    if language == 1:
        input("Presiona ENTER para continuar con los juegos...")
    elif language == 2:
        input("Press ENTER to continue with the games...")
    else:
        input("按回车键继续游戏...")
    
    run_games(language)
    
    if language == 1:
        input("Presiona ENTER para continuar con los experimentos...")
    elif language == 2:
        input("Press ENTER to continue with the experiments...")
    else:
        input("按回车键继续实验...")
    
    run_experiments(language)
    
    if language == 1:
        input("Presiona ENTER para continuar con el quiz...")
    elif language == 2:
        input("Press ENTER to continue with the quiz...")
    else:
        input("按回车键继续测验...")
    
    run_quiz(language)
    
    print_header()
    if language == 1:
        print_centered("🎉 ¡EXPERIENCIA COMPLETA FINALIZADA! 🎉")
        print_slow("¡Has completado todo el viaje de computación cuántica!")
        print_slow("Eres un científico cuántico completo")
    elif language == 2:
        print_centered("🎉 COMPLETE EXPERIENCE FINISHED! 🎉")
        print_slow("You've completed the entire quantum computing journey!")
        print_slow("You're a complete quantum scientist")
    else:
        print_centered("🎉 完整体验完成！🎉")
        print_slow("你已经完成了整个量子计算之旅！")
        print_slow("你是一个完整的量子科学家")
    
    print()

def main():
    """Función principal multilingüe"""
    print_header()
    
    # Seleccionar idioma
    show_language_menu()
    language = get_language_choice()
    
    if language == 1:
        print_slow("¡Bienvenido al mundo mágico de la computación cuántica!")
        print_slow("Aquí aprenderás conceptos increíbles...")
        print_slow("¡Mientras te diviertes y experimentas!")
    elif language == 2:
        print_slow("Welcome to the magical world of quantum computing!")
        print_slow("Here you'll learn incredible concepts...")
        print_slow("While having fun and experimenting!")
    else:
        print_slow("欢迎来到神奇的量子计算世界！")
        print_slow("在这里你将学习令人难以置信的概念...")
        print_slow("同时享受乐趣和实验！")
    
    print()
    
    # Verificar dependencias
    if language == 1:
        print_slow("🔍 Verificando dependencias...")
    elif language == 2:
        print_slow("🔍 Checking dependencies...")
    else:
        print_slow("🔍 检查依赖...")
    
    try:
        result = subprocess.run(
            "nv-quantum-benchmarks --help", 
            shell=True, 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0:
            if language == 1:
                print_slow("✅ ¡cuQuantum está funcionando!")
            elif language == 2:
                print_slow("✅ cuQuantum is working!")
            else:
                print_slow("✅ cuQuantum正在工作！")
            cuquantum_available = True
        else:
            if language == 1:
                print_slow("⚠️  cuQuantum no está disponible")
            elif language == 2:
                print_slow("⚠️  cuQuantum is not available")
            else:
                print_slow("⚠️  cuQuantum不可用")
            cuquantum_available = False
            
    except Exception as e:
        if language == 1:
            print_slow("⚠️  No se pudo verificar cuQuantum")
        elif language == 2:
            print_slow("⚠️  Could not verify cuQuantum")
        else:
            print_slow("⚠️  无法验证cuQuantum")
        cuquantum_available = False
    
    print()
    
    # Menú principal
    while True:
        activities = show_activities_menu(language)
        
        try:
            if language == 1:
                choice = input("Tu elección (0-6): ").strip()
            elif language == 2:
                choice = input("Your choice (0-6): ").strip()
            else:
                choice = input("你的选择（0-6）：").strip()
            
            choice = int(choice)
            
            if choice == 0:
                break
            elif choice == 1:
                run_story(language)
            elif choice == 2:
                run_games(language)
            elif choice == 3:
                if cuquantum_available:
                    run_experiments(language)
                else:
                    if language == 1:
                        print_slow("❌ Los experimentos requieren cuQuantum")
                        print_slow("Instala cuQuantum para usar esta función")
                    elif language == 2:
                        print_slow("❌ Experiments require cuQuantum")
                        print_slow("Install cuQuantum to use this function")
                    else:
                        print_slow("❌ 实验需要cuQuantum")
                        print_slow("安装cuQuantum以使用此功能")
            elif choice == 4:
                show_coloring_pages(language)
            elif choice == 5:
                run_quiz(language)
            elif choice == 6:
                run_complete_experience(language)
            else:
                if language == 1:
                    print_slow("❌ Opción inválida. Intenta de nuevo.")
                elif language == 2:
                    print_slow("❌ Invalid option. Try again.")
                else:
                    print_slow("❌ 无效选项。请重试。")
            
            if choice != 0:
                if language == 1:
                    input("\nPresiona ENTER para volver al menú principal...")
                elif language == 2:
                    input("\nPress ENTER to return to the main menu...")
                else:
                    input("\n按回车键返回主菜单...")
                print()
                
        except KeyboardInterrupt:
            if language == 1:
                print_slow("\n\n👋 ¡Hasta luego! ¡Que la fuerza cuántica te acompañe!")
            elif language == 2:
                print_slow("\n\n👋 Goodbye! May the quantum force be with you!")
            else:
                print_slow("\n\n👋 再见！愿量子力与你同在！")
            break
        except Exception as e:
            if language == 1:
                print_slow(f"❌ Error: {e}")
            elif language == 2:
                print_slow(f"❌ Error: {e}")
            else:
                print_slow(f"❌ 错误：{e}")
    
    # Final
    print_header()
    if language == 1:
        print_centered("🎉 ¡GRACIAS POR EXPLORAR LA COMPUTACIÓN CUÁNTICA! 🎉")
        print_slow("¡Has aprendido mucho sobre el futuro de la computación!")
        print_slow("Recuerda:")
        print_slow("• Los qubits son mágicos y pueden estar en superposición")
        print_slow("• El entrelazamiento conecta qubits instantáneamente")
        print_slow("• La medición cambia los estados cuánticos")
        print_slow("• ¡La computación cuántica cambiará el mundo!")
        print_centered("🚀 ¡QUE LA FUERZA CUÁNTICA TE ACOMPAÑE! 🚀")
    elif language == 2:
        print_centered("🎉 THANK YOU FOR EXPLORING QUANTUM COMPUTING! 🎉")
        print_slow("You've learned a lot about the future of computing!")
        print_slow("Remember:")
        print_slow("• Qubits are magical and can be in superposition")
        print_slow("• Entanglement connects qubits instantly")
        print_slow("• Measurement changes quantum states")
        print_slow("• Quantum computing will change the world!")
        print_centered("🚀 MAY THE QUANTUM FORCE BE WITH YOU! 🚀")
    else:
        print_centered("🎉 感谢你探索量子计算！🎉")
        print_slow("你已经学到了很多关于计算未来的知识！")
        print_slow("记住：")
        print_slow("• 量子比特是神奇的，可以处于叠加态")
        print_slow("• 量子纠缠瞬间连接量子比特")
        print_slow("• 测量改变量子态")
        print_slow("• 量子计算将改变世界！")
        print_centered("🚀 愿量子力与你同在！🚀")

if __name__ == "__main__":
    main()

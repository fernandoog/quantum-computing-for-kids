#!/usr/bin/env python3
"""
🌟 Computación Cuántica para Niños - Script Principal 🌟

Ejecuta todas las actividades educativas de computación cuántica
"""

import os
import sys
import subprocess
import time

def print_slow(text, delay=0.03):
    """Imprime texto lentamente"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_centered(text, width=60):
    """Centra el texto"""
    print(f"{text:^{width}}")

def print_header():
    """Imprime encabezado principal"""
    print("\n" + "="*60)
    print_centered("🌟 COMPUTACIÓN CUÁNTICA PARA NIÑOS 🌟")
    print_centered("¡Aprende el futuro de la computación!")
    print("="*60 + "\n")

def check_dependencies():
    """Verifica las dependencias necesarias"""
    print_slow("🔍 Verificando dependencias...")
    
    # Verificar Python
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print_slow("❌ Se requiere Python 3.8 o superior")
        return False
    
    print_slow(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Verificar cuQuantum
    try:
        result = subprocess.run(
            "nv-quantum-benchmarks --help", 
            shell=True, 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0:
            print_slow("✅ cuQuantum está disponible")
            return True
        else:
            print_slow("⚠️  cuQuantum no está disponible")
            print_slow("Algunas actividades no funcionarán")
            return False
            
    except Exception as e:
        print_slow("⚠️  No se pudo verificar cuQuantum")
        return False

def show_menu():
    """Muestra el menú principal"""
    print_slow("¿Qué quieres hacer hoy?")
    print()
    
    activities = [
        ("📖 Cuento Interactivo", "La Aventura de los Qubits Mágicos"),
        ("🎮 Juegos Cuánticos", "Aprende jugando"),
        ("🧪 Experimentos Reales", "Usa cuQuantum para experimentar"),
        ("🎨 Páginas para Colorear", "Conceptos cuánticos para colorear"),
        ("📝 Quiz Cuántico", "Pon a prueba tu conocimiento"),
        ("🚀 Todo Junto", "Experiencia completa")
    ]
    
    for i, (name, description) in enumerate(activities, 1):
        print_slow(f"{i}. {name}")
        print_slow(f"   {description}")
        print()
    
    print_slow("0. Salir")
    print()

def run_story():
    """Ejecuta el cuento interactivo"""
    print_slow("📖 Iniciando el cuento interactivo...")
    print()
    
    try:
        subprocess.run([sys.executable, "quantum_story.py"])
    except Exception as e:
        print_slow("❌ Error al ejecutar el cuento")
        print_slow("Asegúrate de que quantum_story.py esté en el mismo directorio")

def run_games():
    """Ejecuta los juegos cuánticos"""
    print_slow("🎮 Iniciando los juegos cuánticos...")
    print()
    
    try:
        subprocess.run([sys.executable, "quantum_games.py"])
    except Exception as e:
        print_slow("❌ Error al ejecutar los juegos")
        print_slow("Asegúrate de que quantum_games.py esté en el mismo directorio")

def run_experiments():
    """Ejecuta los experimentos cuánticos"""
    print_slow("🧪 Iniciando los experimentos cuánticos...")
    print()
    
    try:
        subprocess.run([sys.executable, "quantum_experiments.py"])
    except Exception as e:
        print_slow("❌ Error al ejecutar los experimentos")
        print_slow("Asegúrate de que quantum_experiments.py esté en el mismo directorio")

def show_coloring_pages():
    """Muestra páginas para colorear"""
    print_header()
    print_centered("🎨 PÁGINAS PARA COLOREAR 🎨")
    print()
    
    print_slow("¡Aquí tienes conceptos cuánticos para colorear!")
    print()
    
    concepts = [
        ("🪙 Qubit", "Un bit mágico que puede estar en múltiples estados"),
        ("🐱 Gato de Schrödinger", "Vivo y muerto al mismo tiempo"),
        ("🔗 Entrelazamiento", "Qubits conectados mágicamente"),
        ("✨ Superposición", "Múltiples estados simultáneos"),
        ("🚀 Computadora Cuántica", "La máquina del futuro"),
        ("🧙‍♂️ Científico Cuántico", "¡Tú en el futuro!")
    ]
    
    for concept, description in concepts:
        print_slow(f"{concept}: {description}")
        print_slow("   [Imagina y dibuja este concepto]")
        print()
    
    print_slow("💡 Consejo: Usa muchos colores para representar la magia cuántica!")
    print()

def run_quiz():
    """Ejecuta el quiz cuántico"""
    print_slow("📝 Iniciando el quiz cuántico...")
    print()
    
    print_slow("¡Es hora de poner a prueba tu conocimiento!")
    print_slow("Responde estas preguntas sobre computación cuántica:")
    print()
    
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
        },
        {
            "question": "¿Qué es el entrelazamiento cuántico?",
            "options": [
                "A) Cuando dos cosas están separadas",
                "B) Cuando dos qubits están conectados mágicamente",
                "C) Cuando algo se rompe",
                "D) Cuando algo se enciende"
            ],
            "correct": "B",
            "explanation": "¡Perfecto! El entrelazamiento conecta qubits instantáneamente."
        },
        {
            "question": "¿Por qué es importante la computación cuántica?",
            "options": [
                "A) Porque es más lenta que las computadoras normales",
                "B) Porque puede resolver problemas imposibles para computadoras normales",
                "C) Porque usa menos electricidad",
                "D) Porque es más barata"
            ],
            "correct": "B",
            "explanation": "¡Genial! La computación cuántica resuelve problemas imposibles para computadoras clásicas."
        },
        {
            "question": "¿Qué significa 'medir' en computación cuántica?",
            "options": [
                "A) Mirar algo con una lupa",
                "B) Hacer que un estado cuántico colapse a un valor específico",
                "C) Contar qubits",
                "D) Apagar la computadora"
            ],
            "correct": "B",
            "explanation": "¡Correcto! La medición hace que la superposición colapse a un estado específico."
        }
    ]
    
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        print_slow(f"Pregunta {i}: {q['question']}")
        print()
        
        for option in q['options']:
            print_slow(option)
        
        print()
        answer = input("Tu respuesta (A, B, C o D): ").upper().strip()
        
        if answer == q['correct']:
            print_slow("✅ ¡Correcto!")
            score += 1
        else:
            print_slow(f"❌ Incorrecto. La respuesta correcta es {q['correct']}")
        
        print_slow(f"💡 {q['explanation']}")
        print()
        time.sleep(1)
    
    print_centered("🎯 RESULTADOS FINALES 🎯")
    print()
    print_slow(f"Puntuación: {score}/{total}")
    
    if score == total:
        print_slow("🏆 ¡PERFECTO! Eres un maestro de la computación cuántica!")
    elif score >= total * 0.8:
        print_slow("🥇 ¡EXCELENTE! Entiendes muy bien los conceptos")
    elif score >= total * 0.6:
        print_slow("🥈 ¡MUY BIEN! Tienes una buena base")
    elif score >= total * 0.4:
        print_slow("🥉 ¡BIEN! Sigue aprendiendo")
    else:
        print_slow("💪 ¡NO TE RINDAS! La computación cuántica es complicada")
    
    print()

def run_complete_experience():
    """Ejecuta la experiencia completa"""
    print_slow("🚀 Iniciando experiencia completa de computación cuántica...")
    print()
    
    print_slow("¡Vamos a hacer todo paso a paso!")
    print_slow("1. Primero el cuento para entender los conceptos")
    print_slow("2. Luego los juegos para practicar")
    print_slow("3. Después los experimentos reales")
    print_slow("4. Finalmente el quiz para verificar")
    print()
    
    input("Presiona ENTER para comenzar la experiencia completa...")
    
    # Ejecutar en secuencia
    run_story()
    input("Presiona ENTER para continuar con los juegos...")
    
    run_games()
    input("Presiona ENTER para continuar con los experimentos...")
    
    run_experiments()
    input("Presiona ENTER para continuar con el quiz...")
    
    run_quiz()
    
    print_header()
    print_centered("🎉 ¡EXPERIENCIA COMPLETA FINALIZADA! 🎉")
    print()
    print_slow("¡Has completado todo el viaje de computación cuántica!")
    print_slow("Eres un científico cuántico completo")
    print()

def main():
    """Función principal"""
    print_header()
    
    print_slow("¡Bienvenido al mundo mágico de la computación cuántica!")
    print_slow("Aquí aprenderás conceptos increíbles...")
    print_slow("¡Mientras te diviertes y experimentas!")
    print()
    
    # Verificar dependencias
    cuquantum_available = check_dependencies()
    print()
    
    if not cuquantum_available:
        print_slow("⚠️  Nota: Algunas actividades requieren cuQuantum")
        print_slow("Pero puedes disfrutar del cuento y los juegos")
        print()
    
    while True:
        show_menu()
        
        try:
            choice = input("Tu elección (0-6): ").strip()
            
            if choice == "0":
                break
            elif choice == "1":
                run_story()
            elif choice == "2":
                run_games()
            elif choice == "3":
                if cuquantum_available:
                    run_experiments()
                else:
                    print_slow("❌ Los experimentos requieren cuQuantum")
                    print_slow("Instala cuQuantum para usar esta función")
            elif choice == "4":
                show_coloring_pages()
            elif choice == "5":
                run_quiz()
            elif choice == "6":
                run_complete_experience()
            else:
                print_slow("❌ Opción inválida. Intenta de nuevo.")
            
            if choice != "0":
                input("\nPresiona ENTER para volver al menú principal...")
                print()
                
        except KeyboardInterrupt:
            print_slow("\n\n👋 ¡Hasta luego! ¡Que la fuerza cuántica te acompañe!")
            break
        except Exception as e:
            print_slow(f"❌ Error: {e}")
    
    print_header()
    print_centered("🎉 ¡GRACIAS POR EXPLORAR LA COMPUTACIÓN CUÁNTICA! 🎉")
    print()
    print_slow("¡Has aprendido mucho sobre el futuro de la computación!")
    print_slow("Recuerda:")
    print_slow("• Los qubits son mágicos y pueden estar en superposición")
    print_slow("• El entrelazamiento conecta qubits instantáneamente")
    print_slow("• La medición cambia los estados cuánticos")
    print_slow("• ¡La computación cuántica cambiará el mundo!")
    print()
    print_centered("🚀 ¡QUE LA FUERZA CUÁNTICA TE ACOMPAÑE! 🚀")

if __name__ == "__main__":
    main()

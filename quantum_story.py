#!/usr/bin/env python3
"""
🌟 La Aventura de los Qubits Mágicos 🌟

Un cuento interactivo sobre computación cuántica para niños
"""

import time
import random
import subprocess
import sys
from pathlib import Path

def print_slow(text, delay=0.03):
    """Imprime texto lentamente para crear efecto de narración"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_centered(text, width=60):
    """Centra el texto en la pantalla"""
    print(f"{text:^{width}}")

def print_header():
    """Imprime el encabezado del cuento"""
    print("\n" + "="*60)
    print_centered("🌟 LA AVENTURA DE LOS QUBITS MÁGICOS 🌟")
    print_centered("Un viaje al mundo de la computación cuántica")
    print("="*60 + "\n")

def chapter_1_qubits():
    """Capítulo 1: ¿Qué son los qubits?"""
    print_header()
    print_centered("📖 CAPÍTULO 1: EL DESCUBRIMIENTO MÁGICO 📖")
    print()
    
    print_slow("Érase una vez, en un laboratorio muy especial...")
    print_slow("Los científicos habían descubierto algo increíble:")
    print_slow("¡Los QUBITS! 🎉")
    print()
    
    print_slow("¿Sabes qué son los qubits? 🤔")
    print_slow("Imagina que tienes una moneda mágica...")
    print_slow("Una moneda normal solo puede estar en cara (0) o cruz (1)")
    print_slow("¡Pero la moneda mágica puede estar en AMBOS estados al mismo tiempo! ✨")
    print()
    
    print_centered("🎭 DEMOSTRACIÓN: La Moneda Mágica 🎭")
    print()
    
    # Simular una moneda cuántica
    for i in range(3):
        print_slow(f"Lanzando la moneda mágica #{i+1}...")
        time.sleep(1)
        result = random.choice(["Cara (0)", "Cruz (1)", "AMBOS AL MISMO TIEMPO! ✨"])
        print_slow(f"Resultado: {result}")
        print()
    
    print_slow("¡Eso es la SUPERPOSICIÓN cuántica!")
    print_slow("Los qubits pueden estar en múltiples estados simultáneamente")
    print()

def chapter_2_superposition():
    """Capítulo 2: Superposición cuántica"""
    print_header()
    print_centered("📖 CAPÍTULO 2: EL GATO DE SCHRÖDINGER 📖")
    print()
    
    print_slow("Ahora vamos a conocer al famoso Gato de Schrödinger... 🐱")
    print_slow("Imagina que tienes un gato en una caja mágica")
    print_slow("Dentro de la caja hay un dispositivo que puede activar un veneno")
    print_slow("Pero hasta que abras la caja, el gato está...")
    print_slow("¡VIVO Y MUERTO AL MISMO TIEMPO! 😱")
    print()
    
    print_centered("🔬 EXPERIMENTO: El Gato Cuántico 🔬")
    print()
    
    print_slow("Vamos a simular este experimento con cuQuantum...")
    print_slow("Crearemos un qubit que representa al gato")
    print()
    
    # Simular el experimento del gato
    print_slow("Estado del gato antes de abrir la caja:")
    print_slow("🐱 = 50% VIVO + 50% MUERTO")
    print()
    
    print_slow("Abriendo la caja...")
    time.sleep(2)
    
    result = random.choice(["🐱 ¡El gato está VIVO!", "💀 El gato está MUERTO"])
    print_slow(f"Resultado: {result}")
    print()
    
    print_slow("¡La medición colapsó la superposición!")
    print_slow("El gato ahora está definitivamente vivo O muerto")
    print()

def chapter_3_entanglement():
    """Capítulo 3: Entrelazamiento cuántico"""
    print_header()
    print_centered("📖 CAPÍTULO 3: TELEPATÍA CUÁNTICA 📖")
    print()
    
    print_slow("Ahora viene la parte más mágica... 🧙‍♂️")
    print_slow("¡El ENTRENLAZAMIENTO CUÁNTICO!")
    print_slow("Imagina que tienes dos qubits gemelos...")
    print_slow("No importa qué tan lejos estén, están conectados mágicamente")
    print_slow("Si uno cambia, el otro cambia instantáneamente")
    print_slow("¡Es como telepatía cuántica! ✨")
    print()
    
    print_centered("🔗 DEMOSTRACIÓN: Qubits Entrelazados 🔗")
    print()
    
    print_slow("Creando dos qubits entrelazados...")
    time.sleep(1)
    print_slow("Qubit A: 🟢")
    print_slow("Qubit B: 🔴")
    print()
    
    print_slow("Los qubits están entrelazados...")
    print_slow("Si A se vuelve azul, B se vuelve azul instantáneamente")
    print()
    
    # Simular entrelazamiento
    for i in range(3):
        color = random.choice(["🟢", "🔴", "🔵", "🟡"])
        print_slow(f"Qubit A cambia a: {color}")
        print_slow(f"Qubit B cambia a: {color} (¡instantáneamente!)")
        print()

def chapter_4_quantum_computing():
    """Capítulo 4: Computación cuántica práctica"""
    print_header()
    print_centered("📖 CAPÍTULO 4: SUPERCOMPUTADORAS CUÁNTICAS 📖")
    print()
    
    print_slow("Ahora que entiendes los conceptos básicos...")
    print_slow("¡Vamos a ver cómo funcionan en la práctica! 🚀")
    print_slow("Usaremos cuQuantum para hacer experimentos reales")
    print()
    
    print_centered("🧪 EXPERIMENTOS CON CUQUANTUM 🧪")
    print()
    
    print_slow("1. GHZ State - Un estado cuántico especial")
    print_slow("2. Quantum Fourier Transform - Matemáticas mágicas")
    print_slow("3. QAOA - Algoritmo de optimización cuántica")
    print()
    
    print_slow("¿Te gustaría ver uno de estos experimentos en acción?")
    print_slow("(Usaremos nv-quantum-benchmarks para esto)")
    print()

def run_quantum_experiment():
    """Ejecuta un experimento cuántico real"""
    print_centered("🔬 EJECUTANDO EXPERIMENTO REAL 🔬")
    print()
    
    print_slow("Vamos a crear un estado GHZ con 4 qubits...")
    print_slow("Este es un estado cuántico muy especial!")
    print()
    
    try:
        # Ejecutar el benchmark GHZ
        command = "nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark ghz --nqubits 4 --verbose"
        print_slow(f"Comando: {command}")
        print()
        
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print_slow("✅ ¡Experimento exitoso!")
            print_slow("El estado GHZ se creó correctamente")
            print()
            
            # Extraer información relevante
            output_lines = result.stdout.split('\n')
            for line in output_lines:
                if 'elapsed time:' in line:
                    print_slow(f"⏱️  Tiempo de ejecución: {line.split('elapsed time:')[1].strip()}")
                elif 'GPU device name:' in line:
                    print_slow(f"🎮 GPU utilizada: {line.split('GPU device name:')[1].strip()}")
                elif 'CPU' in line and 'Averaged elapsed time:' in line:
                    print_slow(f"💻 CPU utilizada: {line.split('Averaged elapsed time:')[1].strip()}")
        else:
            print_slow("❌ El experimento no funcionó, pero eso está bien!")
            print_slow("A veces los experimentos cuánticos son impredecibles")
            
    except Exception as e:
        print_slow("❌ No se pudo ejecutar el experimento")
        print_slow("Pero ya aprendiste los conceptos importantes!")

def chapter_5_real_world():
    """Capítulo 5: Aplicaciones en el mundo real"""
    print_header()
    print_centered("📖 CAPÍTULO 5: SUPERPODERES EN EL MUNDO REAL 📖")
    print()
    
    print_slow("Ahora que entiendes la computación cuántica...")
    print_slow("¡Vamos a ver cómo cambiará el mundo! 🌍")
    print()
    
    applications = [
        ("💊 Medicina", "Descubrir nuevos medicamentos en segundos"),
        ("🌱 Agricultura", "Crear cultivos resistentes al clima"),
        ("🚗 Transporte", "Encontrar las mejores rutas instantáneamente"),
        ("🔐 Seguridad", "Crear códigos imposibles de romper"),
        ("🌍 Clima", "Predecir el clima con precisión perfecta"),
        ("🚀 Espacio", "Navegar por el universo más rápido")
    ]
    
    for app, description in applications:
        print_slow(f"{app}: {description}")
        time.sleep(0.5)
    
    print()
    print_slow("¡La computación cuántica nos dará superpoderes!")
    print_slow("Y tú ya entiendes cómo funciona")
    print()

def chapter_6_quiz():
    """Capítulo 6: Quiz divertido"""
    print_header()
    print_centered("📖 CAPÍTULO 6: ¿CUÁNTO APRENDISTE? 📖")
    print()
    
    print_slow("¡Es hora de poner a prueba tu conocimiento!")
    print_slow("Responde estas preguntas sobre computación cuántica")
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
            "correct": "B"
        },
        {
            "question": "¿Qué es la superposición cuántica?",
            "options": [
                "A) Cuando algo está en un solo lugar",
                "B) Cuando algo puede estar en múltiples lugares al mismo tiempo",
                "C) Cuando algo desaparece",
                "D) Cuando algo se mueve rápido"
            ],
            "correct": "B"
        },
        {
            "question": "¿Qué es el entrelazamiento cuántico?",
            "options": [
                "A) Cuando dos cosas están separadas",
                "B) Cuando dos qubits están conectados mágicamente",
                "C) Cuando algo se rompe",
                "D) Cuando algo se enciende"
            ],
            "correct": "B"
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
            print_slow("✅ ¡Correcto! ¡Eres un genio cuántico!")
            score += 1
        else:
            print_slow(f"❌ Incorrecto. La respuesta correcta es {q['correct']}")
        
        print()
        time.sleep(1)
    
    print_centered("🎯 RESULTADOS FINALES 🎯")
    print()
    print_slow(f"Puntuación: {score}/{total}")
    
    if score == total:
        print_slow("🏆 ¡PERFECTO! Eres un maestro de la computación cuántica!")
    elif score >= total * 0.7:
        print_slow("🥇 ¡EXCELENTE! Entiendes muy bien los conceptos")
    elif score >= total * 0.5:
        print_slow("🥈 ¡MUY BIEN! Tienes una buena base")
    else:
        print_slow("🥉 ¡BIEN! Sigue aprendiendo, lo estás haciendo genial")
    
    print()

def main():
    """Función principal del cuento"""
    print_header()
    
    print_slow("¡Bienvenido a la aventura más mágica del universo!")
    print_slow("Vamos a explorar el mundo de la computación cuántica")
    print_slow("Donde las reglas normales no aplican...")
    print_slow("¡Y la magia es real! ✨")
    print()
    
    input("Presiona ENTER para comenzar la aventura...")
    
    # Capítulos del cuento
    chapter_1_qubits()
    input("Presiona ENTER para continuar...")
    
    chapter_2_superposition()
    input("Presiona ENTER para continuar...")
    
    chapter_3_entanglement()
    input("Presiona ENTER para continuar...")
    
    chapter_4_quantum_computing()
    
    # Preguntar si quieren ver el experimento
    response = input("¿Quieres ver un experimento real? (s/n): ").lower().strip()
    if response in ['s', 'si', 'sí', 'y', 'yes']:
        run_quantum_experiment()
    
    input("Presiona ENTER para continuar...")
    
    chapter_5_real_world()
    input("Presiona ENTER para continuar...")
    
    chapter_6_quiz()
    
    # Final
    print_header()
    print_centered("🎉 ¡FELICITACIONES! 🎉")
    print()
    print_slow("¡Has completado tu viaje al mundo cuántico!")
    print_slow("Ahora entiendes los conceptos básicos de:")
    print_slow("• Qubits y superposición")
    print_slow("• Entrelazamiento cuántico")
    print_slow("• Aplicaciones en el mundo real")
    print()
    print_slow("¡Eres un científico cuántico en formación!")
    print_slow("El futuro de la computación cuántica está en tus manos")
    print()
    print_centered("🚀 ¡QUE LA FUERZA CUÁNTICA TE ACOMPAÑE! 🚀")
    print()

if __name__ == "__main__":
    main()

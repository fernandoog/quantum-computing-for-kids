#!/usr/bin/env python3
"""
🎮 Juegos Cuánticos para Niños 🎮

Juegos interactivos para aprender conceptos de computación cuántica
"""

import random
import time
import math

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
    """Imprime encabezado del juego"""
    print("\n" + "="*60)
    print_centered("🎮 JUEGOS CUÁNTICOS PARA NIÑOS 🎮")
    print_centered("¡Aprende divirtiéndote!")
    print("="*60 + "\n")

def game_1_quantum_coin():
    """Juego 1: La Moneda Cuántica Mágica"""
    print_header()
    print_centered("🪙 JUEGO 1: LA MONEDA CUÁNTICA MÁGICA 🪙")
    print()
    
    print_slow("En este juego, tienes una moneda mágica cuántica...")
    print_slow("Puede estar en cara (0), cruz (1), o AMBOS al mismo tiempo!")
    print_slow("Tu misión es adivinar qué pasará cuando la lances")
    print()
    
    score = 0
    rounds = 5
    
    for round_num in range(1, rounds + 1):
        print_slow(f"=== RONDA {round_num} ===")
        print_slow("La moneda está en superposición cuántica...")
        print_slow("¿Qué crees que pasará?")
        print()
        print_slow("1. Cara (0)")
        print_slow("2. Cruz (1)")
        print_slow("3. Ambos al mismo tiempo (superposición)")
        print()
        
        try:
            guess = int(input("Tu predicción (1, 2 o 3): "))
            if guess not in [1, 2, 3]:
                print_slow("❌ Opción inválida. Pierdes esta ronda.")
                continue
        except ValueError:
            print_slow("❌ Entrada inválida. Pierdes esta ronda.")
            continue
        
        print_slow("Lanzando la moneda cuántica...")
        time.sleep(2)
        
        # Resultado cuántico (con probabilidades)
        quantum_result = random.choices(
            ["cara", "cruz", "superposición"],
            weights=[0.3, 0.3, 0.4]  # La superposición es más probable
        )[0]
        
        if quantum_result == "cara":
            print_slow("🎯 Resultado: CARA (0)")
        elif quantum_result == "cruz":
            print_slow("🎯 Resultado: CRUZ (1)")
        else:
            print_slow("✨ Resultado: ¡SUPERPOSICIÓN! Ambos al mismo tiempo")
        
        # Verificar predicción
        if (guess == 1 and quantum_result == "cara") or \
           (guess == 2 and quantum_result == "cruz") or \
           (guess == 3 and quantum_result == "superposición"):
            print_slow("✅ ¡Correcto! ¡Entiendes la mecánica cuántica!")
            score += 1
        else:
            print_slow("❌ Incorrecto. ¡La mecánica cuántica es impredecible!")
        
        print()
        time.sleep(1)
    
    print_centered("🎯 PUNTUACIÓN FINAL 🎯")
    print_slow(f"Puntuación: {score}/{rounds}")
    
    if score >= 4:
        print_slow("🏆 ¡Eres un maestro de la moneda cuántica!")
    elif score >= 2:
        print_slow("🥇 ¡Muy bien! Entiendes la superposición")
    else:
        print_slow("🥈 ¡Bien! La mecánica cuántica es complicada")
    
    print()

def game_2_quantum_maze():
    """Juego 2: El Laberinto Cuántico"""
    print_header()
    print_centered("🏰 JUEGO 2: EL LABERINTO CUÁNTICO 🏰")
    print()
    
    print_slow("En este laberinto cuántico, puedes estar en múltiples lugares...")
    print_slow("¡Al mismo tiempo! Es como tener superpoderes")
    print_slow("Tu misión es encontrar la salida usando la superposición")
    print()
    
    # Laberinto simple (5x5)
    maze = [
        "S....",
        ".###.",
        ".#.#.",
        ".#.#.",
        "....E"
    ]
    
    print_slow("Este es tu laberinto:")
    print_slow("S = Salida, E = Entrada, . = Camino libre, # = Pared")
    print()
    
    for row in maze:
        print_slow(row)
    
    print()
    print_slow("En el laberinto cuántico, puedes explorar múltiples caminos...")
    print_slow("¡Simultáneamente!")
    
    # Simular exploración cuántica
    paths = [
        "Derecha → Abajo → Derecha → Abajo → Derecha",
        "Abajo → Derecha → Abajo → Derecha → Abajo",
        "Derecha → Abajo → Abajo → Derecha → Abajo"
    ]
    
    print_slow("Explorando caminos en superposición...")
    time.sleep(1)
    
    for i, path in enumerate(paths, 1):
        print_slow(f"Camino {i}: {path}")
        time.sleep(0.5)
    
    print()
    print_slow("¡Todos los caminos se exploran al mismo tiempo!")
    print_slow("Es como tener clones de ti mismo explorando")
    
    # Resultado
    successful_paths = random.randint(1, 3)
    print_slow(f"¡Encontraste {successful_paths} caminos exitosos!")
    
    if successful_paths == 3:
        print_slow("🏆 ¡Perfecto! Eres un explorador cuántico experto")
    elif successful_paths == 2:
        print_slow("🥇 ¡Excelente! La superposición te ayudó mucho")
    else:
        print_slow("🥈 ¡Bien! Al menos un camino funcionó")
    
    print()

def game_3_quantum_teleportation():
    """Juego 3: Teleportación Cuántica"""
    print_header()
    print_centered("🚀 JUEGO 3: TELEPORTACIÓN CUÁNTICA 🚀")
    print()
    
    print_slow("¡Bienvenido al juego de teleportación cuántica!")
    print_slow("Tienes dos qubits entrelazados...")
    print_slow("Si cambias uno, el otro cambia instantáneamente")
    print_slow("¡Es como telepatía cuántica!")
    print()
    
    print_slow("Qubit A está en la Tierra 🌍")
    print_slow("Qubit B está en Marte 🚀")
    print_slow("Están separados por millones de kilómetros...")
    print_slow("¡Pero conectados mágicamente!")
    print()
    
    score = 0
    rounds = 3
    
    for round_num in range(1, rounds + 1):
        print_slow(f"=== RONDA {round_num} ===")
        print_slow("¿Qué color quieres que tenga el qubit en la Tierra?")
        print()
        print_slow("1. 🟢 Verde")
        print_slow("2. 🔴 Rojo")
        print_slow("3. 🔵 Azul")
        print_slow("4. 🟡 Amarillo")
        print()
        
        try:
            choice = int(input("Tu elección (1-4): "))
            if choice not in [1, 2, 3, 4]:
                print_slow("❌ Opción inválida. Pierdes esta ronda.")
                continue
        except ValueError:
            print_slow("❌ Entrada inválida. Pierdes esta ronda.")
            continue
        
        colors = ["🟢", "🔴", "🔵", "🟡"]
        earth_color = colors[choice - 1]
        
        print_slow(f"Cambiando qubit en la Tierra a: {earth_color}")
        time.sleep(1)
        print_slow("Enviando señal cuántica...")
        time.sleep(1)
        print_slow("¡Instantáneamente!")
        time.sleep(0.5)
        print_slow(f"Qubit en Marte cambió a: {earth_color}")
        
        print_slow("✅ ¡Teleportación exitosa!")
        score += 1
        print()
    
    print_centered("🎯 RESULTADO DE LA TELEPORTACIÓN 🎯")
    print_slow(f"Teleportaciones exitosas: {score}/{rounds}")
    
    if score == rounds:
        print_slow("🏆 ¡Eres un maestro de la teleportación cuántica!")
    elif score >= 2:
        print_slow("🥇 ¡Excelente! El entrelazamiento funciona perfectamente")
    else:
        print_slow("🥈 ¡Bien! Algunas teleportaciones funcionaron")
    
    print()

def game_4_quantum_measurement():
    """Juego 4: El Detective Cuántico"""
    print_header()
    print_centered("🕵️ JUEGO 4: EL DETECTIVE CUÁNTICO 🕵️")
    print()
    
    print_slow("¡Eres un detective cuántico!")
    print_slow("Tu misión es encontrar un qubit perdido...")
    print_slow("Pero hay un problema: ¡la medición lo cambia!")
    print_slow("Debes ser muy cuidadoso...")
    print()
    
    print_slow("El qubit está en superposición:")
    print_slow("|ψ⟩ = α|0⟩ + β|1⟩")
    print_slow("Donde α y β son números complejos")
    print()
    
    print_slow("Cada vez que mides, el estado colapsa...")
    print_slow("¡Y no puedes volver atrás!")
    print()
    
    # Simular estados cuánticos
    states = [
        "Estado de Bell: |00⟩ + |11⟩",
        "Estado GHZ: |000⟩ + |111⟩",
        "Estado W: |001⟩ + |010⟩ + |100⟩"
    ]
    
    print_slow("Estados cuánticos que debes encontrar:")
    for state in states:
        print_slow(f"• {state}")
    
    print()
    print_slow("¿Cuántas mediciones crees que necesitarás?")
    print_slow("(Recuerda: cada medición cambia el estado)")
    
    try:
        guess = int(input("Tu predicción: "))
    except ValueError:
        guess = 0
    
    print_slow("Iniciando investigación cuántica...")
    time.sleep(1)
    
    # Simular investigación
    measurements_needed = random.randint(2, 5)
    print_slow(f"Mediciones realizadas: {measurements_needed}")
    
    if measurements_needed <= guess:
        print_slow("✅ ¡Excelente predicción! Eres un detective cuántico experto")
    else:
        print_slow("❌ Subestimaste la complejidad cuántica")
    
    print_slow("¡La mecánica cuántica siempre nos sorprende!")
    print()

def main():
    """Función principal del juego"""
    print_header()
    
    print_slow("¡Bienvenido a los Juegos Cuánticos!")
    print_slow("Aquí aprenderás conceptos de computación cuántica...")
    print_slow("¡Mientras te diviertes!")
    print()
    
    games = [
        ("🪙 La Moneda Cuántica Mágica", game_1_quantum_coin),
        ("🏰 El Laberinto Cuántico", game_2_quantum_maze),
        ("🚀 Teleportación Cuántica", game_3_quantum_teleportation),
        ("🕵️ El Detective Cuántico", game_4_quantum_measurement)
    ]
    
    while True:
        print_slow("¿Qué juego quieres jugar?")
        print()
        
        for i, (name, _) in enumerate(games, 1):
            print_slow(f"{i}. {name}")
        print_slow("5. Salir")
        print()
        
        try:
            choice = int(input("Tu elección (1-5): "))
            if choice == 5:
                break
            elif 1 <= choice <= 4:
                games[choice - 1][1]()
                input("Presiona ENTER para continuar...")
            else:
                print_slow("❌ Opción inválida. Intenta de nuevo.")
        except ValueError:
            print_slow("❌ Entrada inválida. Intenta de nuevo.")
        
        print()
    
    print_header()
    print_centered("🎉 ¡GRACIAS POR JUGAR! 🎉")
    print()
    print_slow("¡Has aprendido mucho sobre computación cuántica!")
    print_slow("Recuerda:")
    print_slow("• Los qubits pueden estar en superposición")
    print_slow("• El entrelazamiento conecta qubits mágicamente")
    print_slow("• La medición cambia los estados cuánticos")
    print_slow("• ¡La mecánica cuántica es fascinante!")
    print()
    print_centered("🚀 ¡QUE LA FUERZA CUÁNTICA TE ACOMPAÑE! 🚀")

if __name__ == "__main__":
    main()

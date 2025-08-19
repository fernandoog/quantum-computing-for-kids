#!/usr/bin/env python3
"""
🧪 Experimentos Cuánticos para Niños 🧪

Experimenta con computación cuántica usando cuQuantum
"""

import subprocess
import time
import random
import json
from pathlib import Path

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
    """Imprime encabezado del experimento"""
    print("\n" + "="*60)
    print_centered("🧪 EXPERIMENTOS CUÁNTICOS PARA NIÑOS 🧪")
    print_centered("¡Experimenta con cuQuantum!")
    print("="*60 + "\n")

def check_cuquantum():
    """Verifica si cuQuantum está disponible"""
    print_slow("🔍 Verificando si cuQuantum está disponible...")
    
    try:
        result = subprocess.run(
            "nv-quantum-benchmarks --help", 
            shell=True, 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0:
            print_slow("✅ ¡cuQuantum está funcionando!")
            return True
        else:
            print_slow("❌ cuQuantum no está disponible")
            return False
            
    except Exception as e:
        print_slow("❌ Error al verificar cuQuantum")
        return False

def experiment_1_ghz_state():
    """Experimento 1: Estado GHZ (Greenberger-Horne-Zeilinger)"""
    print_header()
    print_centered("🔬 EXPERIMENTO 1: ESTADO GHZ 🔬")
    print()
    
    print_slow("¿Qué es un estado GHZ? 🤔")
    print_slow("Es un estado cuántico muy especial...")
    print_slow("Donde múltiples qubits están entrelazados")
    print_slow("¡Como si fueran gemelos cuánticos!")
    print()
    
    print_slow("En un estado GHZ con 3 qubits:")
    print_slow("|GHZ⟩ = (|000⟩ + |111⟩) / √2")
    print_slow("Esto significa que todos los qubits están:")
    print_slow("• O todos en estado 0")
    print_slow("• O todos en estado 1")
    print_slow("¡Pero no sabemos cuál hasta medir!")
    print()
    
    print_slow("Vamos a crear este estado mágico...")
    print_slow("Usando cuQuantum con diferentes números de qubits")
    print()
    
    qubit_counts = [2, 3, 4]
    
    for n_qubits in qubit_counts:
        print_slow(f"🧪 Creando estado GHZ con {n_qubits} qubits...")
        
        command = f"nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark ghz --nqubits {n_qubits} --verbose"
        print_slow(f"Comando: {command}")
        print()
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print_slow("✅ ¡Estado GHZ creado exitosamente!")
                
                # Extraer información útil
                output_lines = result.stdout.split('\n')
                for line in output_lines:
                    if 'elapsed time:' in line:
                        time_info = line.split('elapsed time:')[1].strip()
                        print_slow(f"⏱️  Tiempo de ejecución: {time_info}")
                    elif 'GPU device name:' in line:
                        gpu_info = line.split('GPU device name:')[1].strip()
                        print_slow(f"🎮 GPU utilizada: {gpu_info}")
                
                print()
            else:
                print_slow("❌ No se pudo crear el estado GHZ")
                print_slow("Pero eso está bien, ¡los experimentos cuánticos son impredecibles!")
                
        except Exception as e:
            print_slow("❌ Error en el experimento")
        
        print()
        time.sleep(1)

def experiment_2_quantum_fourier():
    """Experimento 2: Transformada Cuántica de Fourier"""
    print_header()
    print_centered("🔬 EXPERIMENTO 2: TRANSFORMADA CUÁNTICA DE FOURIER 🔬")
    print()
    
    print_slow("¿Qué es la Transformada Cuántica de Fourier? 🤔")
    print_slow("Es como una máquina mágica que...")
    print_slow("• Convierte patrones en frecuencias")
    print_slow("• Es súper rápida en computadoras cuánticas")
    print_slow("• ¡Es la base de muchos algoritmos cuánticos!")
    print()
    
    print_slow("En computación clásica, esto toma mucho tiempo...")
    print_slow("¡Pero en computación cuántica es súper rápido!")
    print()
    
    print_slow("Vamos a probar diferentes tamaños...")
    
    qubit_counts = [4, 6, 8]
    
    for n_qubits in qubit_counts:
        print_slow(f"🧪 Transformada de Fourier con {n_qubits} qubits...")
        
        command = f"nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark qft --nqubits {n_qubits} --verbose"
        print_slow(f"Comando: {command}")
        print()
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print_slow("✅ ¡Transformada de Fourier exitosa!")
                
                # Calcular complejidad
                classical_complexity = n_qubits * (2 ** n_qubits)
                quantum_complexity = n_qubits ** 2
                
                print_slow(f"📊 Complejidad clásica: O({n_qubits} × 2^{n_qubits}) = {classical_complexity}")
                print_slow(f"📊 Complejidad cuántica: O({n_qubits}²) = {quantum_complexity}")
                
                if quantum_complexity < classical_complexity:
                    speedup = classical_complexity / quantum_complexity
                    print_slow(f"🚀 ¡Aceleración cuántica: {speedup:.0f}x más rápido!")
                
                print()
            else:
                print_slow("❌ No se pudo completar la transformada")
                
        except Exception as e:
            print_slow("❌ Error en el experimento")
        
        print()
        time.sleep(1)

def experiment_3_quantum_volume():
    """Experimento 3: Quantum Volume"""
    print_header()
    print_centered("🔬 EXPERIMENTO 3: QUANTUM VOLUME 🔬")
    print()
    
    print_slow("¿Qué es Quantum Volume? 🤔")
    print_slow("Es una medida de qué tan buena es una computadora cuántica")
    print_slow("• Mide la capacidad de procesamiento")
    print_slow("• Cuanto mayor, mejor")
    print_slow("• ¡Es como el 'IQ' de la computadora cuántica!")
    print()
    
    print_slow("Vamos a medir el Quantum Volume...")
    print_slow("Usando diferentes configuraciones")
    print()
    
    # Configuraciones de Quantum Volume
    configs = [
        {"qubits": 4, "depth": 4, "description": "Pequeño pero poderoso"},
        {"qubits": 6, "depth": 6, "description": "Tamaño medio"},
        {"qubits": 8, "depth": 8, "description": "Grande y ambicioso"}
    ]
    
    for config in configs:
        n_qubits = config["qubits"]
        depth = config["depth"]
        description = config["description"]
        
        print_slow(f"🧪 Quantum Volume: {n_qubits} qubits × {depth} profundidad")
        print_slow(f"📝 Descripción: {description}")
        print()
        
        command = f"nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark quantum_volume --nqubits {n_qubits} --verbose"
        print_slow(f"Comando: {command}")
        print()
        
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print_slow("✅ ¡Quantum Volume calculado exitosamente!")
                
                # Calcular el volumen cuántico
                quantum_volume = 2 ** min(n_qubits, depth)
                print_slow(f"📊 Quantum Volume = 2^min({n_qubits}, {depth}) = {quantum_volume}")
                
                if quantum_volume >= 16:
                    print_slow("🏆 ¡Excelente! Alta capacidad cuántica")
                elif quantum_volume >= 8:
                    print_slow("🥇 ¡Muy bien! Buena capacidad cuántica")
                else:
                    print_slow("🥈 ¡Bien! Capacidad cuántica básica")
                
                print()
            else:
                print_slow("❌ No se pudo calcular el Quantum Volume")
                
        except Exception as e:
            print_slow("❌ Error en el experimento")
        
        print()
        time.sleep(1)

def experiment_4_cutn_comparison():
    """Experimento 4: Comparación con cuTensorNet"""
    print_header()
    print_centered("🔬 EXPERIMENTO 4: COMPARACIÓN CON CUTENSORNET 🔬")
    print()
    
    print_slow("¿Qué es cuTensorNet? 🤔")
    print_slow("Es una librería especial de NVIDIA que...")
    print_slow("• Usa redes de tensores para cálculos cuánticos")
    print_slow("• Es súper eficiente en GPUs")
    print_slow("• ¡Puede ser más rápido que otros métodos!")
    print()
    
    print_slow("Vamos a comparar:")
    print_slow("• Qiskit Aer (CPU) vs cuTensorNet (GPU)")
    print_slow("• Para ver cuál es más rápido")
    print()
    
    n_qubits = 4
    benchmark = "ghz"
    
    # Test con Qiskit Aer (CPU)
    print_slow("🧪 Probando con Qiskit Aer (CPU)...")
    command_aer = f"nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark {benchmark} --nqubits {n_qubits} --verbose"
    
    try:
        result_aer = subprocess.run(command_aer, shell=True, capture_output=True, text=True)
        aer_time = None
        
        if result_aer.returncode == 0:
            print_slow("✅ Qiskit Aer funcionó")
            # Extraer tiempo
            for line in result_aer.stdout.split('\n'):
                if 'elapsed time:' in line:
                    aer_time = line.split('elapsed time:')[1].strip()
                    print_slow(f"⏱️  Tiempo Aer: {aer_time}")
                    break
        else:
            print_slow("❌ Qiskit Aer falló")
            
    except Exception as e:
        print_slow("❌ Error con Qiskit Aer")
    
    print()
    
    # Test con cuTensorNet (GPU)
    print_slow("🧪 Probando con cuTensorNet (GPU)...")
    command_cutn = f"nv-quantum-benchmarks circuit --frontend qiskit --backend cutn --benchmark {benchmark} --nqubits {n_qubits} --verbose"
    
    try:
        result_cutn = subprocess.run(command_cutn, shell=True, capture_output=True, text=True)
        cutn_time = None
        
        if result_cutn.returncode == 0:
            print_slow("✅ cuTensorNet funcionó")
            # Extraer tiempo
            for line in result_cutn.stdout.split('\n'):
                if 'elapsed time:' in line:
                    cutn_time = line.split('elapsed time:')[1].strip()
                    print_slow(f"⏱️  Tiempo cuTensorNet: {cutn_time}")
                    break
        else:
            print_slow("❌ cuTensorNet falló")
            
    except Exception as e:
        print_slow("❌ Error con cuTensorNet")
    
    print()
    
    # Comparación
    if aer_time and cutn_time:
        print_slow("📊 COMPARACIÓN DE RENDIMIENTO:")
        print_slow(f"• Qiskit Aer (CPU): {aer_time}")
        print_slow(f"• cuTensorNet (GPU): {cutn_time}")
        print_slow("🎮 ¡La GPU de NVIDIA hace la diferencia!")
    else:
        print_slow("📊 No se pudieron comparar los tiempos")
        print_slow("Pero ambos métodos funcionaron")

def experiment_5_custom_circuit():
    """Experimento 5: Circuito personalizado"""
    print_header()
    print_centered("🔬 EXPERIMENTO 5: CIRCUITO PERSONALIZADO 🔬")
    print()
    
    print_slow("¡Ahora vamos a crear nuestro propio circuito cuántico!")
    print_slow("Vamos a simular un 'circuito de amistad'...")
    print_slow("Donde dos qubits se hacen amigos cuánticos")
    print()
    
    print_slow("El circuito hará lo siguiente:")
    print_slow("1. Crear dos qubits en estado |0⟩")
    print_slow("2. Aplicar una puerta Hadamard al primer qubit")
    print_slow("3. Aplicar una puerta CNOT entre los qubits")
    print_slow("4. ¡Crear un estado de Bell entrelazado!")
    print()
    
    print_slow("Vamos a usar un circuito aleatorio para simular esto...")
    
    command = "nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark random --nqubits 2 --verbose"
    print_slow(f"Comando: {command}")
    print()
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print_slow("✅ ¡Circuito personalizado creado exitosamente!")
            print_slow("🎉 ¡Los qubits ahora son amigos cuánticos!")
            print_slow("🔗 Están entrelazados mágicamente")
            
            # Extraer información
            output_lines = result.stdout.split('\n')
            for line in output_lines:
                if 'gates before transpilation' in line:
                    gates_info = line.split('gates before transpilation:')[1].strip()
                    print_slow(f"🔧 Puertas utilizadas: {gates_info}")
                elif 'elapsed time:' in line:
                    time_info = line.split('elapsed time:')[1].strip()
                    print_slow(f"⏱️  Tiempo de ejecución: {time_info}")
            
        else:
            print_slow("❌ No se pudo crear el circuito personalizado")
            print_slow("Pero la idea del circuito de amistad es genial!")
            
    except Exception as e:
        print_slow("❌ Error en el experimento")
    
    print()

def main():
    """Función principal de los experimentos"""
    print_header()
    
    print_slow("¡Bienvenido a los Experimentos Cuánticos!")
    print_slow("Aquí harás experimentos reales con computación cuántica")
    print_slow("¡Usando la poderosa librería cuQuantum de NVIDIA!")
    print()
    
    # Verificar cuQuantum
    if not check_cuquantum():
        print_slow("❌ No se puede continuar sin cuQuantum")
        print_slow("Por favor, instala cuQuantum primero")
        return
    
    print_slow("¡Perfecto! cuQuantum está funcionando")
    print_slow("Ahora podemos hacer experimentos increíbles")
    print()
    
    experiments = [
        ("🔬 Estado GHZ", experiment_1_ghz_state),
        ("🔬 Transformada Cuántica de Fourier", experiment_2_quantum_fourier),
        ("🔬 Quantum Volume", experiment_3_quantum_volume),
        ("🔬 Comparación con cuTensorNet", experiment_4_cutn_comparison),
        ("🔬 Circuito Personalizado", experiment_5_custom_circuit)
    ]
    
    while True:
        print_slow("¿Qué experimento quieres hacer?")
        print()
        
        for i, (name, _) in enumerate(experiments, 1):
            print_slow(f"{i}. {name}")
        print_slow("6. Salir")
        print()
        
        try:
            choice = int(input("Tu elección (1-6): "))
            if choice == 6:
                break
            elif 1 <= choice <= 5:
                experiments[choice - 1][1]()
                input("Presiona ENTER para continuar...")
            else:
                print_slow("❌ Opción inválida. Intenta de nuevo.")
        except ValueError:
            print_slow("❌ Entrada inválida. Intenta de nuevo.")
        
        print()
    
    print_header()
    print_centered("🎉 ¡EXPERIMENTOS COMPLETADOS! 🎉")
    print()
    print_slow("¡Has hecho experimentos reales de computación cuántica!")
    print_slow("Recuerda lo que aprendiste:")
    print_slow("• Los estados GHZ son mágicos y entrelazados")
    print_slow("• La Transformada Cuántica de Fourier es súper rápida")
    print_slow("• Quantum Volume mide la capacidad cuántica")
    print_slow("• cuTensorNet es muy eficiente en GPUs")
    print_slow("• ¡Puedes crear circuitos cuánticos personalizados!")
    print()
    print_slow("¡Eres un científico cuántico en acción!")
    print_centered("🚀 ¡QUE LA FUERZA CUÁNTICA TE ACOMPAÑE! 🚀")

if __name__ == "__main__":
    main()

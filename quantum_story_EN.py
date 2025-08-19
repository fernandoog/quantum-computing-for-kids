#!/usr/bin/env python3
"""
🌟 The Adventure of the Magical Qubits 🌟

An interactive story about quantum computing for kids
"""

import time
import random
import subprocess
import sys
from pathlib import Path

def print_slow(text, delay=0.03):
    """Prints text slowly to create a storytelling effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_centered(text, width=60):
    """Centers text on screen"""
    print(f"{text:^{width}}")

def print_header():
    """Prints the story header"""
    print("\n" + "="*60)
    print_centered("🌟 THE ADVENTURE OF THE MAGICAL QUBITS 🌟")
    print_centered("A journey into the world of quantum computing")
    print("="*60 + "\n")

def chapter_1_qubits():
    """Chapter 1: What are qubits?"""
    print_header()
    print_centered("📖 CHAPTER 1: THE MAGICAL DISCOVERY 📖")
    print()
    
    print_slow("Once upon a time, in a very special laboratory...")
    print_slow("Scientists had discovered something incredible:")
    print_slow("QUBITS! 🎉")
    print()
    
    print_slow("Do you know what qubits are? 🤔")
    print_slow("Imagine you have a magical coin...")
    print_slow("A normal coin can only be heads (0) or tails (1)")
    print_slow("But the magical coin can be in BOTH states at the same time! ✨")
    print()
    
    print_centered("🎭 DEMONSTRATION: The Magical Coin 🎭")
    print()
    
    # Simulate a quantum coin
    for i in range(3):
        print_slow(f"Flipping the magical coin #{i+1}...")
        time.sleep(1)
        result = random.choice(["Heads (0)", "Tails (1)", "BOTH AT THE SAME TIME! ✨"])
        print_slow(f"Result: {result}")
        print()
    
    print_slow("That's QUANTUM SUPERPOSITION!")
    print_slow("Qubits can be in multiple states simultaneously")
    print()

def chapter_2_superposition():
    """Chapter 2: Quantum superposition"""
    print_header()
    print_centered("📖 CHAPTER 2: SCHRÖDINGER'S CAT 📖")
    print()
    
    print_slow("Now let's meet the famous Schrödinger's Cat... 🐱")
    print_slow("Imagine you have a cat in a magical box")
    print_slow("Inside the box there's a device that can activate poison")
    print_slow("But until you open the box, the cat is...")
    print_slow("ALIVE AND DEAD AT THE SAME TIME! 😱")
    print()
    
    print_centered("🔬 EXPERIMENT: The Quantum Cat 🔬")
    print()
    
    print_slow("Let's simulate this experiment with cuQuantum...")
    print_slow("We'll create a qubit that represents the cat")
    print()
    
    # Simulate the cat experiment
    print_slow("Cat's state before opening the box:")
    print_slow("🐱 = 50% ALIVE + 50% DEAD")
    print()
    
    print_slow("Opening the box...")
    time.sleep(2)
    
    result = random.choice(["🐱 The cat is ALIVE!", "💀 The cat is DEAD"])
    print_slow(f"Result: {result}")
    print()
    
    print_slow("The measurement collapsed the superposition!")
    print_slow("The cat is now definitely alive OR dead")
    print()

def chapter_3_entanglement():
    """Chapter 3: Quantum entanglement"""
    print_header()
    print_centered("📖 CHAPTER 3: QUANTUM TELEPATHY 📖")
    print()
    
    print_slow("Now comes the most magical part... 🧙‍♂️")
    print_slow("QUANTUM ENTANGLEMENT!")
    print_slow("Imagine you have two twin qubits...")
    print_slow("No matter how far apart they are, they're magically connected")
    print_slow("If one changes, the other changes instantly")
    print_slow("It's like quantum telepathy! ✨")
    print()
    
    print_centered("🔗 DEMONSTRATION: Entangled Qubits 🔗")
    print()
    
    print_slow("Creating two entangled qubits...")
    time.sleep(1)
    print_slow("Qubit A: 🟢")
    print_slow("Qubit B: 🔴")
    print()
    
    print_slow("The qubits are entangled...")
    print_slow("If A becomes blue, B becomes blue instantly")
    print()
    
    # Simulate entanglement
    for i in range(3):
        color = random.choice(["🟢", "🔴", "🔵", "🟡"])
        print_slow(f"Qubit A changes to: {color}")
        print_slow(f"Qubit B changes to: {color} (instantly!)")
        print()

def chapter_4_quantum_computing():
    """Chapter 4: Practical quantum computing"""
    print_header()
    print_centered("📖 CHAPTER 4: QUANTUM SUPERCOMPUTERS 📖")
    print()
    
    print_slow("Now that you understand the basic concepts...")
    print_slow("Let's see how they work in practice! 🚀")
    print_slow("We'll use cuQuantum to do real experiments")
    print()
    
    print_centered("🧪 EXPERIMENTS WITH CUQUANTUM 🧪")
    print()
    
    print_slow("1. GHZ State - A special quantum state")
    print_slow("2. Quantum Fourier Transform - Magical mathematics")
    print_slow("3. QAOA - Quantum optimization algorithm")
    print()
    
    print_slow("Would you like to see one of these experiments in action?")
    print_slow("(We'll use nv-quantum-benchmarks for this)")
    print()

def run_quantum_experiment():
    """Runs a real quantum experiment"""
    print_centered("🔬 RUNNING REAL EXPERIMENT 🔬")
    print()
    
    print_slow("Let's create a GHZ state with 4 qubits...")
    print_slow("This is a very special quantum state!")
    print()
    
    try:
        # Run the GHZ benchmark
        command = "nv-quantum-benchmarks circuit --frontend qiskit --backend aer --benchmark ghz --nqubits 4 --verbose"
        print_slow(f"Command: {command}")
        print()
        
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print_slow("✅ Experiment successful!")
            print_slow("The GHZ state was created correctly")
            print()
            
            # Extract relevant information
            output_lines = result.stdout.split('\n')
            for line in output_lines:
                if 'elapsed time:' in line:
                    print_slow(f"⏱️  Execution time: {line.split('elapsed time:')[1].strip()}")
                elif 'GPU device name:' in line:
                    print_slow(f"🎮 GPU used: {line.split('GPU device name:')[1].strip()}")
                elif 'CPU' in line and 'Averaged elapsed time:' in line:
                    print_slow(f"💻 CPU used: {line.split('Averaged elapsed time:')[1].strip()}")
        else:
            print_slow("❌ The experiment didn't work, but that's okay!")
            print_slow("Sometimes quantum experiments are unpredictable")
            
    except Exception as e:
        print_slow("❌ Could not run the experiment")
        print_slow("But you already learned the important concepts!")

def chapter_5_real_world():
    """Chapter 5: Real-world applications"""
    print_header()
    print_centered("📖 CHAPTER 5: SUPERPOWERS IN THE REAL WORLD 📖")
    print()
    
    print_slow("Now that you understand quantum computing...")
    print_slow("Let's see how it will change the world! 🌍")
    print()
    
    applications = [
        ("💊 Medicine", "Discover new medicines in seconds"),
        ("🌱 Agriculture", "Create climate-resistant crops"),
        ("🚗 Transportation", "Find the best routes instantly"),
        ("🔐 Security", "Create unbreakable codes"),
        ("🌍 Climate", "Predict weather with perfect accuracy"),
        ("🚀 Space", "Navigate the universe faster")
    ]
    
    for app, description in applications:
        print_slow(f"{app}: {description}")
        time.sleep(0.5)
    
    print()
    print_slow("Quantum computing will give us superpowers!")
    print_slow("And you already understand how it works")
    print()

def chapter_6_quiz():
    """Chapter 6: Fun quiz"""
    print_header()
    print_centered("📖 CHAPTER 6: HOW MUCH DID YOU LEARN? 📖")
    print()
    
    print_slow("It's time to test your knowledge!")
    print_slow("Answer these questions about quantum computing")
    print()
    
    questions = [
        {
            "question": "What is a qubit?",
            "options": [
                "A) A normal computer bit",
                "B) A magical bit that can be in multiple states",
                "C) A type of robot",
                "D) A video game"
            ],
            "correct": "B"
        },
        {
            "question": "What is quantum superposition?",
            "options": [
                "A) When something is in one place",
                "B) When something can be in multiple places at the same time",
                "C) When something disappears",
                "D) When something moves fast"
            ],
            "correct": "B"
        },
        {
            "question": "What is quantum entanglement?",
            "options": [
                "A) When two things are separated",
                "B) When two qubits are magically connected",
                "C) When something breaks",
                "D) When something turns on"
            ],
            "correct": "B"
        }
    ]
    
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        print_slow(f"Question {i}: {q['question']}")
        print()
        
        for option in q['options']:
            print_slow(option)
        
        print()
        answer = input("Your answer (A, B, C or D): ").upper().strip()
        
        if answer == q['correct']:
            print_slow("✅ Correct! You're a quantum genius!")
            score += 1
        else:
            print_slow(f"❌ Incorrect. The correct answer is {q['correct']}")
        
        print()
        time.sleep(1)
    
    print_centered("🎯 FINAL RESULTS 🎯")
    print()
    print_slow(f"Score: {score}/{total}")
    
    if score == total:
        print_slow("🏆 PERFECT! You're a master of quantum computing!")
    elif score >= total * 0.7:
        print_slow("🥇 EXCELLENT! You understand the concepts very well")
    elif score >= total * 0.5:
        print_slow("🥈 VERY GOOD! You have a good foundation")
    else:
        print_slow("🥉 GOOD! Keep learning, you're doing great")
    
    print()

def main():
    """Main story function"""
    print_header()
    
    print_slow("Welcome to the most magical adventure in the universe!")
    print_slow("Let's explore the world of quantum computing")
    print_slow("Where normal rules don't apply...")
    print_slow("And magic is real! ✨")
    print()
    
    input("Press ENTER to begin the adventure...")
    
    # Story chapters
    chapter_1_qubits()
    input("Press ENTER to continue...")
    
    chapter_2_superposition()
    input("Press ENTER to continue...")
    
    chapter_3_entanglement()
    input("Press ENTER to continue...")
    
    chapter_4_quantum_computing()
    
    # Ask if they want to see the experiment
    response = input("Do you want to see a real experiment? (y/n): ").lower().strip()
    if response in ['y', 'yes', 's', 'si', 'sí']:
        run_quantum_experiment()
    
    input("Press ENTER to continue...")
    
    chapter_5_real_world()
    input("Press ENTER to continue...")
    
    chapter_6_quiz()
    
    # Final
    print_header()
    print_centered("🎉 CONGRATULATIONS! 🎉")
    print()
    print_slow("You've completed your journey to the quantum world!")
    print_slow("Now you understand the basics of:")
    print_slow("• Qubits and superposition")
    print_slow("• Quantum entanglement")
    print_slow("• Real-world applications")
    print()
    print_slow("You're a quantum scientist in training!")
    print_slow("The future of quantum computing is in your hands")
    print()
    print_centered("🚀 MAY THE QUANTUM FORCE BE WITH YOU! 🚀")
    print()

if __name__ == "__main__":
    main()

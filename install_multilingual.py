#!/usr/bin/env python3
"""
🌟 Quantum Computing for Kids - Multilingual Installer 🌟

Instalador multilingüe para el proyecto educativo
Multilingual installer for the educational project
教育项目的多语言安装程序
"""

import os
import sys
import subprocess
import platform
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
    print_centered("🌟 QUANTUM COMPUTING FOR KIDS INSTALLER 🌟")
    print_centered("INSTALADOR DE COMPUTACIÓN CUÁNTICA PARA NIÑOS")
    print_centered("儿童量子计算安装程序")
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

def check_python_version(language):
    """Verifica la versión de Python / Checks Python version / 检查Python版本"""
    if language == 1:
        print_slow("🔍 Verificando versión de Python...")
    elif language == 2:
        print_slow("🔍 Checking Python version...")
    else:
        print_slow("🔍 检查Python版本...")
    
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        if language == 1:
            print_slow(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        elif language == 2:
            print_slow(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        else:
            print_slow(f"✅ Python {version.major}.{version.minor}.{version.micro} - 兼容")
        return True
    else:
        if language == 1:
            print_slow(f"❌ Python {version.major}.{version.minor}.{version.micro} - No compatible")
            print_slow("Se requiere Python 3.8 o superior")
        elif language == 2:
            print_slow(f"❌ Python {version.major}.{version.minor}.{version.micro} - Not compatible")
            print_slow("Python 3.8 or higher is required")
        else:
            print_slow(f"❌ Python {version.major}.{version.minor}.{version.micro} - 不兼容")
            print_slow("需要Python 3.8或更高版本")
        return False

def check_pip(language):
    """Verifica si pip está disponible / Checks if pip is available / 检查pip是否可用"""
    if language == 1:
        print_slow("🔍 Verificando pip...")
    elif language == 2:
        print_slow("🔍 Checking pip...")
    else:
        print_slow("🔍 检查pip...")
    
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            if language == 1:
                print_slow("✅ pip está disponible")
            elif language == 2:
                print_slow("✅ pip is available")
            else:
                print_slow("✅ pip可用")
            return True
        else:
            if language == 1:
                print_slow("❌ pip no está disponible")
            elif language == 2:
                print_slow("❌ pip is not available")
            else:
                print_slow("❌ pip不可用")
            return False
    except Exception:
        if language == 1:
            print_slow("❌ No se pudo verificar pip")
        elif language == 2:
            print_slow("❌ Could not verify pip")
        else:
            print_slow("❌ 无法验证pip")
        return False

def install_package(package, language):
    """Instala un paquete usando pip / Installs a package using pip / 使用pip安装包"""
    if language == 1:
        print_slow(f"📦 Instalando {package}...")
    elif language == 2:
        print_slow(f"📦 Installing {package}...")
    else:
        print_slow(f"📦 安装 {package}...")
    
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "install", package], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            if language == 1:
                print_slow(f"✅ {package} instalado exitosamente")
            elif language == 2:
                print_slow(f"✅ {package} installed successfully")
            else:
                print_slow(f"✅ {package} 安装成功")
            return True
        else:
            if language == 1:
                print_slow(f"❌ Error al instalar {package}")
            elif language == 2:
                print_slow(f"❌ Error installing {package}")
            else:
                print_slow(f"❌ 安装 {package} 时出错")
            return False
    except Exception as e:
        if language == 1:
            print_slow(f"❌ Excepción al instalar {package}: {e}")
        elif language == 2:
            print_slow(f"❌ Exception installing {package}: {e}")
        else:
            print_slow(f"❌ 安装 {package} 时出现异常：{e}")
        return False

def check_cuquantum(language):
    """Verifica si cuQuantum está disponible / Checks if cuQuantum is available / 检查cuQuantum是否可用"""
    if language == 1:
        print_slow("🔍 Verificando cuQuantum...")
    elif language == 2:
        print_slow("🔍 Checking cuQuantum...")
    else:
        print_slow("🔍 检查cuQuantum...")
    
    try:
        result = subprocess.run("nv-quantum-benchmarks --help", 
                              shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            if language == 1:
                print_slow("✅ cuQuantum está disponible")
            elif language == 2:
                print_slow("✅ cuQuantum is available")
            else:
                print_slow("✅ cuQuantum可用")
            return True
        else:
            if language == 1:
                print_slow("⚠️  cuQuantum no está disponible")
                print_slow("Los experimentos reales no funcionarán")
            elif language == 2:
                print_slow("⚠️  cuQuantum is not available")
                print_slow("Real experiments will not work")
            else:
                print_slow("⚠️  cuQuantum不可用")
                print_slow("真实实验将无法工作")
            return False
    except Exception:
        if language == 1:
            print_slow("⚠️  No se pudo verificar cuQuantum")
            print_slow("Los experimentos reales no funcionarán")
        elif language == 2:
            print_slow("⚠️  Could not verify cuQuantum")
            print_slow("Real experiments will not work")
        else:
            print_slow("⚠️  无法验证cuQuantum")
            print_slow("真实实验将无法工作")
        return False

def install_requirements(language):
    """Instala los requisitos básicos / Installs basic requirements / 安装基本要求"""
    if language == 1:
        print_slow("📦 Instalando requisitos básicos...")
    elif language == 2:
        print_slow("📦 Installing basic requirements...")
    else:
        print_slow("📦 安装基本要求...")
    
    basic_packages = [
        "numpy",
        "scipy", 
        "networkx",
        "psutil"
    ]
    
    success_count = 0
    for package in basic_packages:
        if install_package(package, language):
            success_count += 1
    
    if language == 1:
        print_slow(f"✅ {success_count}/{len(basic_packages)} paquetes instalados")
    elif language == 2:
        print_slow(f"✅ {success_count}/{len(basic_packages)} packages installed")
    else:
        print_slow(f"✅ {success_count}/{len(basic_packages)} 个包已安装")
    
    return success_count == len(basic_packages)

def install_quantum_packages(language):
    """Instala paquetes de computación cuántica / Installs quantum computing packages / 安装量子计算包"""
    if language == 1:
        print_slow("📦 Instalando paquetes de computación cuántica...")
    elif language == 2:
        print_slow("📦 Installing quantum computing packages...")
    else:
        print_slow("📦 安装量子计算包...")
    
    quantum_packages = [
        "qiskit",
        "qiskit-aer"
    ]
    
    success_count = 0
    for package in quantum_packages:
        if install_package(package, language):
            success_count += 1
    
    if language == 1:
        print_slow(f"✅ {success_count}/{len(quantum_packages)} paquetes cuánticos instalados")
    elif language == 2:
        print_slow(f"✅ {success_count}/{len(quantum_packages)} quantum packages installed")
    else:
        print_slow(f"✅ {success_count}/{len(quantum_packages)} 个量子包已安装")
    
    return success_count == len(quantum_packages)

def install_optional_packages(language):
    """Instala paquetes opcionales / Installs optional packages / 安装可选包"""
    if language == 1:
        print_slow("📦 Instalando paquetes opcionales...")
        print_slow("Estos paquetes mejoran la experiencia pero no son obligatorios")
    elif language == 2:
        print_slow("📦 Installing optional packages...")
        print_slow("These packages improve the experience but are not required")
    else:
        print_slow("📦 安装可选包...")
        print_slow("这些包改善了体验但不是必需的")
    
    optional_packages = [
        "matplotlib",
        "pandas"
    ]
    
    success_count = 0
    for package in optional_packages:
        if install_package(package, language):
            success_count += 1
    
    if language == 1:
        print_slow(f"✅ {success_count}/{len(optional_packages)} paquetes opcionales instalados")
    elif language == 2:
        print_slow(f"✅ {success_count}/{len(optional_packages)} optional packages installed")
    else:
        print_slow(f"✅ {success_count}/{len(optional_packages)} 个可选包已安装")
    
    return success_count == len(optional_packages)

def show_installation_summary(language, python_ok, pip_ok, basic_ok, quantum_ok, cuquantum_ok):
    """Muestra resumen de la instalación / Shows installation summary / 显示安装摘要"""
    print_header()
    
    if language == 1:
        print_centered("📋 RESUMEN DE INSTALACIÓN 📋")
        print()
        print_slow("Estado de la instalación:")
        print_slow(f"✅ Python: {'Compatible' if python_ok else 'No compatible'}")
        print_slow(f"✅ pip: {'Disponible' if pip_ok else 'No disponible'}")
        print_slow(f"✅ Paquetes básicos: {'Instalados' if basic_ok else 'No instalados'}")
        print_slow(f"✅ Paquetes cuánticos: {'Instalados' if quantum_ok else 'No instalados'}")
        print_slow(f"✅ cuQuantum: {'Disponible' if cuquantum_ok else 'No disponible'}")
        
        print()
        if all([python_ok, pip_ok, basic_ok, quantum_ok]):
            print_slow("🎉 ¡Instalación completada exitosamente!")
            print_slow("Puedes ejecutar el proyecto con: python3 run_multilingual.py")
        else:
            print_slow("⚠️  La instalación no se completó completamente")
            print_slow("Algunas funciones pueden no estar disponibles")
            
    elif language == 2:
        print_centered("📋 INSTALLATION SUMMARY 📋")
        print()
        print_slow("Installation status:")
        print_slow(f"✅ Python: {'Compatible' if python_ok else 'Not compatible'}")
        print_slow(f"✅ pip: {'Available' if pip_ok else 'Not available'}")
        print_slow(f"✅ Basic packages: {'Installed' if basic_ok else 'Not installed'}")
        print_slow(f"✅ Quantum packages: {'Installed' if quantum_ok else 'Not installed'}")
        print_slow(f"✅ cuQuantum: {'Available' if cuquantum_ok else 'Not available'}")
        
        print()
        if all([python_ok, pip_ok, basic_ok, quantum_ok]):
            print_slow("🎉 Installation completed successfully!")
            print_slow("You can run the project with: python3 run_multilingual.py")
        else:
            print_slow("⚠️  Installation did not complete fully")
            print_slow("Some features may not be available")
            
    else:
        print_centered("📋 安装摘要 📋")
        print()
        print_slow("安装状态：")
        print_slow(f"✅ Python: {'兼容' if python_ok else '不兼容'}")
        print_slow(f"✅ pip: {'可用' if pip_ok else '不可用'}")
        print_slow(f"✅ 基本包: {'已安装' if basic_ok else '未安装'}")
        print_slow(f"✅ 量子包: {'已安装' if quantum_ok else '未安装'}")
        print_slow(f"✅ cuQuantum: {'可用' if cuquantum_ok else '不可用'}")
        
        print()
        if all([python_ok, pip_ok, basic_ok, quantum_ok]):
            print_slow("🎉 安装成功完成！")
            print_slow("你可以使用以下命令运行项目：python3 run_multilingual.py")
        else:
            print_slow("⚠️  安装未完全完成")
            print_slow("某些功能可能不可用")

def show_next_steps(language):
    """Muestra los siguientes pasos / Shows next steps / 显示下一步"""
    print()
    print_centered("🚀 PRÓXIMOS PASOS / NEXT STEPS / 下一步 🚀")
    print()
    
    if language == 1:
        print_slow("Para comenzar a usar el proyecto:")
        print_slow("1. Ejecuta: python3 run_multilingual.py")
        print_slow("2. Elige tu idioma preferido")
        print_slow("3. Selecciona una actividad del menú")
        print_slow("4. ¡Disfruta aprendiendo computación cuántica!")
        
        print()
        print_slow("💡 Consejos:")
        print_slow("• Comienza con el cuento interactivo")
        print_slow("• Luego prueba los juegos")
        print_slow("• Finalmente ejecuta los experimentos")
        
    elif language == 2:
        print_slow("To start using the project:")
        print_slow("1. Run: python3 run_multilingual.py")
        print_slow("2. Choose your preferred language")
        print_slow("3. Select an activity from the menu")
        print_slow("4. Enjoy learning quantum computing!")
        
        print()
        print_slow("💡 Tips:")
        print_slow("• Start with the interactive story")
        print_slow("• Then try the games")
        print_slow("• Finally run the experiments")
        
    else:
        print_slow("开始使用项目：")
        print_slow("1. 运行：python3 run_multilingual.py")
        print_slow("2. 选择你喜欢的语言")
        print_slow("3. 从菜单中选择一项活动")
        print_slow("4. 享受学习量子计算的乐趣！")
        
        print()
        print_slow("💡 提示：")
        print_slow("• 从互动故事开始")
        print_slow("• 然后尝试游戏")
        print_slow("• 最后运行实验")

def main():
    """Función principal del instalador / Main installer function / 安装程序主函数"""
    print_header()
    
    # Seleccionar idioma
    show_language_menu()
    language = get_language_choice()
    
    if language == 1:
        print_slow("¡Bienvenido al instalador de Computación Cuántica para Niños!")
        print_slow("Vamos a configurar todo lo necesario...")
    elif language == 2:
        print_slow("Welcome to the Quantum Computing for Kids installer!")
        print_slow("Let's set up everything needed...")
    else:
        print_slow("欢迎使用儿童量子计算安装程序！")
        print_slow("让我们设置所需的一切...")
    
    print()
    
    # Verificaciones básicas
    python_ok = check_python_version(language)
    if not python_ok:
        if language == 1:
            print_slow("❌ No se puede continuar sin Python compatible")
        elif language == 2:
            print_slow("❌ Cannot continue without compatible Python")
        else:
            print_slow("❌ 没有兼容的Python无法继续")
        return
    
    pip_ok = check_pip(language)
    if not pip_ok:
        if language == 1:
            print_slow("❌ No se puede continuar sin pip")
        elif language == 2:
            print_slow("❌ Cannot continue without pip")
        else:
            print_slow("❌ 没有pip无法继续")
        return
    
    print()
    
    # Instalaciones
    basic_ok = install_requirements(language)
    print()
    
    quantum_ok = install_quantum_packages(language)
    print()
    
    install_optional_packages(language)
    print()
    
    cuquantum_ok = check_cuquantum(language)
    print()
    
    # Resumen y siguientes pasos
    show_installation_summary(language, python_ok, pip_ok, basic_ok, quantum_ok, cuquantum_ok)
    show_next_steps(language)
    
    print()
    print_centered("🎉 ¡INSTALACIÓN COMPLETADA! 🎉")
    print_centered("INSTALLATION COMPLETED!")
    print_centered("安装完成！")

if __name__ == "__main__":
    main()

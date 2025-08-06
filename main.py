# main.py - VERSÃO CORRIGIDA
import sys
from serial_manager import SerialManager
from profile_manager import ProfileManager
from config import SERIAL_CONFIG, PROFILE_CONFIG
import time

class ConfiguradorInterface:
    def __init__(self):
        self.serial_mgr = SerialManager(**SERIAL_CONFIG)  # Só baudrate e timeout
        self.profile_mgr = None
    
    def mostrar_menu(self):
        print("\n" + "="*50)
        print("🔧 CONFIGURADOR DE DISPOSITIVOS ST4410G")
        print("="*50)
        print("1. 🔍 Descobrir dispositivos")
        print("2. ⚡ Configurar todos (paralelo)")
        print("3. 🔄 Configurar todos (sequencial)")
        print("4. 📋 Ver dispositivos conectados")
        print("5. ⚙️  Configurar dispositivo específico")
        print("0. 🚪 Sair")
        print("-"*50)
    
    def descobrir_dispositivos(self):
        print("\n🔍 Descobrindo dispositivos...")
        devices = self.serial_mgr.discover_devices()
        
        if not devices:
            print("❌ Nenhum dispositivo encontrado!")
            return False
        
        print(f"✅ Encontrados {len(devices)} dispositivos:")
        for port, device_id in devices.items():
            print(f"   📱 {port} → {device_id}")
        
        # Passa o command_delay para o ProfileManager
        self.profile_mgr = ProfileManager(self.serial_mgr, command_delay=PROFILE_CONFIG['command_delay'])
        return True
    
    def executar(self):
        while True:
            self.mostrar_menu()
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == "1":
                self.descobrir_dispositivos()
            
            elif opcao == "2":
                if not self.profile_mgr:
                    print("❌ Primeiro descubra os dispositivos!")
                    continue
                print("\n⚡ Iniciando configuração paralela...")
                results = self.profile_mgr.configure_all_devices_parallel()
                self.mostrar_resultados(results)
            
            elif opcao == "0":
                print("👋 Saindo...")
                sys.exit(0)
            
            else:
                print("❌ Opção inválida!")
    
    def mostrar_resultados(self, results):
        print("\n" + "="*50)
        print("📊 RELATÓRIO DE CONFIGURAÇÃO")
        print("="*50)
        for device, result in results.items():
            if result.get('success', False):
                print(f"✅ {device}: {result['success_count']}/{result['total_commands']} comandos ({result['elapsed_time']:.1f}s)")
            else:
                print(f"❌ {device}: FALHOU")

if __name__ == "__main__":
    app = ConfiguradorInterface()
    app.executar()
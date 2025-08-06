from serial_manager import SerialManager
import re
import json

class VersionTester:
    def __init__(self):
        self.serial_mgr = SerialManager()
        
    def extract_device_info(self, response: str) -> dict:
        """Extrai ID, versão e outras infos do JSON"""
        try:
            # Extrai ID
            id_match = re.search(r'"I":"(\d+)"', response)
            device_id = id_match.group(1) if id_match else "unknown"
            
            # Extrai versão  
            version_match = re.search(r'"V":"([^"]+)"', response)
            version = version_match.group(1) if version_match else "unknown"
            
            # Extrai modelo
            model_match = re.search(r'"S":"([^"]+)"', response)
            model = model_match.group(1) if model_match else "unknown"
            
            # Extrai APN atual (se existir)
            apn_match = re.search(r'"APN\([^"]*\)":\[{"[^"]*":"[^"]*","ID":"1","value":"([^"]+)"', response)
            current_apn = apn_match.group(1) if apn_match else "not found"
            
            return {
                'id': device_id,
                'version': version,
                'model': model,
                'current_apn': current_apn
            }
        except Exception as e:
            print(f"Erro ao extrair info: {e}")
            return {}
    
    def determine_profile_type(self, version: str) -> str:
        """Determina qual perfil usar baseado na versão"""
        if version.startswith("1.1.22"):
            return "PERFIL_V1122"
        elif version.startswith("1.1.27"):
            return "PERFIL_V1127"
        else:
            return "PERFIL_GENERICO"
    
    def get_profile_summary(self, profile_type: str) -> dict:
        """Retorna resumo do que cada perfil contém"""
        profiles = {
            "PERFIL_V1122": {
                "total_commands": 21,
                "extras": "Nenhum",
                "ntw_params": "Básico (sem AGPS)",
                "new_commands": []
            },
            "PERFIL_V1127": {
                "total_commands": 24,
                "extras": "AGPS, DPA, IGN",
                "ntw_params": "Com AGPS Server",
                "new_commands": ["DPA", "IGN", "RMC modificado", "ALTCFG1 estendido"]
            },
            "PERFIL_GENERICO": {
                "total_commands": 24,
                "extras": "Usa perfil v1.1.27 como padrão",
                "ntw_params": "Com AGPS Server",
                "new_commands": ["Todos os comandos v1.1.27"]
            }
        }
        return profiles.get(profile_type, {})

def main():
    print("🔍 === TESTE DE DETECÇÃO DE VERSÃO ===\n")
    
    tester = VersionTester()
    
    # Descobre dispositivos
    devices = tester.serial_mgr.discover_devices()
    
    if not devices:
        print("❌ Nenhum dispositivo encontrado!")
        return
    
    print(f"\n📊 === ANÁLISE DETALHADA ===")
    
    for port, device_id in devices.items():
        print(f"\n📱 === DISPOSITIVO {device_id} (Porta {port}) ===")
        
        # Pega a resposta completa do discovery
        if hasattr(tester.serial_mgr, 'device_responses'):
            response = tester.serial_mgr.device_responses.get(device_id, "")
            
            # Extrai informações detalhadas
            info = tester.extract_device_info(response)
            
            print(f"   🏷️  Modelo: {info.get('model', 'N/A')}")
            print(f"   📄 Versão: {info.get('version', 'N/A')}")
            print(f"   🌐 APN atual: {info.get('current_apn', 'N/A')}")
            
            # Determina perfil
            version = info.get('version', 'unknown')
            profile_type = tester.determine_profile_type(version)
            profile_summary = tester.get_profile_summary(profile_type)
            
            print(f"   ⚙️  Perfil recomendado: {profile_type}")
            print(f"   📋 Total de comandos: {profile_summary.get('total_commands', 'N/A')}")
            print(f"   ✨ Extras: {profile_summary.get('extras', 'N/A')}")
            
            if profile_summary.get('new_commands'):
                print(f"   🆕 Comandos novos: {', '.join(profile_summary['new_commands'])}")
        else:
            print("   ⚠️  Não foi possível obter informações detalhadas")
    
    print(f"\n🎯 === RESUMO DA ESTRATÉGIA ===")
    print("1. Cada dispositivo será configurado com perfil específico para sua versão")
    print("2. v1.1.22 → 21 comandos (perfil básico)")
    print("3. v1.1.27 → 24 comandos (perfil estendido com AGPS, DPA, IGN)")
    print("4. Versões desconhecidas → Perfil v1.1.27 (mais completo)")
    
    print(f"\n❓ Quer prosseguir com a configuração usando perfis adaptativos?")
    confirm = input("Digite 's' para continuar: ").lower()
    
    if confirm == 's':
        print("✅ Configuração aprovada! Agora você pode usar o main.py com perfis adaptativos.")
    else:
        print("❌ Teste cancelado.")

# Modificação necessária no serial_manager.py (adicionar esta linha ao método discover_devices)
def add_response_storage_to_serial_manager():
    """Código que deve ser adicionado ao serial_manager.py"""
    code_to_add = """
# Adicione esta linha no final do método discover_devices, antes de retornar:
# Armazena resposta completa para análise de versão
if not hasattr(self, 'device_responses'):
    self.device_responses = {}
self.device_responses[device_id] = response
"""
    print("📝 Para o teste funcionar completamente, adicione este código ao serial_manager.py:")
    print(code_to_add)

if __name__ == "__main__":
    main()
    print("\n" + "="*60)
    add_response_storage_to_serial_manager()
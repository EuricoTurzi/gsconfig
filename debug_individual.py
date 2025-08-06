from serial_manager import SerialManager
from profile_manager import ProfileManager
import time

def test_individual_devices():
    # Descobre dispositivos
    serial_mgr = SerialManager()
    devices = serial_mgr.discover_devices()
    
    if not devices:
        print("❌ Nenhum dispositivo encontrado!")
        return
    
    # Separa os dois dispositivos problemáticos
    device_39 = None
    device_44 = None
    
    for port, device_id in devices.items():
        if device_id == "2010021593":  # COM39
            device_39 = (port, device_id)
        elif device_id == "2010021115":  # COM44
            device_44 = (port, device_id)
    
    if not device_39 or not device_44:
        print("❌ Não encontrou os dois dispositivos específicos!")
        return
    
    print(f"🎯 Teste individual: {device_39} vs {device_44}")
    
    # Testa APENAS 1 comando em cada um, sequencialmente
    profile_mgr = ProfileManager(serial_mgr, command_delay=0.15)
    
    # Comando de teste simples
    test_command_39 = f"PRG;{device_39[1]};10;00#01;01#teste.debug.39-1;02#datatem;03#datatem;04#;05#goldensat.stc.inf.br;06#10180;07#00;08#goldensat.stc.inf.br;09#10180;10#00;11#0;12#0;13#00;60#0;70#00;71#150;61#06;16#03;54#01"
    
    test_command_44 = f"PRG;{device_44[1]};10;00#01;01#teste.debug.44-2;02#datatem;03#datatem;04#;05#goldensat.stc.inf.br;06#10180;07#00;08#goldensat.stc.inf.br;09#10180;10#00;11#0;12#0;13#00;60#0;70#00;71#150;61#06;16#03;54#01"
    
    print("\n" + "="*60)
    print("🧪 TESTE COM DISPOSITIVO 39 (que funcionou)")
    print("="*60)
    success_39, response_39 = profile_mgr.send_command_synctrak_style(device_39[0], test_command_39)
    print(f"Comando: {test_command_39}")
    print(f"Sucesso: {success_39}")
    print(f"Resposta completa: {repr(response_39)}")
    
    # Pausa entre testes
    time.sleep(2)
    
    print("\n" + "="*60)
    print("🧪 TESTE COM DISPOSITIVO 44 (que não funcionou)")
    print("="*60)
    success_44, response_44 = profile_mgr.send_command_synctrak_style(device_44[0], test_command_44)
    print(f"Comando: {test_command_44}")
    print(f"Sucesso: {success_44}")
    print(f"Resposta completa: {repr(response_44)}")
    
    print("\n" + "="*60)
    print("🔍 ANÁLISE COMPARATIVA")
    print("="*60)
    print(f"39: {success_39} | Resposta: {response_39}")
    print(f"44: {success_44} | Resposta: {response_44}")
    
    if success_39 and success_44:
        print("✅ Ambos funcionaram - problema pode ser timing no paralelo")
    elif success_39 and not success_44:
        print("⚠️  Device 44 tem problema específico")
    elif not success_39 and success_44:
        print("⚠️  Device 39 com problema agora (estranho!)")
    else:
        print("❌ Ambos falharam - problema de comunicação geral")

if __name__ == "__main__":
    test_individual_devices()
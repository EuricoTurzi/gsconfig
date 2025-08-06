from serial_manager import SerialManager
import time
import re
from typing import List, Dict, Tuple
from concurrent.futures import ThreadPoolExecutor, as_completed

class ProfileManager:
    def __init__(self, serial_manager: SerialManager, command_delay: float = 0.15):
        self.serial_manager = serial_manager
        self.command_delay = command_delay
        self.device_versions = {}  # Armazena versão de cada dispositivo
        
    def extract_device_version(self, device_id: str) -> str:
        """Extrai a versão do dispositivo usando a resposta armazenada"""
        try:
            if hasattr(self.serial_manager, 'device_responses'):
                response = self.serial_manager.device_responses.get(device_id, "")
                version_match = re.search(r'"V":"([^"]+)"', response)
                if version_match:
                    version = version_match.group(1)
                    self.device_versions[device_id] = version
                    return version
            return "unknown"
        except Exception as e:
            print(f"Erro ao extrair versão para {device_id}: {e}")
            return "unknown"
    
    def get_profile_for_version(self, version: str) -> List[str]:
        """Retorna perfil específico baseado na versão do firmware - SEM PREFIXOS"""
        
        if version.startswith("1.1.22"):
            # Perfil para versão 1.1.22 - COMANDOS DIRETOS SEM PREFIXOS
            return [
                "MODEL=ST4410G",
                "VERSION=1.1.22", 
                "PRG;;10;00#01;01#iot.datatem.com.br;02#datatem;03#datatem;04#;05#goldensat.stc.inf.br;06#10180;07#00;08#goldensat.stc.inf.br;09#10180;10#00;11#0;12#0;13#00;60#0;70#00;71#150;61#06;16#03;54#01",
                "PRG;;10;56#00;57#10",
                "PRG;;10;55#00;58#00;72#00;73#",
                "PRG;;10;25#;30#00;31#;32#;33#;34#",
                "PRG;;19;36#01;37#3.4;38#3.5",
                "PRG;;16;70#1;73#1;76#0;79#0;82#0;85#0",
                "PRG;;16;05#01;28#02",
                "PRG;;13;28#012B;39#0148;40#0132;74#0191;75#0192;76#0193;78#00A0;79#00A1;81#01A7",
                "PRG;;14;38#0137;71#008D;85#019A",
                "PRG;;11;00#01;01#51;02#52;03#50;04#62;05#60;06#00;07#00;08#00;09#00;10#00;11#00;12#00;13#00;14#00;40#00;41#00;42#00;43#00;44#00",
                "PRG;;11;45#00;46#00;47#00;60#3D;61#00;62#00;63#00;64#00;65#00;66#00;67#00",
                "PRG;;10;81#0080003F",
                "PRG;;12;00#01;01#51;02#52;03#50;04#62;05#60;06#00;07#00;08#00;09#00;10#00;11#00;12#00;13#00;14#00;40#00;41#00;42#00;43#00;44#00",
                "PRG;;12;45#00;46#00;47#00;60#3D;61#00;62#00;63#00;64#00;65#00;66#00;67#00",
                "PRG;;10;83#0080003F",
                "PRG;;10;80#ffffff;82#ffffff;97#01",
                "PRG;;25;01#19;02#01",
                "PRG;;25;61#00;62#02;63#1;69#1",
                "PRG;;25;71#;72#;73#;74#;75#;76#;77#;78#;79#;80#",
                "PRG;;27;04#02;05#00;06#00;07#5;08#01;09#01",
                "PRG;;28;00#10;01#300;02#1;03#2;04#300;05#6;06#180;07#07"
            ]
            
        elif version.startswith("1.1.27"):
            # Perfil para versão 1.1.27 - COMANDOS DIRETOS SEM PREFIXOS  
            return [
                "MODEL=ST4410G",
                "VERSION=1.1.27",
                "PRG;;10;00#01;01#iot.datatem.com.br;02#datatem;03#datatem;04#;05#goldensat.stc.inf.br;06#10180;07#00;08#goldensat.stc.inf.br;09#10180;10#00;11#0;12#0;13#00;60#0;70#00;71#150;61#06;16#03;54#01",
                "PRG;;10;56#00;57#10;14#01;15#http://agps.stdobrasil.com.br",  # AGPS extra
                "PRG;;10;55#00;58#00;72#00;73#",
                "PRG;;10;25#;30#00;31#;32#;33#;34#",
                "PRG;;19;00#00;01#0.06",  # DPA comando novo v1.1.27
                "PRG;;19;36#01;37#3.4;38#3.5",
                "PRG;;17;00#03;05#5;06#10;07#70;08#5;09#10;10#70",  # IGN comando novo v1.1.27
                "PRG;;16;70#1;73#1;76#0;79#0;82#0;85#0",
                "PRG;;16;00#04;01#0;05#01;06#0;26#03;28#02",  # RMC parâmetros diferentes v1.1.27
                "PRG;;13;00#0121;01#0122;02#011D;04#011F;23#01A4;24#01A5;28#012B;39#0148;40#0132;52#0011;74#0191;75#0192;76#0193;78#00A0;79#00A1;81#01A7",  # ALTCFG1 parâmetro extra
                "PRG;;14;38#0137;71#008D;85#019A",
                "PRG;;11;00#01;01#51;02#52;03#50;04#62;05#60;06#00;07#00;08#00;09#00;10#00;11#00;12#00;13#00;14#00;40#00;41#00;42#00;43#00;44#00",
                "PRG;;11;45#00;46#00;47#00;60#3D;61#00;62#00;63#00;64#00;65#00;66#00;67#00",
                "PRG;;10;81#0080003F",
                "PRG;;12;00#01;01#51;02#52;03#50;04#62;05#60;06#00;07#00;08#00;09#00;10#00;11#00;12#00;13#00;14#00;40#00;41#00;42#00;43#00;44#00",
                "PRG;;12;45#00;46#00;47#00;60#3D;61#00;62#00;63#00;64#00;65#00;66#00;67#00",
                "PRG;;10;83#0080003F",
                "PRG;;10;80#ffffff;82#ffffff;97#01",
                "PRG;;25;01#19;02#01",
                "PRG;;25;61#00;62#02;63#1;69#1",
                "PRG;;25;71#;72#;73#;74#;75#;76#;77#;78#;79#;80#",
                "PRG;;27;04#02;05#00;06#00;07#5;08#01;09#01",
                "PRG;;28;00#10;01#300;02#1;03#2;04#300;05#6;06#180;07#07"
            ]
        
        else:
            # Perfil genérico (fallback para versões desconhecidas)
            print(f"⚠️  Versão desconhecida: {version} - usando perfil v1.1.27")
            return self.get_profile_for_version("1.1.27")  # Usa o mais recente como padrão
    
    def customize_profile_for_device(self, profile_template: List[str], device_id: str) -> List[str]:
        """Personaliza o perfil substituindo ;; por ;DEVICE_ID;"""
        customized_profile = []
        
        for command in profile_template:
            if ";;" in command:
                # Substitui ;; por ;DEVICE_ID;
                customized_command = command.replace(";;", f";{device_id};")
                customized_profile.append(customized_command)
            else:
                customized_profile.append(command)
        
        return customized_profile
    
    def _send_single_command(self, port: str, command: str, delay: float, timeout: float) -> Tuple[bool, str, float]:
        """Envia um único comando e mede o tempo de resposta"""
        start_time = time.time()
        
        try:
            import serial
            ser = serial.Serial(port, self.serial_manager.baudrate, timeout=timeout)
            time.sleep(0.05)
            
            ser.reset_input_buffer()
            ser.reset_output_buffer()
            
            full_command = f'AT+ST="AT^{command}"\r\n'
            ser.write(full_command.encode())
            ser.flush()
            
            time.sleep(delay)
            response = ""
            cmd_start = time.time()
            
            while (time.time() - cmd_start) < timeout:
                if ser.in_waiting > 0:
                    data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
                    response += data
                    if 'OK' in response:
                        break
                time.sleep(0.02)
            
            ser.close()
            elapsed_time = time.time() - start_time
            
            success = 'OK' in response
            return success, response.strip(), elapsed_time
            
        except Exception as e:
            elapsed_time = time.time() - start_time
            return False, f"Erro: {e}", elapsed_time
    
    def send_command_with_adaptive_timing(self, port: str, command: str, max_retries: int = 2) -> Tuple[bool, str]:
        """Envia comando com timing adaptativo baseado na resposta do dispositivo"""
        
        for attempt in range(max_retries + 1):
            # Delay progressivo: 0.15s → 0.5s → 1.0s
            current_delay = self.command_delay * (1 + attempt * 2)
            current_timeout = 1.0 + (attempt * 1.0)  # 1.0s → 2.0s → 3.0s
            
            success, response, elapsed_time = self._send_single_command(port, command, current_delay, current_timeout)
            
            if success:
                # Se demorou mais que o esperado, logar para debug
                if elapsed_time > current_delay * 2:
                    print(f"    🐌 [{port}] Dispositivo lento detectado ({elapsed_time:.1f}s)")
                elif attempt > 0:
                    print(f"    ✅ [{port}] Sucesso na tentativa {attempt + 1}")
                return True, response
            
            elif attempt < max_retries:
                print(f"    🔄 [{port}] Retry {attempt + 1}/{max_retries} (delay: {current_delay:.1f}s)")
                time.sleep(0.2)  # Pausa entre tentativas
        
        return False, response
    
    def configure_device_thread(self, port: str, device_id: str) -> Dict[str, any]:
        """Configura um dispositivo em thread separada com perfil adaptativo"""
        print(f"\n🚀 [THREAD] Iniciando configuração {device_id} na porta {port}")
        start_time = time.time()
        
        # Detecta versão do dispositivo
        version = self.extract_device_version(device_id)
        print(f"📋 [{port}] Dispositivo {device_id} - Versão: {version}")
        
        # Carrega perfil específico para a versão
        profile_template = self.get_profile_for_version(version)
        profile_type = "v1.1.22" if version.startswith("1.1.22") else "v1.1.27"
        print(f"⚙️  [{port}] Usando perfil {profile_type} ({len([cmd for cmd in profile_template if 'PRG' in cmd])} comandos)")
        
        # Personaliza perfil com device_id
        customized_profile = self.customize_profile_for_device(profile_template, device_id)
        
        # Filtra apenas comandos PRG
        prg_commands = [cmd for cmd in customized_profile if "PRG" in cmd]
        
        success_count = 0
        total_commands = len(prg_commands)
        failed_commands = []
        retry_count = 0
        slow_device_detected = False
        
        for i, command in enumerate(prg_commands):
            print(f"📡 [{port}] [{i+1}/{total_commands}] {command[:50]}...")
            
            # USA O TIMING ADAPTATIVO AQUI
            success, response = self.send_command_with_adaptive_timing(port, command)
            
            if success:
                print(f"✅ [{port}] Comando {i+1} OK")
                success_count += 1
                
                # Detecta se houve retry (dispositivo lento)
                if "Sucesso na tentativa" in str(response):
                    retry_count += 1
                    if not slow_device_detected:
                        slow_device_detected = True
                        print(f"    🐌 [{port}] Dispositivo lento detectado - ajustando timing")
            else:
                print(f"❌ [{port}] Comando {i+1} FALHOU")
                print(f"    Resposta: {response}")
                failed_commands.append(f"Cmd {i+1}: {command[:30]}...")
        
        elapsed_time = time.time() - start_time
        success_rate = (success_count / total_commands) * 100 if total_commands > 0 else 0
        
        result = {
            'port': port,
            'device_id': device_id,
            'version': version,
            'profile_type': profile_type,
            'success_count': success_count,
            'total_commands': total_commands,
            'success_rate': success_rate,
            'elapsed_time': elapsed_time,
            'success': success_rate == 100.0,
            'failed_commands': failed_commands,
            'retry_count': retry_count,
            'slow_device': slow_device_detected
        }
        
        # Relatório final do dispositivo
        status_icon = "🐌" if slow_device_detected else "⚡"
        print(f"🏁 [{port}] {status_icon} Finalizado: {success_count}/{total_commands} em {elapsed_time:.1f}s")
        
        if retry_count > 0:
            print(f"    🔄 [{port}] Total de retries: {retry_count}")
        
        if failed_commands:
            print(f"⚠️ [{port}] Comandos que falharam:")
            for fail in failed_commands[:3]:  # Mostra só os 3 primeiros
                print(f"    • {fail}")
        
        return result
    
    def configure_all_devices_parallel(self) -> Dict[str, Dict]:
        """Configura todos os dispositivos SIMULTANEAMENTE com timing adaptativo"""
        print("🔥 MODO PARALELO ATIVADO! (Timing Adaptativo)\n")
        print(f"⚡ Configurações: Delay base={self.command_delay}s, Timing adaptativo habilitado")
        print("🧠 Sistema detecta automaticamente dispositivos lentos e ajusta timing")
        print("🎯 Cada dispositivo receberá perfil específico para sua versão\n")
        
        start_time = time.time()
        results = {}
        
        # Usa ThreadPoolExecutor para executar em paralelo
        with ThreadPoolExecutor(max_workers=len(self.serial_manager.device_map)) as executor:
            # Submete uma tarefa para cada dispositivo
            future_to_device = {
                executor.submit(self.configure_device_thread, port, device_id): (port, device_id)
                for port, device_id in self.serial_manager.device_map.items()
            }
            
            # Coleta os resultados conforme vão terminando
            for future in as_completed(future_to_device):
                port, device_id = future_to_device[future]
                try:
                    result = future.result()
                    results[f"{port} ({device_id})"] = result
                except Exception as exc:
                    print(f'❌ Dispositivo {port} ({device_id}) gerou exceção: {exc}')
                    results[f"{port} ({device_id})"] = {'success': False, 'error': str(exc)}
        
        total_time = time.time() - start_time
        print(f"\n⚡ CONFIGURAÇÃO PARALELA FINALIZADA em {total_time:.1f}s")
        
        return results

# Teste do modo paralelo
if __name__ == "__main__":
    print("🚀 CONFIGURADOR PARALELO - Timing Adaptativo")
    
    # Descobre dispositivos
    from serial_manager import SerialManager
    serial_mgr = SerialManager()
    devices = serial_mgr.discover_devices()
    
    if not devices:
        print("❌ Nenhum dispositivo encontrado!")
        exit()
    
    print(f"\n📋 Dispositivos encontrados: {len(devices)}")
    for port, device_id in devices.items():
        print(f"  • {port} → {device_id}")
    
    # Pergunta se quer prosseguir
    print(f"\n⚠️  Configurar TODOS os {len(devices)} dispositivos SIMULTANEAMENTE?")
    print("   🧠 Sistema com timing adaptativo - detecta dispositivos lentos automaticamente")
    print("   🎯 Perfis Adaptativos: v1.1.22 → 21 cmds | v1.1.27 → 23 cmds")
    confirm = input("   Confirma? (s/n): ").lower()
    
    if confirm == 's':
        # Configuração paralela
        profile_mgr = ProfileManager(serial_mgr, command_delay=0.15)
        results = profile_mgr.configure_all_devices_parallel()
        
        print(f"\n📊 === RELATÓRIO FINAL ===")
        for device_key, result in results.items():
            if isinstance(result, dict) and 'success' in result:
                profile_info = f"({result.get('profile_type', 'N/A')})"
                status_icon = "🐌" if result.get('slow_device', False) else "⚡"
                
                if result['success']:
                    print(f"✅ {device_key} {profile_info} {status_icon}: {result['success_count']}/{result['total_commands']} comandos ({result['elapsed_time']:.1f}s)")
                else:
                    print(f"❌ {device_key} {profile_info} {status_icon}: {result['success_count']}/{result['total_commands']} comandos ({result['elapsed_time']:.1f}s)")
                
                if result.get('retry_count', 0) > 0:
                    print(f"   🔄 Retries executados: {result['retry_count']}")
                    
                if result.get('failed_commands'):
                    print(f"   ⚠️ Falhas: {len(result['failed_commands'])} comandos")
            else:
                print(f"❌ {device_key}: ERRO")
    else:
        print("❌ Configuração cancelada.")
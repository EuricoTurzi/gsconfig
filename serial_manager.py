import serial
import serial.tools.list_ports
import time
import json
import re
from typing import Dict, List, Optional, Tuple

class SerialManager:
    def __init__(self, baudrate: int = 9600, timeout: float = 3.0):
        self.baudrate = baudrate
        self.timeout = timeout
        self.device_map: Dict[str, str] = {}  # COM_PORT -> DEVICE_ID
    
    def get_modem_ports(self) -> List[str]:
        """Retorna apenas portas que são Modems Quectel"""
        ports = serial.tools.list_ports.comports()
        modem_ports = []
        
        for port in ports:
            if "Modem" in port.description and "Quectel" in port.description:
                modem_ports.append(port.device)
        
        return modem_ports
    
    def extract_device_id(self, response: str) -> Optional[str]:
        """Extrai o ID do dispositivo do JSON retornado"""
        try:
            # Procura pelo padrão "I":"ID_DO_DISPOSITIVO"
            match = re.search(r'"I":"(\d+)"', response)
            if match:
                return match.group(1)
            return None
        except Exception as e:
            print(f"Erro ao extrair ID: {e}")
            return None
    
    def discover_devices(self) -> Dict[str, str]:
        """Descobre todos os dispositivos conectados e mapeia COM -> ID"""
        modem_ports = self.get_modem_ports()
        discovered_devices = {}
        
        print("=== Descobrindo Dispositivos ===")
        
        for port in modem_ports:
            try:
                print(f"Testando {port}...")
                ser = serial.Serial(port, self.baudrate, timeout=self.timeout)
                time.sleep(0.5)
                
                # Limpa buffers
                ser.reset_input_buffer()
                ser.reset_output_buffer()
                
                # Envia comando de identificação
                command = 'AT+ST="AT^$ReqJsonPk;No;1"\r\n'
                ser.write(command.encode())
                ser.flush()
                
                # Aguarda resposta
                time.sleep(1.0)
                response = ""
                start_time = time.time()
                
                while (time.time() - start_time) < self.timeout:
                    if ser.in_waiting > 0:
                        data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
                        response += data
                        if '$PST' in response:
                            break
                    time.sleep(0.1)
                
                ser.close()
                
                # Extrai o ID do dispositivo
                device_id = self.extract_device_id(response)
                
                if device_id:
                    discovered_devices[port] = device_id
                    # MODIFICAÇÃO AQUI - ARMAZENA RESPOSTA COMPLETA
                    if not hasattr(self, 'device_responses'):
                        self.device_responses = {}
                    self.device_responses[device_id] = response
                    # FIM DA MODIFICAÇÃO
                    print(f"✓ {port}: Device ID = {device_id}")
                else:
                    print(f"✗ {port}: Não foi possível extrair o ID")
                    
            except Exception as e:
                print(f"✗ {port}: Erro - {str(e)}")
        
        self.device_map = discovered_devices
        return discovered_devices
    
    def send_command(self, port: str, command: str) -> Optional[str]:
        """Envia um comando para uma porta específica"""
        try:
            ser = serial.Serial(port, self.baudrate, timeout=self.timeout)
            time.sleep(0.2)
            
            ser.reset_input_buffer()
            ser.reset_output_buffer()
            
            # Envia comando
            full_command = f'AT+ST="AT^{command}"\r\n'
            print(f"Enviando para {port}: {full_command.strip()}")
            ser.write(full_command.encode())
            ser.flush()
            
            # Aguarda resposta
            time.sleep(1.5)  # Delay de 1.5s como definido
            response = ""
            start_time = time.time()
            
            while (time.time() - start_time) < self.timeout:
                if ser.in_waiting > 0:
                    data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
                    response += data
                    if 'OK' in response or 'ERROR' in response:
                        break
                time.sleep(0.1)
            
            ser.close()
            print(f"Resposta: {response.strip()}")
            return response
            
        except Exception as e:
            print(f"Erro ao enviar comando para {port}: {e}")
            return None

# Teste da descoberta de dispositivos
if __name__ == "__main__":
    manager = SerialManager()
    devices = manager.discover_devices()
    
    print(f"\n=== Resumo dos Dispositivos Encontrados ===")
    for port, device_id in devices.items():
        print(f"{port} → {device_id}")
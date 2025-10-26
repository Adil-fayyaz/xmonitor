#!/usr/bin/env python3
"""
System Monitor & Info Tool - Enhanced GUI
Per uso personale su dispositivi propri
Compatibile con Kali Linux e Termux

Author: Adil Fayyaz
Instagram: @Infinityx_20257
GitHub: Adil-fayyaz
Email: adilfayyaz388@gmail.com
"""

import os
import sys
import platform
import socket
import subprocess
import json
import time
from datetime import datetime

# Cross-platform import
if platform.system() == 'Windows':
    try:
        import winreg
        WINDOWS_BT_AVAILABLE = True
    except:
        WINDOWS_BT_AVAILABLE = False
else:
    WINDOWS_BT_AVAILABLE = False

# Codici colore ANSI per interfaccia accattivante
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BLACK = '\033[30m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_BLUE = '\033[104m'
    CLEAR = '\033[2J'
    HOME = '\033[H'

def clear_screen():
    """Pulisce lo schermo"""
    print(Colors.CLEAR + Colors.HOME, end='')

def print_banner():
    """Banner ASCII art accattivante"""
    banner = f"""
{Colors.RED}{Colors.BOLD}
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║            ███████╗██╗   ██╗███████╗████████╗███████╗██╗    ║
    ║            ██╔════╝╚██╗ ██╔╝██╔════╝╚══██╔══╝██╔════╝██║    ║
    ║            ███████╗ ╚████╔╝ █████╗     ██║   █████╗  ██║    ║
    ║            ╚════██║  ╚██╔╝  ██╔══╝     ██║   ██╔══╝  ██║    ║
    ║            ███████║   ██║   ███████╗   ██║   ███████╗██║    ║
    ║            ╚══════╝   ╚═╝   ╚══════╝   ╚═╝   ╚══════╝╚═╝    ║
    ║                                                              ║
    ║                    ███╗   ███╗ ██████╗ ███╗   ██╗██████╗    ║
    ║                    ████╗ ████║██╔═══██╗████╗  ██║██╔══██╗   ║
    ║                    ██╔████╔██║██║   ██║██╔██╗ ██║██║  ██║   ║
    ║                    ██║╚██╔╝██║██║   ██║██║╚██╗██║██║  ██║   ║
    ║                    ██║ ╚═╝ ██║╚██████╔╝██║ ╚████║██████╔╝   ║
    ║                    ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚═════╝    ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
{Colors.RESET}
{Colors.CYAN}                    </> Author: Adil Fayyaz{Colors.RESET}
{Colors.CYAN}              Instagram: @Infinityx_20257 | GitHub: Adil-fayyaz{Colors.RESET}
{Colors.YELLOW}                    Email: adilfayyaz388@gmail.com{Colors.RESET}
{Colors.RED}    [!] Educational Use Only - Authorized Networks Only{Colors.RESET}
"""

    print(banner)
    print(f"{Colors.RED}{'='*70}{Colors.RESET}\n")

class SystemMonitor:
    def __init__(self):
        self.is_termux = 'com.termux' in os.environ.get('PREFIX', '')
        self.is_root = os.geteuid() == 0 if hasattr(os, 'geteuid') else False
        self.monitoring = False
        
    def get_system_info(self):
        """Raccoglie informazioni di sistema base"""
        info = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "hostname": socket.gethostname(),
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "is_termux": self.is_termux,
            "is_root": self.is_root
        }
        return info
    
    def get_network_info(self):
        """Raccoglie informazioni di rete"""
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            
            if self.is_termux:
                cmd = "ip addr show"
            else:
                cmd = "ip addr show" if os.path.exists("/sbin/ip") else "ifconfig"
            
            result = subprocess.run(cmd.split(), capture_output=True, text=True)
            interfaces = result.stdout
            
            return {
                "hostname": hostname,
                "local_ip": local_ip,
                "interfaces": interfaces
            }
        except Exception as e:
            return {"error": str(e)}
    
    def get_process_info(self):
        """Lista processi in esecuzione"""
        try:
            result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def get_disk_info(self):
        """Informazioni sui dischi"""
        try:
            result = subprocess.run(['df', '-h'], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def get_memory_info(self):
        """Informazioni sulla memoria"""
        try:
            result = subprocess.run(['free', '-h'], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def get_users_info(self):
        """Utenti connessi"""
        try:
            result = subprocess.run(['who'], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def get_cpu_info(self):
        """Informazioni dettagliate CPU"""
        try:
            cpu_info = {}
            result = subprocess.run(['uptime'], capture_output=True, text=True)
            cpu_info['uptime'] = result.stdout.strip()
            result = subprocess.run(['nproc'], capture_output=True, text=True)
            cpu_info['cores'] = result.stdout.strip()
            result = subprocess.run(['top', '-bn1'], capture_output=True, text=True)
            cpu_info['top_info'] = result.stdout
            return cpu_info
        except Exception as e:
            return {"error": str(e)}
    
    def get_wireless_info(self):
        """Informazioni interfacce wireless"""
        try:
            result = subprocess.run(['iwconfig'], capture_output=True, text=True)
            wireless_info = {"iwconfig": result.stdout}
            result = subprocess.run(['iw', 'dev'], capture_output=True, text=True)
            wireless_info['iw_dev'] = result.stdout
            return wireless_info
        except Exception as e:
            return {"error": str(e)}
    
    def get_connections_info(self):
        """Connessioni di rete attive"""
        try:
            result = subprocess.run(['ss', '-tunap'], capture_output=True, text=True)
            return result.stdout
        except:
            try:
                result = subprocess.run(['netstat', '-tunap'], capture_output=True, text=True)
                return result.stdout
            except Exception as e:
                return f"Errore: {str(e)}"
    
    def get_services_info(self):
        """Servizi in esecuzione"""
        try:
            if os.path.exists('/usr/bin/systemctl'):
                result = subprocess.run(['systemctl', 'list-units', '--type=service', '--state=running'], 
                                       capture_output=True, text=True)
                return result.stdout
            else:
                return "systemctl non disponibile"
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def get_logged_events(self, lines=50):
        """Eventi recenti dal sistema"""
        try:
            result = subprocess.run(['tail', f'-n{lines}', '/var/log/auth.log'], 
                                   capture_output=True, text=True)
            return result.stdout
        except:
            try:
                result = subprocess.run(['dmesg'], capture_output=True, text=True)
                return result.stdout
            except Exception as e:
                return f"Errore: {str(e)}"
    
    def get_io_stats(self):
        """Statistiche I/O disco"""
        try:
            result = subprocess.run(['iostat', '-x', '1', '2'], capture_output=True, text=True)
            return result.stdout
        except:
            try:
                result = subprocess.run(['cat', '/proc/diskstats'], capture_output=True, text=True)
                return result.stdout
            except Exception as e:
                return f"Errore: {str(e)}"
    
    def get_bluetooth_info(self):
        """Informazioni dispositivi Bluetooth (Cross-platform)"""
        try:
            bluetooth_info = {}
            
            # Windows
            if platform.system() == 'Windows':
                try:
                    if not WINDOWS_BT_AVAILABLE:
                        raise Exception("winreg module non disponibile")
                    key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Services\BTHPORT\Parameters\Devices")
                    devices = []
                    i = 0
                    while True:
                        try:
                            try:
                                name = winreg.EnumKey(key, i)
                                devices.append(name)
                                i += 1
                            except:
                                break
                        except:
                            break
                    bluetooth_info['adapter_status'] = "Windows Bluetooth Adapter"
                    bluetooth_info['registered_devices'] = f"{len(devices)} dispositivi registrati"
                except Exception as e:
                    bluetooth_info['error'] = f"Impossibile accedere: {str(e)}"
                
                # Cerca servizio Bluetooth Windows
                try:
                    result = subprocess.run(['sc', 'query', 'bthserv'], capture_output=True, text=True)
                    bluetooth_info['service_status'] = result.stdout
                except:
                    bluetooth_info['service_status'] = "Servizio non verificabile"
            
            # Linux/Kali
            else:
                # Controlla se ci sono adattatori Bluetooth
                try:
                    result = subprocess.run(['hciconfig'], capture_output=True, text=True)
                    bluetooth_info['adapters'] = result.stdout
                except:
                    bluetooth_info['adapters'] = "hciconfig non disponibile"
                
                # Informazioni da bluetoothctl
                try:
                    result = subprocess.run(['bluetoothctl', 'show'], capture_output=True, text=True)
                    bluetooth_info['bluetoothctl_info'] = result.stdout
                except:
                    bluetooth_info['bluetoothctl_info'] = "bluetoothctl non disponibile"
                
                # Controlla stato servizio Bluetooth
                try:
                    result = subprocess.run(['systemctl', 'status', 'bluetooth'], capture_output=True, text=True)
                    bluetooth_info['service_status'] = result.stdout
                except:
                    bluetooth_info['service_status'] = "Impossibile verificare stato servizio"
            
            return bluetooth_info
        except Exception as e:
            return {"error": str(e), "platform": platform.system()}
    
    def scan_bluetooth_devices(self):
        """Scansiona dispositivi Bluetooth nelle vicinanze (Cross-platform)"""
        try:
            # Windows
            if platform.system() == 'Windows':
                try:
                    result = subprocess.run(['powershell', '-Command', 
                        'Get-PnpDevice | Where-Object {$_.Class -eq "Bluetooth"} | Select-Object FriendlyName, Status, InstanceId'], 
                        capture_output=True, text=True, timeout=5)
                    return result.stdout if result.stdout else "Nessun dispositivo Bluetooth trovato"
                except:
                    return "Errore nel recupero dispositivi Bluetooth Windows"
            
            # Linux/Kali
            else:
                print(f"{Colors.YELLOW}Scanning Bluetooth devices... This may take 10-15 seconds{Colors.RESET}")
                try:
                    result = subprocess.run(['hcitool', 'scan'], capture_output=True, text=True, timeout=15)
                    return result.stdout
                except subprocess.TimeoutExpired:
                    return "Scan timeout - nessun dispositivo trovato o processo troppo lento"
                except:
                    # Fallback: usa bluetoothctl
                    try:
                        subprocess.run(['bluetoothctl', 'scan', 'on'], timeout=1)
                        result = subprocess.run(['bluetoothctl', 'devices'], capture_output=True, text=True)
                        return result.stdout
                    except:
                        return "Errore nel scan Bluetooth"
        except Exception as e:
            return f"Errore: {str(e)}"
    
    def display_menu(self):
        """Menu interattivo colorato"""
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'─'*70}{Colors.RESET}")
        print(f"{Colors.CYAN}{Colors.BOLD}                     MAIN MENU{Colors.RESET}")
        print(f"{Colors.CYAN}{Colors.BOLD}{'─'*70}{Colors.RESET}\n")
        
        menu_items = [
            (f"{Colors.GREEN}[1]{Colors.RESET}", "Informazioni Sistema", f"{Colors.GREEN}[9]{Colors.RESET}", "Connessioni Attive"),
            (f"{Colors.GREEN}[2]{Colors.RESET}", "Informazioni Rete", f"{Colors.GREEN}[10]{Colors.RESET}", "Servizi Attivi"),
            (f"{Colors.GREEN}[3]{Colors.RESET}", "Processi Attivi", f"{Colors.GREEN}[11]{Colors.RESET}", "Log Sistema"),
            (f"{Colors.GREEN}[4]{Colors.RESET}", "Utilizzo Dischi", f"{Colors.GREEN}[12]{Colors.RESET}", "Statistiche I/O"),
            (f"{Colors.GREEN}[5]{Colors.RESET}", "Utilizzo Memoria", f"{Colors.GREEN}[13]{Colors.RESET}", "Report Completo (JSON)"),
            (f"{Colors.GREEN}[6]{Colors.RESET}", "Utenti Connessi", f"{Colors.GREEN}[14]{Colors.RESET}", "Report Completo (Testo)"),
            (f"{Colors.GREEN}[7]{Colors.RESET}", "Info CPU Dettagliate", f"{Colors.GREEN}[15]{Colors.RESET}", "Monitoring Real-Time"),
            (f"{Colors.GREEN}[8]{Colors.RESET}", "Interfacce Wireless", f"{Colors.GREEN}[16]{Colors.RESET}", f"{Colors.BLUE}Dispositivi Bluetooth{Colors.RESET}"),
            (f"{Colors.GREEN}[0]{Colors.RESET}", f"{Colors.RED}Esci{Colors.RESET}", "", ""),
        ]
        
        for left_num, left_item, right_num, right_item in menu_items:
            print(f"    {left_num} {Colors.WHITE}{left_item:<30}{Colors.RESET} {right_num} {Colors.WHITE}{right_item}{Colors.RESET}")
        
        print(f"\n{Colors.CYAN}{Colors.BOLD}{'─'*70}{Colors.RESET}")
    
    def real_time_monitor(self):
        """Monitoring real-time sistema"""
        self.monitoring = True
        print(f"\n{Colors.RED}{Colors.BOLD}=== MONITORING REAL-TIME ==={Colors.RESET}")
        print(f"{Colors.YELLOW}Premi CTRL+C per fermare\n{Colors.RESET}")
        
        try:
            while self.monitoring:
                os.system('clear')
                print_banner()
                print(f"\n{Colors.CYAN}{Colors.BOLD}                  System Monitor - {datetime.now().strftime('%H:%M:%S')}{Colors.RESET}")
                print(f"{Colors.CYAN}{Colors.BOLD}{'─'*70}{Colors.RESET}\n")
                
                print(f"{Colors.GREEN}=== MEMORIA ==={Colors.RESET}")
                print(f"{Colors.WHITE}{self.get_memory_info()}{Colors.RESET}")
                
                print(f"\n{Colors.GREEN}=== CPU (TOP 10) ==={Colors.RESET}")
                try:
                    result = subprocess.run(['ps', 'aux', '--sort=-%cpu', '|', 'head', '-n', '11'], 
                                           capture_output=True, text=True, shell=True)
                    print(f"{Colors.WHITE}{result.stdout}{Colors.RESET}")
                except:
                    print(f"{Colors.RED}Errore nel recupero CPU{Colors.RESET}")
                
                print(f"\n{Colors.GREEN}=== UTILIZZO DISCHI ==={Colors.RESET}")
                print(f"{Colors.WHITE}{self.get_disk_info()}{Colors.RESET}")
                
                print(f"\n{Colors.YELLOW}Aggiornamento tra 2 secondi... (CTRL+C per uscire){Colors.RESET}")
                time.sleep(2)
        except KeyboardInterrupt:
            self.monitoring = False
            print(f"\n\n{Colors.RED}{Colors.BOLD}Monitoring fermato.{Colors.RESET}\n")
    
    def generate_full_report(self, format='text'):
        """Genera report completo"""
        print(f"\n{Colors.YELLOW}Generazione report in corso...{Colors.RESET}\n")
        report = {
            "system_info": self.get_system_info(),
            "network_info": self.get_network_info(),
            "disk_info": self.get_disk_info(),
            "memory_info": self.get_memory_info(),
            "users_info": self.get_users_info(),
            "cpu_info": self.get_cpu_info(),
            "wireless_info": self.get_wireless_info(),
            "connections": self.get_connections_info(),
            "services": self.get_services_info(),
            "bluetooth_info": self.get_bluetooth_info()
        }
        
        if format == 'json':
            return json.dumps(report, indent=2)
        else:
            text = "\n=== REPORT SISTEMA ===\n\n"
            text += "--- Informazioni Sistema ---\n"
            for k, v in report['system_info'].items():
                text += f"{k}: {v}\n"
            text += "\n--- Informazioni Rete ---\n"
            text += str(report['network_info']) + "\n"
            text += "\n--- Utilizzo Dischi ---\n"
            text += report['disk_info'] + "\n"
            text += "\n--- Utilizzo Memoria ---\n"
            text += report['memory_info'] + "\n"
            text += "\n--- Utenti Connessi ---\n"
            text += report['users_info'] + "\n"
            return text
    
    def run(self):
        """Esegue il tool in modalità interattiva"""
        clear_screen()
        print_banner()
        
        while True:
            self.display_menu()
            try:
                print(f"\n{Colors.CYAN}╔═> {Colors.RESET}", end='')
                choice = input().strip()
                
                if choice == '1':
                    info = self.get_system_info()
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== INFORMAZIONI SISTEMA ==={Colors.RESET}")
                    for key, value in info.items():
                        print(f"{Colors.CYAN}{key}:{Colors.RESET} {Colors.WHITE}{value}{Colors.RESET}")
                
                elif choice == '2':
                    info = self.get_network_info()
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== INFORMAZIONI RETE ==={Colors.RESET}")
                    for key, value in info.items():
                        print(f"\n{Colors.CYAN}{key}:{Colors.RESET}")
                        print(f"{Colors.WHITE}{value}{Colors.RESET}")
                
                elif choice == '3':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== PROCESSI ATTIVI ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_process_info()}{Colors.RESET}")
                
                elif choice == '4':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== UTILIZZO DISCHI ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_disk_info()}{Colors.RESET}")
                
                elif choice == '5':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== UTILIZZO MEMORIA ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_memory_info()}{Colors.RESET}")
                
                elif choice == '6':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== UTENTI CONNESSI ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_users_info()}{Colors.RESET}")
                
                elif choice == '7':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== INFO CPU DETTAGLIATE ==={Colors.RESET}")
                    info = self.get_cpu_info()
                    for key, value in info.items():
                        print(f"\n{Colors.CYAN}{key.upper()}:{Colors.RESET}")
                        print(f"{Colors.WHITE}{value}{Colors.RESET}")
                
                elif choice == '8':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== INTERFACCE WIRELESS ==={Colors.RESET}")
                    info = self.get_wireless_info()
                    for key, value in info.items():
                        print(f"\n{Colors.CYAN}--- {key} ---{Colors.RESET}")
                        print(f"{Colors.WHITE}{value}{Colors.RESET}")
                
                elif choice == '16':
                    print(f"\n{Colors.BLUE}{Colors.BOLD}=== DISPOSITIVI BLUETOOTH ==={Colors.RESET}")
                    info = self.get_bluetooth_info()
                    for key, value in info.items():
                        print(f"\n{Colors.CYAN}{Colors.BOLD}--- {key.upper()} ---{Colors.RESET}")
                        print(f"{Colors.WHITE}{value}{Colors.RESET}")
                    print(f"\n{Colors.YELLOW}Vuoi eseguire una scansione Bluetooth? (s/n): {Colors.RESET}", end='')
                    scan_choice = input().strip().lower()
                    if scan_choice == 's':
                        print(f"\n{Colors.CYAN}Eseguendo scansione Bluetooth...{Colors.RESET}")
                        devices = self.scan_bluetooth_devices()
                        print(f"\n{Colors.GREEN}=== DISPOSITIVI TROVATI ==={Colors.RESET}")
                        print(f"{Colors.WHITE}{devices}{Colors.RESET}")
                
                elif choice == '9':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== CONNESSIONI ATTIVE ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_connections_info()}{Colors.RESET}")
                
                elif choice == '10':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== SERVIZI ATTIVI ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_services_info()}{Colors.RESET}")
                
                elif choice == '11':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== LOG SISTEMA ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_logged_events()}{Colors.RESET}")
                
                elif choice == '12':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== STATISTICHE I/O ==={Colors.RESET}")
                    print(f"{Colors.WHITE}{self.get_io_stats()}{Colors.RESET}")
                
                elif choice == '13':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== REPORT COMPLETO (JSON) ==={Colors.RESET}")
                    report = self.generate_full_report('json')
                    print(f"{Colors.WHITE}{report}{Colors.RESET}")
                    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                    with open(filename, 'w') as f:
                        f.write(report)
                    print(f"\n{Colors.GREEN}Report salvato in: {filename}{Colors.RESET}")
                
                elif choice == '14':
                    print(f"\n{Colors.GREEN}{Colors.BOLD}=== REPORT COMPLETO ==={Colors.RESET}")
                    report = self.generate_full_report('text')
                    print(f"{Colors.WHITE}{report}{Colors.RESET}")
                    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(filename, 'w') as f:
                        f.write(report)
                    print(f"\n{Colors.GREEN}Report salvato in: {filename}{Colors.RESET}")
                
                elif choice == '15':
                    self.real_time_monitor()
                
                elif choice == '0':
                    print(f"\n{Colors.RED}{Colors.BOLD}Arrivederci!{Colors.RESET}\n")
                    print(f"{Colors.CYAN}Repository: https://github.com/Adil-fayyaz/xmonitor{Colors.RESET}")
                    print(f"{Colors.CYAN}Instagram: @Infinityx_20257{Colors.RESET}\n")
                    break
                
                else:
                    print(f"\n{Colors.RED}Opzione non valida!{Colors.RESET}")
                
                print(f"\n{Colors.YELLOW}Premi INVIO per continuare...{Colors.RESET}")
                input()
                
            except KeyboardInterrupt:
                print(f"\n\n{Colors.RED}{Colors.BOLD}Interrotto dall'utente. Arrivederci!{Colors.RESET}")
                break
            except Exception as e:
                print(f"\n{Colors.RED}Errore: {str(e)}{Colors.RESET}")

if __name__ == "__main__":
    monitor = SystemMonitor()
    monitor.run()


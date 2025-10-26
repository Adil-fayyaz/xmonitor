# Anteprima Interfaccia System Monitor

## Banner Iniziale

```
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
                    </> Author: Adil Fayyaz
              Instagram: @Infinityx_20257 | GitHub: Adil-fayyaz
                    Email: adilfayyaz388@gmail.com
    [!] Educational Use Only - Authorized Networks Only
```

## Menu Principale

```
──────────────────────────────────────────────────────────────────
                     MAIN MENU
──────────────────────────────────────────────────────────────────

    [1]  Informazioni Sistema           [9]  Connessioni Attive
    [2]  Informazioni Rete             [10] Servizi Attivi
    [3]  Processi Attivi               [11] Log Sistema
    [4]  Utilizzo Dischi               [12] Statistiche I/O
    [5]  Utilizzo Memoria              [13] Report Completo (JSON)
    [6]  Utenti Connessi               [14] Report Completo (Testo)
    [7]  Info CPU Dettagliate          [15] Monitoring Real-Time
    [8]  Interfacce Wireless           [16] Dispositivi Bluetooth
    [0]  Esci
──────────────────────────────────────────────────────────────────

╔═> 
```

## Output Esempio - Opzione [16] Bluetooth

```
=== DISPOSITIVI BLUETOOTH ===

--- ADAPTERS ---
hci0:   Type: Primary  Bus: USB
        BD Address: 00:1B:66:XX:XX:XX  ACL MTU: 1021:8  SCO MTU: 64:1
        UP RUNNING
        RX bytes:1234 acl:0 sco:0 events:234 errors:0
        TX bytes:5678 acl:0 sco:0 commands:12 errors:0

--- DEVICES ---
Scanning ...
        00:12:34:56:78:90   iPhone 13 Pro
        00:11:22:33:44:55   Samsung Galaxy S21
        00:AA:BB:CC:DD:EE   MacBook Air

--- BLUETOOTHCTL_INFO ---
Controller 00:1B:66:XX:XX:XX
        Address: 00:1B:66:XX:XX:XX
        Alias: kali-laptop
        Name: kali-laptop

--- SERVICE_STATUS ---
● bluetooth.service - Bluetooth service
   Loaded: loaded (/lib/systemd/system/bluetooth.service; enabled)
   Active: active (running) since Mon 2024-01-15 10:30:45 CET

Vuoi eseguire una scansione Bluetooth? (s/n): s
Eseguendo scansione Bluetooth...

=== DISPOSITIVI TROVATI ===
Scanning for 10 seconds...
    00:12:34:56:78:90   iPhone 13 Pro
    00:11:22:33:44:55   Samsung Galaxy S21  
    00:AA:BB:CC:DD:EE   MacBook Air
```

## Colori Utilizzati

- **Rosso** - Errori e uscite
- **Verde** - Titoli sezioni
- **Cyan** - Sottotitoli
- **Giallo** - Avvisi e prompt
- **Blu** - Bluetooth (evidenziato)
- **Bianco** - Contenuto principale

## Caratteristiche

✅ Banner ASCII accattivante  
✅ Menu colorato interattivo  
✅ 16 funzionalità di monitoraggio  
✅ Monitoring real-time  
✅ Report JSON/Testo  
✅ Bluetooth scanning  
✅ Compatibile Kali Linux


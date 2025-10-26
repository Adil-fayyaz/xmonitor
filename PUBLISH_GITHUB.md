# Come Pubblicare su GitHub

## Metodo Rapido

### 1. Crea il Repository
- Vai su: https://github.com/new
- Nome repository: `xmonitor`
- Descrizione: `Advanced System Monitor Tool for Kali Linux`
- Pubblica come: **Public** o **Private**
- **NON** selezionare "Add a README file"
- Clicca "Create repository"

### 2. Pubblica il Codice

**Opzione A - HTTPS (Consigliato):**
```bash
cd Xmonitor
git push -u origin main
```

**Opzione B - SSH:**
```bash
git remote set-url origin git@github.com:Adil-fayyaz/xmonitor.git
git push -u origin main
```

### 3. Verifica
- Visita: https://github.com/Adil-fayyaz/xmonitor
- Dovresti vedere tutti i file caricati

## Comandi Alternativi

Se hai problemi, prova:

```bash
# Verifica configurazione
git remote -v

# Aggiorna branch
git branch -M main

# Forza push (solo se hai capito cosa fa)
git push -f origin main
```

## Problemi Comuni

**Errore: "Repository not found"**
- Il repository non esiste ancora → Crea su GitHub.com

**Errore: "Authentication failed"**
- Configura credenziali: git config --global user.name "Adil-fayyaz"
- Usa Personal Access Token invece di password

**Errore: "Permission denied"**
- Verifica di essere loggato con l'account giusto
- Usa SSH keys o Personal Access Token


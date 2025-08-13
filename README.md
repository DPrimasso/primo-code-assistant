# Primo Code Assistant

Un assistente AI per la creazione e gestione di progetti software, progettato per semplificare l'inizializzazione di nuovi progetti e la generazione di codice.

## 🚀 Caratteristiche

- **💬 Chat Interattiva**: Interfaccia conversazionale in italiano naturale
- **🤖 Intelligenza Artificiale**: Capisce le tue richieste e le esegue automaticamente
- **Template di Progetto**: Template predefiniti per Python, web app, e altri tipi di progetto
- **Generazione di Codice**: Pattern per generare classi, funzioni e strutture comuni
- **Gestione Progetti**: Creazione e organizzazione automatica di nuovi progetti
- **CLI Intuitiva**: Interfaccia a riga di comando semplice e potente

## 📦 Installazione

```bash
# Clona il repository
git clone <repository-url>
cd primo-code-assistant

# Installa le dipendenze
pip install -r requirements.txt

# Rendi eseguibile lo script principale
chmod +x primo.py
```

## 🛠️ Utilizzo

### 💬 **Modalità Chat Interattiva (Raccomandata)**

```bash
# Avvia la chat interattiva
./primo.py chat

# Oppure con make
make chat
```

Nella chat puoi scrivere in italiano naturale:
- **"crea progetto python mio-progetto"**
- **"genera codice classe"**
- **"cerca file .py"**
- **"lista template"**

### 🖥️ **Modalità CLI Tradizionale**

```bash
# Progetto Python
./primo.py init python my-awesome-project

# Progetto Web
./primo.py init web my-webapp

# Con variabili personalizzate
./primo.py init python my-project --vars AUTHOR="Il Tuo Nome" DESCRIPTION="Descrizione del progetto"
```

### Listare i template disponibili

```bash
./primo.py list-templates
```

### Generare codice da pattern

```bash
# Genera una classe Python
./primo.py generate python_class --vars CLASS_NAME="User" DESCRIPTION="User model" --output user.py

# Genera una funzione Python
./primo.py generate python_function --vars FUNCTION_NAME="calculate_total" PARAMS="items" BODY="return sum(item.price for item in items)" RETURN_VALUE="total"
```

### Cercare file

```bash
# Cerca file Python
./primo.py search "test" --types .py

# Cerca in una directory specifica
./primo.py search "config" --dir src/
```

## 🏗️ Struttura del Progetto

```
primo-code-assistant/
├── src/                    # Codice sorgente principale
│   ├── __init__.py
│   ├── core.py            # Funzionalità core
│   └── cli.py             # Interfaccia CLI
├── templates/              # Template di progetto
│   ├── python/            # Template per progetti Python
│   └── web/               # Template per progetti web
├── docs/                   # Documentazione
├── examples/               # Esempi di utilizzo
├── tests/                  # Test unitari
├── primo.py               # Script principale
├── requirements.txt        # Dipendenze Python
└── README.md              # Questo file
```

## 🎯 Template Disponibili

### Python
- Struttura progetto completa
- Requirements.txt con dipendenze comuni
- .gitignore appropriato
- Main.py con struttura base

### Web
- Frontend React con Vite
- Backend Flask
- Package.json e requirements.txt
- Struttura frontend/backend separata

## 🔧 Sviluppo

### Aggiungere un nuovo template

1. Crea una nuova cartella in `templates/`
2. Aggiungi i file del template con variabili `{{VARIABLE_NAME}}`
3. Le variabili disponibili sono:
   - `PROJECT_NAME`: Nome del progetto
   - `PROJECT_NAME_LOWER`: Nome in minuscolo
   - `PROJECT_NAME_UPPER`: Nome in maiuscolo
   - Variabili personalizzate passate con `--vars`

### Aggiungere un nuovo pattern di codice

```python
from src.core import code_generator

code_generator.add_pattern(
    "my_pattern",
    "def {{FUNCTION_NAME}}():\n    {{BODY}}",
    "Description of the pattern"
)
```

## 🧪 Test

```bash
# Esegui tutti i test
pytest

# Esegui test con coverage
pytest --cov=src

# Formatta il codice
black src/

# Controlla la qualità del codice
flake8 src/
```

## 📝 Licenza

MIT License - vedi il file LICENSE per i dettagli.

## 🤝 Contributi

I contributi sono benvenuti! Per favore:

1. Fai un fork del progetto
2. Crea un branch per la tua feature
3. Committa le modifiche
4. Fai push al branch
5. Apri una Pull Request

## 📞 Supporto

Per domande o problemi, apri una issue su GitHub o contatta l'autore.

---

**Autore**: Daniele Primasso  
**Versione**: 1.0.0

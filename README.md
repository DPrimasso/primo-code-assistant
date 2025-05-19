# Primo Code Assistant

Questo progetto utilizza le API di OpenAI per fornire supporto di codice in tempo reale. È progettato per aiutare gli sviluppatori a generare codici, risolvere problemi e migliorare la produttività.

## Struttura del Progetto

- **main.py**: Script principale che gestisce le interazioni con le API di OpenAI.
- **portfolio**: Contiene un'applicazione web basata su Vue.js per mostrare vari progetti.
  - **src**: Contiene i componenti Vue, risorse statiche e stili.
  - **node_modules**: Dipendenze del progetto gestite con npm.
- **assets**: Include immagini e documenti come il CV.

## Requisiti Tecnici

- Python 3.x
- Node.js e npm
- API key di OpenAI

## Installazione

1. **Clona il repository**
   ```bash
   git clone <repository-url>
   ```

2. **Installa le dipendenze Python**
   Assicurati di avere un ambiente virtuale attivo, poi:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura le variabili d'ambiente**
   Modifica il file `.env` con la tua chiave API di OpenAI.
   
    ```plaintext
    OPENAI_API_KEY=your_api_key_here
    ```

4. **Installa le dipendenze del portfolio**
   ```bash
   cd portfolio
   npm install
   ```

## Utilizzo

1. **Esegui il server di sviluppo per il portfolio**
   ```bash
   npm run serve
   ```

2. **Esegui lo script principale**
   ```bash
   python main.py
   ```

## Contributi

Contributi sono i benvenuti. Si prega di fare un fork del repository e inviare una pull request per la revisione.

## Licenza

Questo progetto è concesso in licenza sotto la Licenza MIT.

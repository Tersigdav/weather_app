# Weather App (CLI)

Semplice applicazione a riga di comando in Python per consultare il meteo
di una o più città, utilizzando l'API pubblica di [Open-Meteo](https://open-meteo.com/).

## Funzionalità

- Chiamata API reale per ottenere il meteo corrente.
- Gestione degli errori:
  - errori di rete (timeout, connessione)
  - errori API (status code non 200, risposta malformata)
  - città non trovata
- Funzionalità avanzata:
  - caching in memoria per evitare richieste duplicate ravvicinate.
  - supporto a più città in un singolo comando.
- Test automatici (con `pytest` o `python -m pytest`):
  - test della cache
  - test del client API (con mocking delle chiamate HTTP)
- Documentazione di base:
  - commenti nel codice
  - questo file README

## Installazione

```bash
python -m venv .venv
source .venv/bin/activate  # su Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install pytest


# Rimuovi Duplicati da File BibTeX

Questi script aiutano a rimuovere entry duplicate dai file `.bib` utilizzati in LaTeX, mantenendo solo la prima occorrenza di ogni citation key.

## File inclusi

1. **`remove_bib_duplicates_simple.py`** - Versione semplice e veloce
2. **`remove_bib_duplicates.py`** - Versione avanzata con più opzioni
3. **`test_references.bib`** - File di esempio per testare gli script

## Uso Rapido

### Script Semplice
```bash
python3 remove_bib_duplicates_simple.py references.bib
```

Questo creerà un file `references_clean.bib` senza duplicati.

### Con file di output personalizzato:
```bash
python3 remove_bib_duplicates_simple.py references.bib output_clean.bib
```

## Uso Avanzato

### Script Avanzato
```bash
python3 remove_bib_duplicates.py references.bib
```

### Opzioni disponibili:
```bash
# Specifica file di output
python3 remove_bib_duplicates.py references.bib -o clean_references.bib

# Sovrascrivi il file originale (crea automaticamente un backup)
python3 remove_bib_duplicates.py references.bib --overwrite

# Mostra aiuto
python3 remove_bib_duplicates.py --help
```

## Caratteristiche

### Script Semplice
- ✅ Veloce e diretto
- ✅ Ideale per file .bib ben formattati
- ✅ Mostra conteggio duplicati rimossi
- ✅ Usa regex ottimizzata per performance

### Script Avanzato
- ✅ Gestione robusta di file .bib complessi
- ✅ Bilanciamento automatico delle parentesi graffe
- ✅ Statistiche dettagliate
- ✅ Opzione backup automatico
- ✅ Gestione errori completa
- ✅ Interfaccia a riga di comando completa

## Come Funziona

Gli script identificano le entry BibTeX duplicate basandosi sulla **citation key** (la chiave dopo `@tipo{`). 

Esempio:
```bibtex
@article{smith2023federated,  ← citation key
  title={...},
  ...
}

@article{smith2023federated,  ← DUPLICATO (stessa citation key)
  title={...},
  ...
}
```

Viene mantenuta solo la **prima occorrenza** e rimosse tutte le successive.

## Test

Per testare gli script:

```bash
# Testa lo script semplice
python3 remove_bib_duplicates_simple.py test_references.bib

# Testa lo script avanzato  
python3 remove_bib_duplicates.py test_references.bib -o test_clean.bib
```

Il file `test_references.bib` contiene deliberatamente alcuni duplicati per dimostrare il funzionamento.

## Requisiti

- Python 3.6+
- Moduli standard: `re`, `argparse`, `os`, `collections`

## Note Importanti

1. **Backup**: Lo script avanzato crea automaticamente un backup quando usi `--overwrite`
2. **Encoding**: Gli script supportano UTF-8 per caratteri speciali
3. **Format**: Funziona con tutti i tipi di entry BibTeX (`@article`, `@book`, `@inproceedings`, ecc.)
4. **Case-insensitive**: I tipi di entry sono trattati in modo case-insensitive

## Esempi di Output

```
Processando: references.bib
DUPLICATO trovato: smith2023federated - mantengo la prima occorrenza
DUPLICATO trovato: wang2022blockchain - mantengo la prima occorrenza

--- STATISTICHE ---
Entry originali: 6
Entry uniche: 4
Duplicati rimossi: 2
Percentuale duplicati: 33.3%

✅ Processo completato con successo!
```
#!/usr/bin/env python3
"""
Script per rimuovere duplicati da un file references.bib
Mantiene solo la prima occorrenza di ogni entry basandosi sulla citation key
"""

import re
import argparse
import os
from collections import OrderedDict


def parse_bib_file(file_path):
    """
    Parsa il file .bib e estrae tutte le entry
    
    Returns:
        OrderedDict: {citation_key: full_entry_text}
    """
    entries = OrderedDict()
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern per trovare le entry BibTeX
    # Cerca @tipo{chiave, ... } con gestione delle parentesi graffe annidate
    pattern = r'@(\w+)\s*{\s*([^,\s}]+)\s*,(.*?)(?=@\w+\s*{|$)'
    
    # Trova tutte le entry
    matches = re.finditer(pattern, content, re.DOTALL | re.IGNORECASE)
    
    for match in matches:
        entry_type = match.group(1)
        citation_key = match.group(2).strip()
        entry_body = match.group(3).strip()
        
        # Ricostruisce l'entry completa
        full_entry = f"@{entry_type}{{{citation_key},{entry_body}"
        
        # Bilancia le parentesi graffe
        full_entry = balance_braces(full_entry, content, match.end())
        
        # Se la chiave non è già presente, la aggiunge
        if citation_key not in entries:
            entries[citation_key] = full_entry.strip()
        else:
            print(f"DUPLICATO trovato: {citation_key} - mantengo la prima occorrenza")
    
    return entries


def balance_braces(entry_text, full_content, start_pos):
    """
    Bilancia le parentesi graffe per assicurarsi di catturare l'entry completa
    """
    brace_count = 0
    i = start_pos - len(entry_text)
    
    # Conta le parentesi graffe nell'entry già estratta
    for char in entry_text:
        if char == '{':
            brace_count += 1
        elif char == '}':
            brace_count -= 1
    
    # Se le parentesi sono già bilanciate, restituisce l'entry
    if brace_count == 0:
        return entry_text
    
    # Altrimenti continua a leggere dal file fino a bilanciare
    while i < len(full_content) and brace_count > 0:
        char = full_content[i]
        entry_text += char
        if char == '{':
            brace_count += 1
        elif char == '}':
            brace_count -= 1
        i += 1
    
    return entry_text


def write_cleaned_bib(entries, output_path):
    """
    Scrive le entry pulite in un nuovo file
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        for citation_key, entry in entries.items():
            f.write(entry + '\n\n')
    
    print(f"File pulito salvato in: {output_path}")


def get_statistics(original_file, cleaned_entries):
    """
    Mostra statistiche sui duplicati rimossi
    """
    with open(original_file, 'r', encoding='utf-8') as f:
        original_content = f.read()
    
    # Conta il numero totale di entry nel file originale
    original_count = len(re.findall(r'@\w+\s*{', original_content, re.IGNORECASE))
    cleaned_count = len(cleaned_entries)
    duplicates_removed = original_count - cleaned_count
    
    print(f"\n--- STATISTICHE ---")
    print(f"Entry originali: {original_count}")
    print(f"Entry uniche: {cleaned_count}")
    print(f"Duplicati rimossi: {duplicates_removed}")
    
    if duplicates_removed > 0:
        percentage = (duplicates_removed / original_count) * 100
        print(f"Percentuale duplicati: {percentage:.1f}%")


def main():
    parser = argparse.ArgumentParser(
        description='Rimuove duplicati da un file references.bib basandosi sulla citation key'
    )
    parser.add_argument('input_file', help='File .bib di input')
    parser.add_argument('-o', '--output', help='File .bib di output (default: input_file_clean.bib)')
    parser.add_argument('--overwrite', action='store_true', 
                       help='Sovrascrivi il file originale invece di crearne uno nuovo')
    
    args = parser.parse_args()
    
    # Verifica che il file di input esista
    if not os.path.exists(args.input_file):
        print(f"ERRORE: Il file {args.input_file} non esiste!")
        return 1
    
    # Determina il file di output
    if args.overwrite:
        output_file = args.input_file
        # Crea un backup
        backup_file = args.input_file + '.backup'
        print(f"Creando backup in: {backup_file}")
        with open(args.input_file, 'r') as src, open(backup_file, 'w') as dst:
            dst.write(src.read())
    elif args.output:
        output_file = args.output
    else:
        base, ext = os.path.splitext(args.input_file)
        output_file = f"{base}_clean{ext}"
    
    print(f"Processando: {args.input_file}")
    
    try:
        # Parsa il file e rimuovi duplicati
        entries = parse_bib_file(args.input_file)
        
        # Scrive il file pulito
        write_cleaned_bib(entries, output_file)
        
        # Mostra statistiche
        get_statistics(args.input_file, entries)
        
        print(f"\n✅ Processo completato con successo!")
        
    except Exception as e:
        print(f"ERRORE durante il processamento: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
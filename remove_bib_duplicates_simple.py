#!/usr/bin/env python3
"""
Versione semplificata per rimuovere duplicati da references.bib
Usa un approccio più diretto per file .bib ben formattati
"""

import re


def clean_bib_file(input_file, output_file=None):
    """
    Rimuove duplicati da un file .bib mantenendo la prima occorrenza
    
    Args:
        input_file (str): Path del file .bib di input
        output_file (str, optional): Path del file di output. Se None, usa input_clean.bib
    """
    if output_file is None:
        output_file = input_file.replace('.bib', '_clean.bib')
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Trova tutte le entry BibTeX
    entries = {}
    seen_keys = set()
    
    # Pattern migliorato per catturare entry complete
    pattern = r'(@\w+\s*{\s*[^,\s}]+\s*,.*?})\s*(?=@|\Z)'
    matches = re.finditer(pattern, content, re.DOTALL | re.IGNORECASE)
    
    duplicates_count = 0
    
    for match in matches:
        entry = match.group(1).strip()
        
        # Estrae la citation key
        key_match = re.search(r'@\w+\s*{\s*([^,\s}]+)', entry)
        if key_match:
            citation_key = key_match.group(1).strip()
            
            if citation_key not in seen_keys:
                entries[citation_key] = entry
                seen_keys.add(citation_key)
            else:
                print(f"Duplicato rimosso: {citation_key}")
                duplicates_count += 1
    
    # Scrive il file pulito
    with open(output_file, 'w', encoding='utf-8') as f:
        for entry in entries.values():
            f.write(entry + '\n\n')
    
    print(f"\nRisultati:")
    print(f"- Entry uniche: {len(entries)}")
    print(f"- Duplicati rimossi: {duplicates_count}")
    print(f"- File salvato in: {output_file}")


# Esempio di utilizzo
if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Uso: python3 remove_bib_duplicates_simple.py <file.bib> [output.bib]")
        print("Esempio: python3 remove_bib_duplicates_simple.py references.bib")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        clean_bib_file(input_file, output_file)
        print("✅ Pulizia completata!")
    except Exception as e:
        print(f"❌ Errore: {e}")
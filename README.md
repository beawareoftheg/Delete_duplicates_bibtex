# BibTeX Duplicate Remover

These scripts help remove duplicate entries from `.bib` files used in LaTeX, keeping only the first occurrence of each citation key.

## Included Files

1. **`remove_bib_duplicates_simple.py`** - Simple and fast version
2. **`remove_bib_duplicates.py`** - Advanced version with more options
3. **`test_references.bib`** - Example file to test the scripts

## Quick Usage

### Simple Script
```bash
python3 remove_bib_duplicates_simple.py references.bib
```

This will create a `references_clean.bib` file without duplicates.

### With custom output file:
```bash
python3 remove_bib_duplicates_simple.py references.bib output_clean.bib
```

## Advanced Usage

### Advanced Script
```bash
python3 remove_bib_duplicates.py references.bib
```

### Available options:
```bash
# Specify output file
python3 remove_bib_duplicates.py references.bib -o clean_references.bib

# Overwrite original file (automatically creates backup)
python3 remove_bib_duplicates.py references.bib --overwrite

# Show help
python3 remove_bib_duplicates.py references.bib --help
```

## How It Works

The scripts identify duplicate BibTeX entries based on the **citation key** (the key after `@type{`). 

Example:
```bibtex
@article{smith2023federated,  ← citation key
  title={...},
  ...
}

@article{smith2023federated,  ← DUPLICATE (same citation key)
  title={...},
  ...
}
```

Only the **first occurrence** is kept, and all subsequent ones are removed.

## Testing

To test the scripts:

```bash
# Test simple script
python3 remove_bib_duplicates_simple.py test_references.bib

# Test advanced script  
python3 remove_bib_duplicates.py test_references.bib -o test_clean.bib
```

The `test_references.bib` file deliberately contains some duplicates to demonstrate functionality.

## Requirements

- Python 3.6+
- Standard modules: `re`, `argparse`, `os`, `collections`

## Important Notes

1. **Backup**: The advanced script automatically creates a backup when using `--overwrite`
2. **Encoding**: Scripts support UTF-8 for special characters
3. **Format**: Works with all BibTeX entry types (`@article`, `@book`, `@inproceedings`, etc.)
4. **Case-insensitive**: Entry types are treated case-insensitively

## Example Output

```
Processing: references.bib
DUPLICATE found: smith2023federated - keeping first occurrence
DUPLICATE found: wang2022blockchain - keeping first occurrence

--- STATISTICS ---
Original entries: 6
Unique entries: 4
Duplicates removed: 2
Duplicate percentage: 33.3%

✅ Process completed successfully!
```

## License

This project is open source. Feel free to use, modify, and distribute as needed.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests to improve the functionality of these scripts.

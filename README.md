# CTI Sharing Research Reproduction (Python)

This project operationalizes the reproduction work already documented in Duy's Excel files.

## What the script does

- Reconstructs the seven entries in published Table 1.
- Reconstructs the four published expert groups and total of 40 in Table 2.
- Preserves all 35 entries in the original Table 3 and keeps the 34-entry cleaned copy separate.
- Audits the secondary coding of eight quotations: 16 retained assignments, two excluded candidates, and one context-only quotation.
- Calculates code frequencies and the 6 / 3 / 1 comparison across ten framework factors.
- Exports CSV tables, PNG charts, a JSON validation report, and a text run summary.

## Important research-integrity boundary

The original article reports interviews/discussions with 40 cybersecurity professionals, but the supplied project does not contain the interview transcripts. This Python workflow therefore does **not** recreate the authors' original interview analysis. It reconstructs published descriptive outputs and processes Duy's documented secondary deductive coding of eight quotations published in the article. Do not describe the 16 code assignments as the original authors' coding results.

## Requirements

- Python 3.10+
- pandas
- openpyxl
- matplotlib

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python reproduce_cti.py
```

Outputs are written to `output/`.

## Input workbook provenance

The `input/` directory contains copies of the workbooks supplied in `DT132_Reproduction.zip`. The source article is Abraham, Bélanger & Daultrey (2025), *Promoting research on cyber threat intelligence sharing in ecosystems*, Journal of Cybersecurity, DOI: 10.1093/cybsec/tyaf016.

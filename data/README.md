# Local input data

Experimental data are not included. Put authorized inputs in this directory, or set `PROTEIN_EXC_DATA_DIR` to an absolute external directory before starting Jupyter. Data files and research outputs are ignored by Git. Do not force-add them.

## Shared excipient lookup: `excipients.csv`

Required columns: `Molecule,SMILES`.

Use one unique name per molecule, matching `Excipient1` and `Excipient2` exactly. Supply reviewed SMILES with the intended protonation and stereochemistry. Unknown molecules or invalid SMILES raise an error. The complete table defines the descriptor catalog. A zero-concentration component still requires a valid molecule name; use the same component name twice for a single-component formulation and apportion concentration consistently.

## Protein embedding model

`proteins.csv` requires `Protein,Sequence,Buffer HET`:

- `Protein`: unique identifier matching the experimental table, e.g. HEWL, TMT or AFT.
- `Sequence`: nonempty uppercase amino-acid sequence. Select the intended chain/construct explicitly. U, Z, O and B are mapped to X by the encoder preprocessing.
- `Buffer HET`: measured buffer hydrophobic exposure temperature in degrees C. This is private experimental input, including for the test protein.

`protein-excipient-data.csv` requires:

```text
Protein,Excipient1,Concentration1,Excipient2,Concentration2,HET avg
```

Concentrations are component molar concentrations; `HET avg` is in degrees C. The target is `HET avg - Buffer HET`. Provide at least one training protein and rows for the selected test protein. Do not use the test set for hyperparameter selection.

## HEWL descriptor model

`HEWL-Excipient.csv` requires:

```text
Excipient1,Concentration1,Excipient2,Concentration2,HET avg
```

All rows must refer to the same protein and consistent assay conditions. Concentrations are molar and HET is in degrees C.

## PPV descriptor model

`PPV-Excipient.csv` requires:

```text
Excipient1,Concentration1,Excipient2,Concentration2,State,Temperature,Virus Stock Titer avg,Virus Stock Titer std,LRV avg
```

Supported states: `Dried`, `Liquid`. Supported temperatures: 4 and 60 degrees C. Use consistent assay units for stock-titer means and standard deviations; preserve the original assay definition of LRV. Each descriptor model requires at least 14 complete rows for its 70/15/15 split. This minimum is a runtime constraint, not a sufficient statistical sample size.

CSV column names are case-sensitive. Values must be finite, concentrations nonnegative, and assay uncertainties nonnegative. Experimental replicates or related formulations should be grouped when designing independent validation studies.

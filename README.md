# Protein–excipient stability prediction

Machine learning workflows by Praveen Muralikrishnan for relating protein sequence representations and excipient chemistry to macromolecular stability. The code combines pretrained protein embeddings, molecular fingerprints and physicochemical descriptors with supervised regression.

## Workflows

| Notebook | Inputs and model | Prediction |
| --- | --- | --- |
| `codes/protein-exc-ml.ipynb` | Frozen ProtT5 sequence embeddings; 1,024-bit radius-2 Morgan fingerprints and concentrations for two excipient components; three-branch PyTorch MLP | Change in hydrophobic exposure temperature (HET) relative to the protein's buffer baseline |
| `codes/descriptor-model.ipynb` | Concentration-weighted RDKit descriptors; random forest; SHAP interpretation | HEWL hydrophobic exposure temperature |
| `codes/PPV-descriptor-model.ipynb` | Concentration-weighted descriptors, formulation state, temperature and stock-titer features; random forest | PPV log reduction value (LRV) |

The embedding model uses a pretrained encoder; this project implements the downstream feature combination and regression workflow, rather than training a protein language model. HEWL and PPV use separate descriptor models and different response variables.

## Setup

Use Python 3.11 in a dedicated environment:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/check_notebooks.py
python -m jupyterlab
```

Open a notebook under `codes/`, select the environment's Python kernel, and run its cells in order. The repository supports launching Jupyter from its root or from `codes/`.

Supply your own experimental CSV files and reviewed sequence/SMILES tables using [the input specification](data/README.md). Experimental data, buffer measurements, trained models and saved research outputs are not distributed. Training requires those local inputs; the static notebook check works without them.

The embedding notebook downloads `Rostlab/prot_t5_xl_half_uniref50-enc` on first use. GPU execution is recommended; CPU execution uses full precision and can be slow and memory intensive. The descriptor notebooks do not download language-model weights. Molecule identities come from a local reviewed SMILES table rather than live name lookups.

## Evaluation and reproducibility

- The embedding notebook holds out all rows of one protein (default identifier `TMT`). Set `PROTEIN_EXC_TEST_PROTEIN` to another identifier before starting the kernel. Buffer HET for the held-out protein is a required measured covariate; the workflow does not predict that baseline.
- Random-forest notebooks use 20 seeded 70/15/15 random row splits and report MAE and R². These splits assess interpolation within the supplied dataset. They do not establish transfer to unseen proteins, excipients or experimental batches.
- Descriptor scaling and correlation filtering use the supplied excipient catalog, without response values. The catalog is treated as fixed domain information; redesign preprocessing within each training fold for a strictly inductive unseen-excipient benchmark.
- Molecular concentrations must use a consistent convention. Features are `c1*d1 + c2*d2`; the two concentrations are additive, including when both component names are identical.
- Seeds are set for Python, NumPy and PyTorch. Record the input hashes, package versions, model revision, split indices and hardware for each study. Exact GPU determinism and a fully locked environment are not guaranteed by the dependency ranges.

No benchmark scores or validated generalization claims are supplied with this code release. The notebooks require evaluation on an appropriate authorized dataset before use for formulation decisions.

## Repository layout

```text
codes/            Three modeling notebooks, with no saved outputs
data/README.md    Input schemas and local-data instructions
docs/references.md
scripts/check_notebooks.py
requirements.txt
LICENSE
```

## Attribution and license

See [references and acknowledgments](docs/references.md) for ProtT5, RDKit and SHAP. Project code is available under the MIT license. Third-party packages, pretrained weights and user-supplied data retain their own terms.

# References and acknowledgments

- Protein encoder: [Rostlab ProtT5-XL-UniRef50 encoder model card](https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc). The notebook uses its pretrained tokenizer and encoder with residue-only mean pooling. Credit the model authors when using these embeddings; follow the paper citation linked from the model card.
- Molecular descriptors and Morgan fingerprints: [RDKit](https://www.rdkit.org/). Record the installed RDKit release because descriptor definitions and available descriptors can change.
- Tree-model explanation: [SHAP TreeExplainer](https://shap.readthedocs.io/en/latest/generated/shap.TreeExplainer.html). SHAP values describe the fitted model; they do not establish causal excipient effects.

The author contribution represented here is the downstream modeling workflow combining protein representations, excipient chemistry and formulation conditions for stability prediction. Pretrained language-model development and third-party library algorithms are credited to their respective authors. Experimental datasets and their associated attribution are not distributed with this repository.

# MPRL-MDA

MPRL-MDA studies binary miRNA-drug association prediction. The full dataset contains 3,138 miRNAs, 1,051 drugs, and 22,109 positive associations. The common comparison subset contains 2,089 miRNAs, 737 drugs, and 16,552 positive associations.

This release candidate contains selected entity encoders, pair representation and prediction components, data readers, training helpers, the frozen split manifest, and the model's formal seed-level results. It does not include a complete model implementation or an end-to-end training command. The current public component scope cannot independently reproduce the reported predictions.

The full dataset was evaluated with random, miRNA-cold, drug-cold, strict-cold, and scaffold-cold protocols using seeds 60–84. The common subset was evaluated with random splits using the same 25 seeds. The archived main-model metrics are in `results/`.

The exact entity and frozen split tables are withheld pending permission to redistribute the assembled data. See `data/DATA_ACCESS.md`; a hash manifest is not a substitute for the files. Obtain ncRNADrug data from its source. RNA-FM and `DeepChem/ChemBERTa-77M-MLM` weights must be obtained from their providers. See `requirements.txt` for dependencies.

Contact: wxz0607m@gmail.com.

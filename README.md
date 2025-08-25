## :page_facing_up: Description
This repository provides tools and scripts for constructing feature models from browser fingerprint datasets. It brings together resources and utilities developed as part of two research projects, offering a general-purpose toolkit for extracting, merging, and analyzing feature models based on large-scale collections of browser fingerprints.

---

**FP2FM** is a Python-based toolkit for extracting, merging, and analyzing feature models from large-scale browser fingerprint datasets.  
It is associated with the following academic contributions:
- **MADWEB 2025** ([DOI](https://dx.doi.org/10.14722/madweb.2025.23017), [HAL](https://hal.science/hal-04949268v1), [madweb.work](https://madweb.work/)): "BrowserFM: A Feature Model-based Approach to Browser Fingerprint Analysis"
- **SPLC 2024** ([DOI](https://doi.org/10.1145/3646548.3672591), [HAL](https://hal.science/hal-04622269), [2024.splc.net](https://2024.splc.net/)): "Taming the Variability of Browser Fingerprints"

---

### :floppy_disk: Datasets

- **Taming the Variability of Browser Fingerprints Dataset** ([Zenodo](https://zenodo.org/records/11519529))  
  Contains 22,773 browser fingerprints generated on a single machine via Docker, as well as the corresponding feature models already computed.  
  DOI: [10.5281/zenodo.11519529](https://zenodo.org/records/11519529)

- **BrowserFM Dataset** ([Zenodo](https://zenodo.org/records/11519529), [Direct Download](https://s.42l.fr/BrowserFM))  
  Contains 89,486 browser fingerprints generated via Docker on two different machines (44,752 and 44,734 fingerprints respectively), as well as the corresponding feature models already computed (with and without UUIDs, browser information, and system information).

---

### :triangular_ruler: Pipeline Overview

Below is a schematic overview of the typical workflow:

```
Raw fingerprints (.json)
        │
        ▼
tree_builder_anytree.py
        │
        ▼
Feature trees (.pkl, one per batch)
        │
        ▼
merge_fm.py
        │
        ▼
Merged feature model (merged_tree.pkl)
        │
        ├───────────────┬───────────────┬───────────────┐
        ▼               ▼               ▼               ▼
print_tree.py   count_features.py   max_depth.py   remove_origin.py
```

---

## :books: Documentation

### :open_file_folder: Repository Structure

```
./
├── src/
│   ├── tree_builder_anytree.py   # Build feature trees from fingerprints
│   ├── merge_fm.py               # Merge feature trees into a single model
│   ├── print_tree.py             # Print a feature model
│   ├── count_features.py         # Count features and leaves in a model
│   ├── remove_origin.py          # Remove UUID/origin metadata
│   ├── runall.sh                 # Parallel batch processing (tmux)
├── requirements.txt              # Python dependencies
├── .gitignore                    # Ignore datasets, venv, etc.
├── CITATION.cff                  # Citation file (see below)
├── LICENSE                       # AGPL-3.0 License
└── README.md                     # This file
```

### :rocket: Getting Started
#### :wrench: Requirements
- Python 3
- Python virtual environment (`venv`)

For running multiple instances together with the `runall.sh` script, you will also need:
- Tmux
- Bash

#### :package: Installation

1. Clone the repository and enter the directory:
   ```sh
   git clone https://github.com/username/BrowserFM.git
   cd BrowserFM
   ```

2. Create and activate a Python virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the necessary packages:
   ```sh
   pip install -r requirements.txt
   ```

#### :floppy_disk: Dataset

1. Unzip the `dataset.zip` file, which has the following structure:
   ```
   dataset/
   ├── FeatureModel/
   │   ├── fm_browser_fingerprint.pkl
   │   ├── fm_browser_fingerprint_without_uuid.pkl
   │   ├── fm_browserinformation.pkl
   │   └── fm_systeminfo.pkl
   └── fingerprints/
       ├── *.json
       └── ...
   ```
   - `FeatureModel`: Contains the feature models
     - `fm_browser_fingerprint.pkl`: Feature model of browser fingerprint (35,857 features)
     - `fm_browser_fingerprint_without_uuid.pkl`: Same, without UUID metadata
     - `fm_browserinformation.pkl`: Feature model of browser information (version, headless, etc)
     - `fm_systeminfo.pkl`: Feature model of system information (CPU, BIOS version, etc)
   - `fingerprints`: Contains the 89,486 fingerprints

2. To build the dataset from the fingerprints to the feature model, copy the `fingerprints` folder to the folder containing the Python scripts (replace the existing `fingerprints` folder if needed). You can also experiment with a smaller subset of fingerprints.

#### :microscope: Usage

##### Building Feature Trees

This section describes how to build and merge feature trees into a single feature model.

###### Single Thread

> Building the feature model from 89,486 fingerprints in a single thread takes a couple of days.

```sh
python3 src/tree_builder_anytree.py fingerprints fp_feature_tree
```
- `fingerprints`: Folder containing all the fingerprint `.json` files
- `fp_feature_tree` (without extension): Output prefix for the merged feature tree

The structure of the fingerprints folder should be:
```
fingerprints/
├── 0a0a0f4f-c7e0-4953-b39a-10ab8b66059a.json
├── 0a0ab27f-0119-42e0-989c-27866db3af91.json
├── ...
```

###### Multiple Threads

> Building 89,486 feature trees with 24 threads on a Ryzen 9 5900x takes approximately 2 hours and 20 minutes.

To split the fingerprints for parallel processing, organize them into numbered folders:
```
fingerprints/
├── 1/
│   ├── ...json
├── 2/
│   ├── ...json
└── 3/
    ├── ...json
```

1. Start a new tmux session:
   ```sh
   tmux new -t my-instance
   ```

2. Run the shell script with the number of folders N:
   ```sh
   bash src/runall.sh 3
   ```

3. After completion, `.pkl` files will be in `./fingerprints`.

4. Merge all feature trees:
   ```sh
   python3 src/merge_fm.py fingerprints merged_tree.pkl
   ```

##### Useful Scripts

- Print the feature model:
  ```sh
  python3 src/print_tree.py merged_tree.pkl
  ```

- Count the number of features:
  ```sh
  python3 src/count_features.py merged_tree.pkl
  ```

- Remove UUID from the feature model:
  ```sh
  python3 src/remove_origin.py merged_tree.pkl merged_tree_without_uuid.pkl
  ```

---

### :bookmark: Citation

If you use this software or dataset, please cite our work:

**For MADWEB 2025 ([DOI](https://dx.doi.org/10.14722/madweb.2025.23017), [HAL](https://hal.science/hal-04949268v1)):**
```
@inproceedings{huyghe2025browserfm,
  title={BrowserFM: A Feature Model-based Approach to Browser Fingerprint Analysis},
  author={Huyghe, Maxime and Quinton, Cl{\'e}ment and Rudametkin, Walter},
  booktitle={MADWeb 2025-Workshop on Measurements, Attacks, and Defenses for the Web},
  pages={1--10},
  year={2025},
  doi={10.14722/madweb.2025.23017},
  url={https://hal.science/hal-04949268v1}
}
```

**For SPLC 2024 ([DOI](https://doi.org/10.1145/3646548.3672591), [HAL](https://hal.science/hal-04622269)):**
```
@inproceedings{huyghe2024taming,
  title        = {Taming the Variability of Browser Fingerprints},
  author       = {Huyghe, Maxime and Quinton, Cl{\'e}ment and Rudametkin, Walter},
  year         = 2024,
  booktitle    = {Proceedings of the 28th ACM International Systems and Software Product Line Conference},
  pages        = {66--71},
  doi          = {10.1145/3646548.3672591},
  url          = {https://hal.science/hal-04622269}
}
```

A machine-readable citation file is available in `CITATION.cff`.

---

### :busts_in_silhouette: Authors & Contact

- Maxime Huyghe ([ORCID](https://orcid.org/0009-0006-8582-0017), [Website](https://mhuyghe.fr))
- Clément Quinton ([ORCID](https://orcid.org/0000-0003-3203-6107), [Website](https://clementquinton.github.io/))
- Walter Rudametkin ([ORCID](https://orcid.org/0000-0003-2903-7600), [Website](https://rudametw.github.io/))

For questions, suggestions, or collaborations, please open an issue or contact the authors by email.

---

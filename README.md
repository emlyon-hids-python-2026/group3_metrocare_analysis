# MetroCare - Emergency Room Analysis

Final group project of the Python Programming course (emlyon business school, HIDS 2026).

MetroCare Community Hospital used to consolidate and analyse its emergency room data by hand in Excel,
which was slow and caused errors. This project automates the work with Python: it combines the 3 data files,
answers the questions of the teams, draws the graphs and exports the results.

**Web app:** https://metrocare-group3.streamlit.app/

## Key results

| Question | Answer |
|---|---|
| Number of visits | 9,216 |
| Visits per gender | Male 4,705 / Female 4,487 / Not communicated 24 |
| Top 3 departments | General Practice 1,840 / Orthopedics 995 / Physiotherapy 276 |
| Average satisfaction | 9.98 out of 20 |
| Average waiting time | 35.26 (assumed to be minutes) |

**Limits of the data:**
- 5,400 visits have no department, so they are not counted in the department results.
- Only 2,517 visits have a satisfaction score. The average is based on these visits only.

## Requirements

- [Git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/), which installs Python 3.14 and the packages
- [VS Code](https://code.visualstudio.com/) (recommended)

## Installation

```bash
git clone https://github.com/emlyon-hids-python-2026/group3_metrocare_analysis.git
cd group3_metrocare_analysis
uv sync
```

## Get the data

The data is not stored on GitHub. This script downloads the 3 files into the `data/` folder:

```bash
cd scripts && uv run download_data.py && cd ..
```

| File | Content |
|---|---|
| `HospitalER-Part1.csv` | Emergency room visits, part 1 (6,539 rows) |
| `HospitalER-Part2.csv` | Emergency room visits, part 2 (2,677 rows) |
| `Mapping_Table_Hospital.xlsx` | Gender codes (M, F, NC) and their description |

## Usage

Run the scripts from the project folder, in this order:

```bash
uv run scripts/01_consolidation.py
uv run scripts/02_analysis.py
uv run scripts/03_graphs.py
```

| Script | What it does | Result |
|---|---|---|
| `01_consolidation.py` | Combines the 3 files into one table | `data/hospital_consolidated.xlsx` |
| `02_analysis.py` | Answers the technical and business questions | `data/hospital_analysis.xlsx` |
| `03_graphs.py` | Draws the 2 graphs | PNG files in `data/graphs/` and a "Graphs" sheet in `data/hospital_analysis.xlsx` |

## The pipeline

```text
HospitalER-Part1.csv ─┐
                      ├─ concat ─┐
HospitalER-Part2.csv ─┘          ├─ merge on patient_gender ─> consolidated table ─> analysis, graphs, export
Mapping_Table_Hospital.xlsx ─────┘
```

## The web app

The app does the same analysis without writing any code:

1. Open the link at the top of this page.
2. Upload the 3 data files.
3. Read the key figures and the graphs.
4. Download the results in Excel.

To run it on your own computer:

```bash
uv run streamlit run app/app.py
```

## Project structure

```text
group3_metrocare_analysis/
├── app/
│   └── app.py                 # Streamlit web app
├── data/                      # Data and results (not on GitHub)
├── notebooks/                 # Empty: the project uses scripts
├── scripts/
│   ├── download_data.py       # Downloads the 3 data files
│   ├── 01_consolidation.py    # Objective 1
│   ├── 02_analysis.py         # Objectives 2 and 4
│   ├── 03_graphs.py           # Objectives 3 and 4
│   └── demo.py                # Checks that the project runs
├── pyproject.toml             # Project packages
├── uv.lock                    # Exact package versions
└── README.md
```

## Authors

Group 3:

- Christian EL Khoury: project setup, consolidation, web app and README
- Hemza Hammouche: technical and business analysis, and project presentation
- Samuel Kant: graphs

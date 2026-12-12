# --- Objective 3: graphs -------------------------------------------------------
# import Path from pathlib
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# create function for creating and saving bar charts
def save_bar_chart(series: pd.Series, title: str, path: Path) -> Path:
    """Save a bar chart of `series` as a PNG file."""
    fig, ax = plt.subplots()
    series.plot.bar(ax=ax, title=title, rot=0)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


# create a function for creating and saving histograms grouped by admission status
def save_histogram_by_admission(
    df: pd.DataFrame, column: str, title: str, path: Path
) -> Path:
    """Save the distribution of `column` grouped by admission status for patients as a PNG file."""
    fig, ax = plt.subplots()
    df.groupby("patient_admin_flag")[column].plot.hist(
        ax=ax, bins=40, alpha=0.5, density=True, legend=True
    )
    ax.set_title(title)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


# create a new function to save pictures used for the analysis and importing it
def make_graphs(df: pd.DataFrame, output_dir: Path) -> list[Path]:
    """Create the 2 graphs of Objective 3 and return their paths."""
    output_dir.mkdir(parents=True, exist_ok=True)
    return [
        save_bar_chart(
            df["patient_gender"].value_counts(),
            "Number of Visits per gender",
            output_dir / "patients_per_gender.png",
        ),
        save_bar_chart(
            df["department_referral"].value_counts(),
            "Number of Visits per department",
            output_dir / "patients_per_department.png",
        ),
        save_histogram_by_admission(
            df,
            "patient_waittime",
            "Distribution of Admitted Patients by waiting times",
            output_dir / "waiting_times_distribution.png",
        ),
    ]

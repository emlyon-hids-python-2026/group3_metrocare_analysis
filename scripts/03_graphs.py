# --- Objective 3: graphs -------------------------------------------------------
# import Path from pathlib
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as XLImage


# create function for creating and saving bar charts
def save_bar_chart(series: pd.Series, title: str, path: Path, rot: int = 0) -> Path:
    """Save a bar chart of `series` as a PNG file."""
    fig, ax = plt.subplots()
    series.plot.bar(ax=ax, title=title, rot=rot)
    if rot:
        ax.set_xticklabels(ax.get_xticklabels(), ha="right")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


# create a function for creating and saving histograms grouped by admission status
# def save_histogram_by_admission(
#     df: pd.DataFrame, column: str, title: str, path: Path
# ) -> Path:
#     """Save the distribution of `column` grouped by admission status as a PNG file."""
#     is_admitted = df["patient_admin_flag"].astype(bool)
#     not_admitted = df.loc[~is_admitted, column]
#     admitted = df.loc[is_admitted, column]

#     fig, ax = plt.subplots(figsize=(9, 5))
#     # 3-minute bins (10-12, 13-15, ..., 58-60) so every bin covers exactly 3 integer values
#     bins = list(range(10, 62, 3))
#     ax.hist(
#         [not_admitted, admitted],
#         bins=bins,
#         label=["Not Admitted", "Admitted"],
#         rwidth=0.8,
#     )
#     ax.set_title(title, pad=28)
#     ax.set_xlabel("Waiting Time (minutes)")
#     ax.set_ylabel("Number of Patients")
#     ax.set_xticks(range(10, 65, 5))
#     ax.legend(
#         loc="upper center",
#         bbox_to_anchor=(0.5, 1.09),
#         ncol=2,
#         frameon=False,
#     )
#     ax.grid(axis="y", linestyle="--", alpha=0.4)
#     fig.savefig(path, bbox_inches="tight")
#     plt.close(fig)
#     return path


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
            rot=45,
        ),
        # save_histogram_by_admission(
        #     df,
        #     "patient_waittime",
        #     "Distribution of Admitted Patients by waiting times",
        #     output_dir / "waiting_times_distribution.png",
        # ),
    ]


def add_graphs_to_excel(
    excel_path: Path, graph_paths: list[Path], sheet_name: str = "Graphs"
) -> None:
    """Add graph images to `sheet_name` in `excel_path`, replacing only that sheet if it exists."""
    if excel_path.exists():
        wb = load_workbook(excel_path)
        if sheet_name in wb.sheetnames:
            del wb[sheet_name]
        ws = wb.create_sheet(title=sheet_name)
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name

    row = 2
    for graph_path in graph_paths:
        img = XLImage(str(graph_path))
        ws.add_image(img, f"B{row}")
        row += int(img.height // 18) + 3

    wb.save(excel_path)


def main() -> None:
    """Load the consolidated hospital dataset, generate Objective 3 graphs, and add them to Excel."""
    df_hospital = pd.read_excel("data/hospital_consolidated.xlsx")
    graph_paths = make_graphs(df_hospital, Path("data/graphs"))
    for graph_path in graph_paths:
        print("Saved:", graph_path)

    excel_path = Path("data/hospital_analysis.xlsx")
    add_graphs_to_excel(excel_path, graph_paths, sheet_name="Graphs")
    print(f"Updated sheet 'Graphs' in {excel_path}")


if __name__ == "__main__":
    main()

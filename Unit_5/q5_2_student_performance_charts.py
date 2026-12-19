# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "student_performance.csv"
BAR_CHART_PATH = BASE_DIR / "subject_averages_bar.png"
PIE_CHART_PATH = BASE_DIR / "grade_distribution_pie.png"
HIST_CHART_PATH = BASE_DIR / "percentage_histogram.png"

SUBJECTS = ["Mathematics", "Python", "DSA", "DBMS", "AI_ML"]


def assign_grade(pct: float) -> str:
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 55:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def build_student_dataframe() -> pd.DataFrame:
    """Create a structured DataFrame of 24 students across 5 subjects."""
    records = [
        ("RU-25-10901", "Aarav Sharma", 88, 92, 85, 84, 90),
        ("RU-25-10902", "Ananya Verma", 91, 89, 93, 87, 94),
        ("RU-25-10903", "Rohan Patel", 74, 78, 70, 76, 72),
        ("RU-25-10904", "Priya Nair", 82, 85, 80, 79, 84),
        ("RU-25-10905", "Kabir Singh", 61, 66, 58, 63, 60),
        ("RU-25-10906", "Sneha Gupta", 79, 84, 77, 81, 83),
        ("RU-25-10907", "Aditya Joshi", 52, 59, 48, 55, 51),
        ("RU-25-10908", "Ishita Roy", 86, 90, 88, 82, 89),
        ("RU-25-10412", "Bittu Kumar", 89, 94, 90, 86, 92),
        ("RU-25-10910", "Vikram Rao", 44, 49, 41, 46, 45),
        ("RU-25-10911", "Meera Iyer", 73, 75, 72, 78, 74),
        ("RU-25-10912", "Siddharth Das", 68, 71, 65, 69, 70),
        ("RU-25-10913", "Karan Malhotra", 35, 39, 32, 38, 36),
        ("RU-25-10914", "Divya Menon", 95, 96, 92, 91, 94),
        ("RU-25-10915", "Arjun Tiwari", 57, 62, 54, 60, 58),
        ("RU-25-10916", "Pooja Kulkarni", 76, 80, 75, 74, 78),
        ("RU-25-10917", "Harsh Vardhan", 64, 68, 62, 65, 67),
        ("RU-25-10918", "Neha Agarwal", 83, 87, 81, 85, 86),
        ("RU-25-10919", "Yashwant Sinha", 47, 52, 45, 49, 48),
        ("RU-25-10920", "Tanvi Deshmukh", 72, 77, 74, 71, 76),
        ("RU-25-10921", "Manish Yadav", 38, 41, 34, 37, 35),
        ("RU-25-10922", "Riya Chatterjee", 90, 91, 89, 88, 93),
        ("RU-25-10923", "Deepak Mishra", 59, 63, 56, 61, 60),
        ("RU-25-10924", "Simran Kaur", 77, 82, 79, 80, 81),
    ]
    df = pd.DataFrame(records, columns=["Roll_No", "Name", *SUBJECTS])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100)) * 100.0
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def save_subject_bar_chart(df: pd.DataFrame) -> None:
    """(a) Colored Bar Chart comparing average marks per subject with value labels."""
    subject_means = df[SUBJECTS].mean()
    class_avg = float(subject_means.mean())

    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
    colors = ["#2563EB", "#0EA5E9", "#10B981", "#F59E0B", "#8B5CF6"]
    bars = ax.bar(SUBJECTS, subject_means.values, color=colors, width=0.56, edgecolor="#1E293B", linewidth=0.9)

    ax.axhline(class_avg, color="#DC2626", linestyle="--", linewidth=1.4, zorder=2, label=f"Overall Mean ({class_avg:.1f})")
    for bar, val in zip(bars, subject_means.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1.5,
            f"{val:.1f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            color="#0F172A",
            zorder=5,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.92),
        )

    ax.set_title("Average Marks per Subject (24 Students)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Subjects", fontsize=11)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(BAR_CHART_PATH, dpi=300)
    plt.close(fig)


def save_grade_pie_chart(df: pd.DataFrame) -> None:
    """(b) Pie Chart showing percentage grade distribution with exploded top slice."""
    grade_order = ["A", "B", "C", "D", "F"]
    counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
    counts = counts[counts > 0]

    top_idx = int(counts.values.argmax())
    explode = [0.10 if i == top_idx else 0.02 for i in range(len(counts))]
    palette = ["#16A34A", "#2563EB", "#F59E0B", "#F97316", "#DC2626"][: len(counts)]

    fig, ax = plt.subplots(figsize=(8, 6), dpi=300)
    wedges, _, autotexts = ax.pie(
        counts.values,
        explode=explode,
        labels=[f"Grade {g} ({c})" for g, c in zip(counts.index, counts.values)],
        autopct="%1.1f%%",
        startangle=135,
        colors=palette,
        shadow=True,
        textprops={"fontsize": 10},
    )
    for at in autotexts:
        at.set_color("white")
        at.set_fontweight("bold")

    ax.set_title("Student Grade Distribution (%)", fontsize=14, fontweight="bold", pad=12)
    ax.legend(wedges, [f"Grade {g}: {c} student(s)" for g, c in zip(counts.index, counts.values)],
              title="Grades", loc="lower left", bbox_to_anchor=(0.88, 0.02))
    fig.tight_layout()
    fig.savefig(PIE_CHART_PATH, dpi=300)
    plt.close(fig)


def save_percentage_histogram(df: pd.DataFrame) -> None:
    """(c) Histogram showing distribution of overall percentages."""
    mean_pct = float(df["Percentage"].mean())

    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
    ax.hist(df["Percentage"], bins=[30, 40, 50, 60, 70, 80, 90, 100],
            color="#0284C7", edgecolor="#0F172A", alpha=0.85, rwidth=0.9, label="Students")
    ax.axvline(mean_pct, color="#DC2626", linestyle="--", linewidth=1.8, label=f"Class Mean ({mean_pct:.1f}%)")

    ax.set_title("Distribution of Overall Student Percentages", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Overall Percentage (%)", fontsize=11)
    ax.set_ylabel("Number of Students", fontsize=11)
    ax.set_xticks([30, 40, 50, 60, 70, 80, 90, 100])
    ax.grid(axis="y", linestyle=":", alpha=0.6)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig(HIST_CHART_PATH, dpi=300)
    plt.close(fig)


def main() -> None:
    print("==========================================================")
    print("   UNIT 5.2: STUDENT PERFORMANCE PANDAS + MATPLOTLIB")
    print("==========================================================")

    df = build_student_dataframe()
    df.to_csv(CSV_PATH, index=False)

    print("Subject Averages:")
    for subj, avg in df[SUBJECTS].mean().items():
        print(f"  - {subj:<12}: {avg:.2f}")

    print("\nGrade Distribution:")
    print(df["Grade"].value_counts().sort_index().to_string())

    save_subject_bar_chart(df)
    save_grade_pie_chart(df)
    save_percentage_histogram(df)

    print("\nGenerated Dataset & Charts:")
    for path in (CSV_PATH, BAR_CHART_PATH, PIE_CHART_PATH, HIST_CHART_PATH):
        print(f"  - {path.name}")


if __name__ == "__main__":
    main()

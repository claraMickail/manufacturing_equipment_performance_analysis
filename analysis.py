import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
data_path = Path(r"C:\Projects\process_optimization\data\ai4i+2020+predictive+maintenance+dataset\ai4i2020.csv")
output_dir = Path(r"C:\Projects\process_optimization\output")
output_dir.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(data_path)


# Overall KPIs
total_records = len(df)
total_failures = df["Machine failure"].sum()
failure_rate = df["Machine failure"].mean() * 100
avg_tool_wear = df["Tool wear [min]"].mean()
avg_rot_speed = df["Rotational speed [rpm]"].mean()
avg_torque = df["Torque [Nm]"].mean()
avg_air_temp = df["Air temperature [K]"].mean()
avg_process_temp = df["Process temperature [K]"].mean()

print("\nOverall KPIs")
print(f"Total records: {total_records}")
print(f"Total machine failures: {total_failures}")
print(f"Overall failure rate: {failure_rate:.2f}%")
print(f"Average tool wear: {avg_tool_wear:.2f} min")
print(f"Average rotational speed: {avg_rot_speed:.2f} rpm")
print(f"Average torque: {avg_torque:.2f} Nm")
print(f"Average air temperature: {avg_air_temp:.2f} K")
print(f"Average process temperature: {avg_process_temp:.2f} K")


# Failure rate by machine type
type_summary = df.groupby("Type").agg(
    total_units=("Machine failure", "count"),
    failures=("Machine failure", "sum"),
    avg_tool_wear=("Tool wear [min]", "mean"),
    avg_rot_speed=("Rotational speed [rpm]", "mean"),
    avg_torque=("Torque [Nm]", "mean")
)

type_summary["failure_rate_percent"] = ( type_summary["failures"] / type_summary["total_units"] * 100).round(2)

type_summary = type_summary.round(2)

print("\nFailure Summary by Machine Type")
print(type_summary)


# Failed vs non-failed comparison
failure_comparison = df.groupby("Machine failure").agg({
    "Air temperature [K]": "mean",
    "Process temperature [K]": "mean",
    "Rotational speed [rpm]": "mean",
    "Torque [Nm]": "mean",
    "Tool wear [min]": "mean"
}).round(2)

print("\nFailed vs Non-Failed Machines")
print(failure_comparison)


# Specific failure type counts
failure_type_counts = df[["TWF", "HDF", "PWF", "OSF", "RNF"]].sum().sort_values(ascending=False)

print("\nSpecific Failure Type Counts")
print(failure_type_counts)


# Save summary tables
type_summary.to_csv(output_dir / "machine_type_summary.csv")
failure_comparison.to_csv(output_dir / "failure_comparison.csv")
failure_type_counts.to_csv(output_dir / "failure_type_counts.csv", header=["count"])


# Chart 1: Failure rate by machine type
type_summary["failure_rate_percent"].plot(kind="bar")
plt.title("Failure Rate by Machine Type")
plt.ylabel("Failure Rate (%)")
plt.xlabel("Machine Type")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_dir / "failure_rate_by_type.png")
plt.close()


# Chart 2: Average tool wear by machine type
type_summary["avg_tool_wear"].plot(kind="bar")
plt.title("Average Tool Wear by Machine Type")
plt.ylabel("Tool Wear (min)")
plt.xlabel("Machine Type")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_dir / "tool_wear_by_type.png")
plt.close()


# Chart 3: Specific failure type counts
failure_type_counts.plot(kind="bar")
plt.title("Counts of Specific Failure Types")
plt.ylabel("Count")
plt.xlabel("Failure Type")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_dir / "specific_failure_types.png")
plt.close()


# Chart 4: Tool wear for failed vs non-failed
failure_comparison["Tool wear [min]"].plot(kind="bar")
plt.title("Average Tool Wear: Failed vs Non-Failed Machines")
plt.ylabel("Tool Wear (min)")
plt.xlabel("Machine Failure (0 = No, 1 = Yes)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_dir / "tool_wear_failed_vs_nonfailed.png")
plt.close()

print("\nAnalysis complete. Charts and summary tables saved in the output folder.")

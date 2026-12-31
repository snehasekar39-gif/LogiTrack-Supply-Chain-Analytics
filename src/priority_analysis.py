import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find reports folder

project_path = Path(__file__).resolve().parent.parent
report_path = project_path / "data" / "reports"

# Read existing priority report

priority = pd.read_csv(
    report_path / "priority_analysis_report.csv"
)

# Create pie chart

plt.figure(figsize=(7, 5))

plt.pie(
    priority["total_shipments"],
    labels=priority["priority"],
    autopct="%1.1f%%"
)

plt.title("Shipment Priority Distribution")

# Save graph

graph_file = report_path / "priority_pie_chart.png"

plt.savefig(graph_file, dpi=300)

plt.show()

print("PRIORITY PIE CHART CREATED!")
print("Saved at:", graph_file)
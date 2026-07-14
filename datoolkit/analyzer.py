"""Core data analysis and report generation module."""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional, Union
import io
import base64


class DataReport:
    """Container for analysis results and report generation."""

    def __init__(self, data: pd.DataFrame, filename: str = ""):
        self.data = data
        self.filename = filename
        self.stats = self._compute_stats()
        self.correlation = self._compute_correlation()
        self.insights = self._generate_insights()

    def _compute_stats(self) -> dict:
        """Compute descriptive statistics."""
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        stats = {
            "row_count": len(self.data),
            "column_count": len(self.data.columns),
            "numeric_columns": len(numeric_cols),
            "missing_values": int(self.data.isnull().sum().sum()),
            "summary": self.data.describe().to_dict() if len(numeric_cols) > 0 else {}
        }
        return stats

    def _compute_correlation(self) -> Optional[pd.DataFrame]:
        """Compute correlation matrix for numeric columns."""
        numeric = self.data.select_dtypes(include=[np.number])
        if len(numeric.columns) > 1:
            return numeric.corr()
        return None

    def _generate_insights(self) -> list:
        """Generate textual insights from the data."""
        insights = []
        missing = self.data.isnull().sum()
        missing_cols = missing[missing > 0]
        if len(missing_cols) > 0:
            for col, count in missing_cols.items():
                pct = count / len(self.data) * 100
                insights.append(f"Column '{col}' has {count} missing values ({pct:.1f}%)")

        numeric = self.data.select_dtypes(include=[np.number])
        for col in numeric.columns[:5]:
            skew = numeric[col].skew()
            if abs(skew) > 1:
                insights.append(f"Column '{col}' is skewed (skewness={skew:.2f})")

        return insights

    def summary(self) -> str:
        """Print a text summary of the analysis."""
        lines = [
            f"Data Report: {self.filename or 'unnamed'}",
            f"Rows: {self.stats['row_count']}, Columns: {self.stats['column_count']}",
            f"Numeric columns: {self.stats['numeric_columns']}",
            f"Missing values: {self.stats['missing_values']}",
            "",
            "Insights:",
        ]
        for insight in self.insights:
            lines.append(f"  - {insight}")
        return "\n".join(lines)

    def to_excel(self, output_path: Union[str, Path]) -> None:
        """Export full analysis to Excel with multiple sheets."""
        output_path = Path(output_path)
        with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
            self.data.to_excel(writer, sheet_name="Raw Data", index=False)
            pd.DataFrame(self.stats["summary"]).to_excel(
                writer, sheet_name="Summary Statistics"
            )
            if self.correlation is not None:
                self.correlation.to_excel(writer, sheet_name="Correlation Matrix")
            insights_df = pd.DataFrame({"Insights": self.insights})
            insights_df.to_excel(writer, sheet_name="Insights", index=False)
        print(f"Report saved to {output_path}")


def load_and_analyze(
    filepath: Union[str, Path],
    sheet_name: Optional[str] = None,
    max_rows: Optional[int] = None,
) -> DataReport:
    """
    Load data from CSV or Excel and generate a full analysis report.

    Args:
        filepath: Path to CSV or Excel file
        sheet_name: Sheet name for Excel files
        max_rows: Limit rows loaded (useful for large files)

    Returns:
        DataReport object with analysis results
    """
    filepath = Path(filepath)
    ext = filepath.suffix.lower()

    if ext == ".csv":
        data = pd.read_csv(filepath, nrows=max_rows)
    elif ext in (".xlsx", ".xls"):
        data = pd.read_excel(filepath, sheet_name=sheet_name, nrows=max_rows)
    else:
        raise ValueError(f"Unsupported file format: {ext}")

    return DataReport(data, filename=filepath.name)
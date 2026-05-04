"""Export helpers for simulation results."""

from __future__ import annotations

from io import BytesIO, StringIO

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages


def ranking_to_csv(ranking: pd.DataFrame) -> str:
    buffer = StringIO()
    ranking.to_csv(buffer, index=True)
    return buffer.getvalue()


def ranking_to_pdf(ranking: pd.DataFrame, fig) -> bytes:
    buffer = BytesIO()
    with PdfPages(buffer) as pdf:
        pdf.savefig(fig, bbox_inches="tight")
        table_fig, ax = plt.subplots(figsize=(8.27, 4.5))
        ax.axis("off")
        table = ax.table(
            cellText=ranking.round(4).reset_index().values,
            colLabels=["Technologie", *ranking.columns],
            loc="center",
        )
        table.auto_set_font_size(False)
        table.set_fontsize(8)
        table.scale(1, 1.35)
        pdf.savefig(table_fig, bbox_inches="tight")
        plt.close(table_fig)
    return buffer.getvalue()

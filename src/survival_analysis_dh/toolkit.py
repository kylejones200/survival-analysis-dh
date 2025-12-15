"""
Survival Analysis Toolkit for Digital Humanities
===============================================

A Pythonic toolkit for analyzing cultural phenomena lifecycles using survival analysis.
Applies epidemiological methods to understand when and why cultural trends "die."
"""

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from lifelines import KaplanMeierFitter, CoxPHFitter
from lifelines.statistics import logrank_test

warnings.filterwarnings("ignore")

logger = logging.getLogger(__name__)


@dataclass
class GenreAnalysis:
    """Container for genre analysis results."""

    name: str
    total_count: int
    peak_year: int
    peak_count: int
    decline_year: Optional[int]
    survival_time: int
    is_censored: bool

    @property
    def status(self) -> str:
        """Return human-readable status."""
        return "THRIVING" if self.is_censored else "DECLINED"


class TufteStyle:
    """Clean, minimal plotting style inspired by Edward Tufte."""

    # Color palette - muted, professional colors
    COLORS = {
        "western": "#8B4513",  # Saddle brown
        "horror": "#8B0000",  # Dark red
        "comedy": "#B8860B",  # Dark goldenrod
        "drama": "#4682B4",  # Steel blue
        "action": "#2F4F4F",  # Dark slate gray
        "threshold": "#DC143C",  # Crimson
        "grid": "#E5E5E5",  # Light gray
        "text": "#2F2F2F",  # Dark gray
    }

    @staticmethod
    def setup_figure(figsize: Tuple[int, int] = (12, 8)) -> Tuple[plt.Figure, plt.Axes]:
        """Create a clean Tufte-style figure."""
        fig, ax = plt.subplots(figsize=figsize, facecolor="white")

        # Remove top and right spines
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Lighten remaining spines
        ax.spines["left"].set_color(TufteStyle.COLORS["grid"])
        ax.spines["bottom"].set_color(TufteStyle.COLORS["grid"])

        # Minimal grid
        ax.grid(True, alpha=0.3, color=TufteStyle.COLORS["grid"], linewidth=0.5)
        ax.set_axisbelow(True)

        # Clean tick parameters
        ax.tick_params(colors=TufteStyle.COLORS["text"], which="both")

        return fig, ax

    @staticmethod
    def finalize_plot(ax: plt.Axes, title: str, xlabel: str, ylabel: str) -> None:
        """Apply final styling to plot."""
        ax.set_title(
            title,
            fontsize=14,
            fontweight="normal",
            color=TufteStyle.COLORS["text"],
            pad=20,
        )
        ax.set_xlabel(xlabel, fontsize=12, color=TufteStyle.COLORS["text"])
        ax.set_ylabel(ylabel, fontsize=12, color=TufteStyle.COLORS["text"])

        # Remove legend frame if it exists
        legend = ax.get_legend()
        if legend:
            legend.set_frame_on(False)


class SurvivalAnalyzer:
    """Main class for performing survival analysis on cultural data."""

    def __init__(self, data_path: Optional[str] = None):
        """Initialize analyzer with optional data path."""
        self.data_path = data_path
        self.movies = None
        self.genre_stats: Dict[str, GenreAnalysis] = {}

    def load_data(self, data_path: Optional[str] = None) -> pd.DataFrame:
        """Load and preprocess movie data."""
        path = data_path or self.data_path or "data/imdb_with_economics_extended.parquet"

        try:
            df = pd.read_parquet(path)
        except FileNotFoundError:
            # Create sample data if file doesn't exist
            df = self._create_sample_data()

        # Clean and filter data using vectorized operations
        self.movies = (
            df.query("titleType == 'movie' and startYear >= 1900 and startYear <= 2024")
            .dropna(subset=["genres"])
            .copy()
        )

        logger.info("Loaded %s movies (1900-2024)", f"{len(self.movies):,}")
        return self.movies

    def _create_sample_data(self) -> pd.DataFrame:
        """Create sample movie data for demonstration."""
        np.random.seed(42)

        years = range(1900, 2025)
        genres = ["Western", "Horror", "Comedy", "Drama", "Action"]

        # Genre popularity patterns using dict comprehension
        patterns = {
            "Western": lambda y: max(1, 100 * np.exp(-((y - 1945) / 30) ** 2)),
            "Horror": lambda y: 40
            + 30 * np.sin((y - 1900) / 25)
            + np.random.normal(0, 5),
            "Comedy": lambda y: 80 + np.random.normal(0, 10),
            "Drama": lambda y: 60
            + (y - 1900) * 0.3
            + np.random.normal(0, 8),
            "Action": lambda y: 30 + (y - 1970) * 0.5 if y >= 1970 else 10,
        }

        # Generate data using list comprehension
        data = [
            {
                "titleType": "movie",
                "startYear": year,
                "genres": genre,
                "averageRating": np.random.uniform(4.0, 8.5),
                "numVotes": np.random.randint(50, 10000),
            }
            for year in years
            for genre in genres
            for _ in range(max(1, int(patterns[genre](year))))
        ]

        return pd.DataFrame(data)

    def analyze_genre(
        self, genre_name: str, threshold_pct: float = 0.05, min_consecutive_years: int = 3
    ) -> GenreAnalysis:
        """Analyze survival pattern for a specific genre."""
        # Create genre indicator using vectorized string operations
        genre_mask = self.movies["genres"].str.contains(genre_name, case=False, na=False)

        # Calculate annual counts using groupby
        annual_counts = (
            self.movies[genre_mask]
            .groupby("startYear")
            .size()
            .reindex(range(1900, 2025), fill_value=0)
            .reset_index()
        )
        annual_counts.columns = ["year", "count"]

        # Find peak using idxmax
        peak_idx = annual_counts["count"].idxmax()
        peak_year = annual_counts.loc[peak_idx, "year"]
        peak_count = annual_counts.loc[peak_idx, "count"]

        # Determine decline using threshold
        threshold = peak_count * threshold_pct

        # Find sustained decline using rolling window
        decline_year = self._find_sustained_decline(
            annual_counts, threshold, min_consecutive_years
        )

        # Calculate survival metrics
        total_count = self.movies[genre_mask].shape[0]
        survival_time = (decline_year or 2024) - 1900
        is_censored = decline_year is None

        analysis = GenreAnalysis(
            name=genre_name,
            total_count=total_count,
            peak_year=peak_year,
            peak_count=peak_count,
            decline_year=decline_year,
            survival_time=survival_time,
            is_censored=is_censored,
        )

        self.genre_stats[genre_name] = analysis
        return analysis

    def _find_sustained_decline(
        self, annual_counts: pd.DataFrame, threshold: float, min_years: int
    ) -> Optional[int]:
        """Find when genre sustained decline below threshold."""
        below_threshold = annual_counts["count"] < threshold

        # Use rolling window to find consecutive years below threshold
        consecutive = below_threshold.rolling(window=min_years, min_periods=min_years).sum()
        sustained_decline = consecutive == min_years

        if sustained_decline.any():
            # Return first year of sustained decline
            first_decline_idx = sustained_decline.idxmax()
            return annual_counts.loc[first_decline_idx - min_years + 1, "year"]

        return None

    def analyze_multiple_genres(self, genres: List[str]) -> Dict[str, GenreAnalysis]:
        """Analyze multiple genres and return results dictionary."""
        return {genre: self.analyze_genre(genre) for genre in genres}

    def create_survival_data(self, genres: List[str]) -> pd.DataFrame:
        """Create survival analysis dataset from genre data."""
        survival_records = []

        for genre in genres:
            analysis = self.genre_stats.get(genre) or self.analyze_genre(genre)

            survival_records.append(
                {
                    "genre": genre,
                    "duration": analysis.survival_time,
                    "event_observed": 0 if analysis.is_censored else 1,
                    "peak_year": analysis.peak_year,
                    "peak_count": analysis.peak_count,
                }
            )

        return pd.DataFrame(survival_records)

    def plot_genre_lifecycle(
        self, genre_name: str, save_path: Optional[str] = None
    ) -> plt.Figure:
        """Create clean Tufte-style lifecycle plot for a genre."""
        analysis = self.genre_stats.get(genre_name) or self.analyze_genre(genre_name)

        # Get annual data
        genre_mask = self.movies["genres"].str.contains(genre_name, case=False, na=False)
        annual_data = (
            self.movies[genre_mask]
            .groupby("startYear")
            .size()
            .reindex(range(1900, 2025), fill_value=0)
            .reset_index()
        )
        annual_data.columns = ["year", "count"]

        # Create plot
        fig, ax = TufteStyle.setup_figure()

        # Main line plot
        color = TufteStyle.COLORS.get(genre_name.lower(), TufteStyle.COLORS["text"])
        ax.plot(
            annual_data["year"],
            annual_data["count"],
            color=color,
            linewidth=2,
            alpha=0.8,
        )

        # Add threshold line if genre declined
        if not analysis.is_censored:
            threshold = analysis.peak_count * 0.05
            ax.axhline(
                threshold,
                color=TufteStyle.COLORS["threshold"],
                linestyle="--",
                alpha=0.7,
                linewidth=1,
            )

            # Minimal annotation
            ax.text(
                0.02,
                0.98,
                f"Decline threshold: {threshold:.0f} films/year",
                transform=ax.transAxes,
                fontsize=10,
                verticalalignment="top",
                alpha=0.7,
            )

        # Mark peak with subtle dot
        ax.plot(
            analysis.peak_year,
            analysis.peak_count,
            "o",
            color=color,
            markersize=6,
            alpha=0.8,
        )

        TufteStyle.finalize_plot(
            ax,
            title=f"{genre_name} Genre Lifecycle (1900-2024)",
            xlabel="Year",
            ylabel="Films per Year",
        )

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight", facecolor="white")

        return fig

    def plot_survival_curves(
        self, genres: List[str], save_path: Optional[str] = None
    ) -> plt.Figure:
        """Create Kaplan-Meier survival curves for multiple genres."""
        survival_data = self.create_survival_data(genres)

        fig, ax = TufteStyle.setup_figure()

        for _, row in survival_data.iterrows():
            genre = row["genre"]
            color = TufteStyle.COLORS.get(genre.lower(), TufteStyle.COLORS["text"])

            # Fit Kaplan-Meier estimator
            kmf = KaplanMeierFitter()
            kmf.fit([row["duration"]], [row["event_observed"]], label=genre)

            # Plot survival curve
            kmf.plot_survival_function(ax=ax, color=color, linewidth=2)

        TufteStyle.finalize_plot(
            ax,
            title="Genre Survival Curves",
            xlabel="Years Since 1900",
            ylabel="Survival Probability",
        )

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight", facecolor="white")

        return fig

    def plot_comparative_analysis(
        self, genres: List[str], save_path: Optional[str] = None
    ) -> plt.Figure:
        """Create comparative analysis plot for multiple genres."""
        n_genres = len(genres)
        cols = 2
        rows = (n_genres + 1) // 2

        fig, axes = plt.subplots(rows, cols, figsize=(12, 6 * rows), facecolor="white")
        if n_genres == 1:
            axes = [axes]
        elif rows == 1:
            axes = axes.reshape(1, -1)

        for i, genre in enumerate(genres):
            ax = axes[i // cols, i % cols] if rows > 1 else axes[i]

            # Get data for this genre
            genre_mask = self.movies["genres"].str.contains(genre, case=False, na=False)
            annual_data = (
                self.movies[genre_mask]
                .groupby("startYear")
                .size()
                .reindex(range(1900, 2025), fill_value=0)
                .reset_index()
            )
            annual_data.columns = ["year", "count"]

            # Clean subplot styling
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.grid(True, alpha=0.3, color=TufteStyle.COLORS["grid"])

            # Plot data
            color = TufteStyle.COLORS.get(genre.lower(), TufteStyle.COLORS["text"])
            ax.plot(
                annual_data["year"],
                annual_data["count"],
                color=color,
                linewidth=2,
                alpha=0.8,
            )

            ax.set_title(f"{genre}", fontsize=12, color=TufteStyle.COLORS["text"])
            ax.set_xlabel("Year", fontsize=10)
            ax.set_ylabel("Films/Year", fontsize=10)

        # Hide empty subplots
        for i in range(n_genres, rows * cols):
            if rows > 1:
                axes[i // cols, i % cols].set_visible(False)
            else:
                axes[i].set_visible(False)

        plt.tight_layout()

        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight", facecolor="white")

        return fig

    def run_statistical_tests(self, genres: List[str]) -> Dict[str, Dict]:
        """Run statistical tests comparing genre survival patterns."""
        survival_data = self.create_survival_data(genres)
        results: Dict[str, Dict] = {}

        # Pairwise log-rank tests
        for i, genre1 in enumerate(genres):
            for genre2 in genres[i + 1 :]:
                data1 = survival_data[survival_data["genre"] == genre1]
                data2 = survival_data[survival_data["genre"] == genre2]

                test_result = logrank_test(
                    data1["duration"],
                    data2["duration"],
                    data1["event_observed"],
                    data2["event_observed"],
                )

                results[f"{genre1}_vs_{genre2}"] = {
                    "p_value": test_result.p_value,
                    "test_statistic": test_result.test_statistic,
                    "significant": test_result.p_value < 0.05,
                }

        return results

    def generate_summary_report(self, genres: List[str]) -> str:
        """Generate a comprehensive summary report."""
        analyses = {
            genre: self.genre_stats.get(genre) or self.analyze_genre(genre)
            for genre in genres
        }

        report_lines: List[str] = [
            "SURVIVAL ANALYSIS SUMMARY REPORT",
            f"Analysis Period: 1900-2024 ({len(self.movies):,} films)",
            "",
        ]

        # Individual genre summaries
        for genre, analysis in analyses.items():
            status_emoji = "🟢" if analysis.is_censored else "🔴"
            report_lines.extend(
                [
                    f"{status_emoji} {genre.upper()} GENRE:",
                    f"  • Total films: {analysis.total_count:,}",
                    f"  • Peak: {analysis.peak_year} ({analysis.peak_count} films)",
                    f"  • Status: {analysis.status}",
                    f"  • Survival time: {analysis.survival_time} years",
                    "",
                ]
            )

        # Statistical comparisons
        test_results = self.run_statistical_tests(genres)
        if test_results:
            report_lines.extend(
                [
                    "STATISTICAL COMPARISONS:",
                    "",
                ]
            )

            for comparison, result in test_results.items():
                significance = (
                    "***"
                    if result["p_value"] < 0.001
                    else "**"
                    if result["p_value"] < 0.01
                    else "*"
                    if result["p_value"] < 0.05
                    else "ns"
                )

                report_lines.append(
                    f"  {comparison.replace('_', ' ')}: "
                    f"p = {result['p_value']:.4f} {significance}"
                )

        return "\n".join(report_lines)


def main() -> None:
    """Main function demonstrating the survival analysis toolkit."""
    # Configure logging if not already configured (avoid duplicate handlers when imported)
    if not logging.getLogger().handlers:
        logging.basicConfig(level=logging.INFO, format="%(message)s")

    logger.info("Survival Analysis for Digital Humanities")

    # Initialize analyzer
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()

    # Analyze major genres
    genres = ["Western", "Horror", "Comedy", "Drama"]
    logger.info("Analyzing %d genres...", len(genres))

    analyzer.analyze_multiple_genres(genres)

    # Generate visualizations
    output_dir = Path("figures")
    output_dir.mkdir(exist_ok=True)

    logger.info("Generating visualizations...")

    # Individual genre plots
    for genre in genres:
        analyzer.plot_genre_lifecycle(
            genre, save_path=output_dir / f"fig_{genre.lower()}_lifecycle.png"
        )

    # Comparative analysis
    analyzer.plot_comparative_analysis(
        genres, save_path=output_dir / "fig_all_genres_comparison.png"
    )

    # Survival curves
    analyzer.plot_survival_curves(
        genres, save_path=output_dir / "fig_survival_curves.png"
    )

    # Generate summary report
    logger.info("Generating summary report...")
    report = analyzer.generate_summary_report(genres)
    logger.info("Summary report:\n%s", report)

    logger.info("✓ Analysis complete! Figures saved to %s/", output_dir)


if __name__ == "__main__":
    main()



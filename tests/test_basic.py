import matplotlib.figure
import pandas as pd

from survival_analysis_dh import GenreAnalysis, SurvivalAnalyzer


def test_load_data_creates_movies_dataframe():
    analyzer = SurvivalAnalyzer()
    movies = analyzer.load_data()

    assert isinstance(movies, pd.DataFrame)
    assert not movies.empty
    for col in ["titleType", "startYear", "genres"]:
        assert col in movies.columns


def test_analyze_genre_returns_genre_analysis():
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()

    analysis = analyzer.analyze_genre("Western")
    assert isinstance(analysis, GenreAnalysis)
    assert analysis.total_count > 0
    assert analysis.survival_time > 0


def test_plot_functions_return_figures():
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()
    genres = ["Western", "Horror", "Comedy", "Drama"]

    fig1 = analyzer.plot_genre_lifecycle("Western")
    fig2 = analyzer.plot_survival_curves(genres)
    fig3 = analyzer.plot_comparative_analysis(genres)

    for fig in (fig1, fig2, fig3):
        assert isinstance(fig, matplotlib.figure.Figure)
        # Close figures to avoid backend warnings in test runs
        fig.clf()


def test_generate_summary_report_returns_text():
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()
    genres = ["Western", "Horror", "Comedy", "Drama"]

    report = analyzer.generate_summary_report(genres)
    assert isinstance(report, str)
    assert "SURVIVAL ANALYSIS SUMMARY REPORT" in report



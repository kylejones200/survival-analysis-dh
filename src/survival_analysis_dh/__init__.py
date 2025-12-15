"""
Survival Analysis for Digital Humanities
=======================================

Public package interface for the survival analysis toolkit.

Typical usage:

    from survival_analysis_dh import SurvivalAnalyzer

    analyzer = SurvivalAnalyzer()
    movies = analyzer.load_data()
    analysis = analyzer.analyze_genre("Western")
"""

from .toolkit import GenreAnalysis, SurvivalAnalyzer, TufteStyle

__all__ = ["GenreAnalysis", "SurvivalAnalyzer", "TufteStyle"]



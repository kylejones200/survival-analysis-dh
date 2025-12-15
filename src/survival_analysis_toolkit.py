#!/usr/bin/env python3
"""
Compatibility shim for the new ``survival_analysis_dh`` package.

This module is kept for backwards compatibility. New code should import from
``survival_analysis_dh`` instead:

    from survival_analysis_dh import SurvivalAnalyzer, TufteStyle
"""

from survival_analysis_dh.toolkit import (
    GenreAnalysis,
    SurvivalAnalyzer,
    TufteStyle,
    main,
)

__all__ = ["GenreAnalysis", "SurvivalAnalyzer", "TufteStyle", "main"]

if __name__ == "__main__":
    main()



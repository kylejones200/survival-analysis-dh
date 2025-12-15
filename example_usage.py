#!/usr/bin/env python3
"""
Example Usage: Survival Analysis for Digital Humanities
======================================================

Demonstrates the survival analysis toolkit with clean, Pythonic code.
"""

import logging
from pathlib import Path

from survival_analysis_dh import SurvivalAnalyzer, TufteStyle

logger = logging.getLogger(__name__)


def demonstrate_basic_usage():
    """Show basic toolkit usage with clean code patterns."""
    logger.info("🎬 Survival Analysis for Digital Humanities - Demo")
    
    # Initialize analyzer (will create sample data if no file found)
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()
    
    # Define genres to analyze
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Analyze all genres using comprehension
    analyses = {genre: analyzer.analyze_genre(genre) for genre in genres}
    
    # Display results using modern string formatting
    logger.info("📊 Analysis Results:")
    
    for genre, analysis in analyses.items():
        status_icon = "🟢" if analysis.is_censored else "🔴"
        logger.info(
            "%s %s: %s (peak: %d, survival: %dy)",
            status_icon,
            genre,
            analysis.status,
            analysis.peak_year,
            analysis.survival_time,
        )
    
    return analyzer, analyses


def demonstrate_visualizations(analyzer, output_dir: Path = Path('demo_figures')):
    """Show visualization capabilities with Tufte-style plots."""
    output_dir.mkdir(exist_ok=True)
    
    logger.info("🎨 Generating visualizations in %s/", output_dir)
    
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Generate plots using method chaining pattern
    plots_created = [
        analyzer.plot_genre_lifecycle('Western', output_dir / 'western_lifecycle.png'),
        analyzer.plot_comparative_analysis(genres, output_dir / 'comparison.png'),
        analyzer.plot_survival_curves(genres, output_dir / 'survival_curves.png')
    ]
    
    logger.info("✓ Created %d publication-quality figures", len(plots_created))


def demonstrate_statistical_analysis(analyzer):
    """Show statistical testing capabilities."""
    logger.info("📈 Statistical Analysis:")
    
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Run tests and display results
    test_results = analyzer.run_statistical_tests(genres)
    
    significant_comparisons = [
        comparison for comparison, result in test_results.items() 
        if result['significant']
    ]
    
    logger.info("Found %d significant differences:", len(significant_comparisons))
    for comparison in significant_comparisons[:3]:  # Show first 3
        p_val = test_results[comparison]['p_value']
        logger.info("  • %s: p = %.4f", comparison.replace('_', ' '), p_val)


def main():
    """Main demonstration function."""
    # Configure logging if not already configured (avoid duplicate handlers when imported)
    if not logging.getLogger().handlers:
        logging.basicConfig(level=logging.INFO, format="%(message)s")

    try:
        # Run demonstrations
        analyzer, analyses = demonstrate_basic_usage()
        demonstrate_visualizations(analyzer)
        demonstrate_statistical_analysis(analyzer)
        
        # Generate summary report
        logger.info("📋 Summary Report:")
        report = analyzer.generate_summary_report(['Western', 'Horror', 'Comedy', 'Drama'])
        
        # Show first few lines of report
        report_lines = report.split('\n')
        for line in report_lines[:10]:
            logger.info("%s", line)
        
        logger.info("✨ Demo complete! Check demo_figures/ for outputs.")
        
    except Exception as e:
        logger.error("❌ Error during demo: %s", e)
        logger.info("💡 Tip: Make sure you're running from the repository root directory")


if __name__ == "__main__":
    main()

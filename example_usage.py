#!/usr/bin/env python3
"""
Example Usage: Survival Analysis for Digital Humanities
======================================================

Demonstrates the survival analysis toolkit with clean, Pythonic code.
"""

from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from survival_analysis_toolkit import SurvivalAnalyzer, TufteStyle


def demonstrate_basic_usage():
    """Show basic toolkit usage with clean code patterns."""
    print("🎬 Survival Analysis for Digital Humanities - Demo")
    print("=" * 50)
    
    # Initialize analyzer (will create sample data if no file found)
    analyzer = SurvivalAnalyzer()
    analyzer.load_data()
    
    # Define genres to analyze
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Analyze all genres using comprehension
    analyses = {genre: analyzer.analyze_genre(genre) for genre in genres}
    
    # Display results using modern string formatting
    print("\n📊 Analysis Results:")
    print("-" * 20)
    
    for genre, analysis in analyses.items():
        status_icon = "🟢" if analysis.is_censored else "🔴"
        print(f"{status_icon} {genre}: {analysis.status} "
              f"(peak: {analysis.peak_year}, survival: {analysis.survival_time}y)")
    
    return analyzer, analyses


def demonstrate_visualizations(analyzer, output_dir: Path = Path('demo_figures')):
    """Show visualization capabilities with Tufte-style plots."""
    output_dir.mkdir(exist_ok=True)
    
    print(f"\n🎨 Generating visualizations in {output_dir}/")
    
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Generate plots using method chaining pattern
    plots_created = [
        analyzer.plot_genre_lifecycle('Western', output_dir / 'western_lifecycle.png'),
        analyzer.plot_comparative_analysis(genres, output_dir / 'comparison.png'),
        analyzer.plot_survival_curves(genres, output_dir / 'survival_curves.png')
    ]
    
    print(f"✓ Created {len(plots_created)} publication-quality figures")


def demonstrate_statistical_analysis(analyzer):
    """Show statistical testing capabilities."""
    print("\n📈 Statistical Analysis:")
    print("-" * 25)
    
    genres = ['Western', 'Horror', 'Comedy', 'Drama']
    
    # Run tests and display results
    test_results = analyzer.run_statistical_tests(genres)
    
    significant_comparisons = [
        comparison for comparison, result in test_results.items() 
        if result['significant']
    ]
    
    print(f"Found {len(significant_comparisons)} significant differences:")
    for comparison in significant_comparisons[:3]:  # Show first 3
        p_val = test_results[comparison]['p_value']
        print(f"  • {comparison.replace('_', ' ')}: p = {p_val:.4f}")


def main():
    """Main demonstration function."""
    try:
        # Run demonstrations
        analyzer, analyses = demonstrate_basic_usage()
        demonstrate_visualizations(analyzer)
        demonstrate_statistical_analysis(analyzer)
        
        # Generate summary report
        print("\n📋 Summary Report:")
        print("-" * 18)
        report = analyzer.generate_summary_report(['Western', 'Horror', 'Comedy', 'Drama'])
        
        # Show first few lines of report
        report_lines = report.split('\n')
        for line in report_lines[:10]:
            print(line)
        
        print("\n✨ Demo complete! Check demo_figures/ for outputs.")
        
    except Exception as e:
        print(f"❌ Error during demo: {e}")
        print("💡 Tip: Make sure you're running from the repository root directory")


if __name__ == "__main__":
    main()

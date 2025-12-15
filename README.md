# Survival Analysis for Digital Humanities




**Survival Analysis Toolkit for Cultural Phenomena Lifecycles**

This repository contains the code, data, and documentation for applying survival analysis methods from epidemiology to digital humanities research. The toolkit enables researchers to analyze the "lifecycles" of cultural phenomena—when they emerge, peak, decline, and potentially revive.

## 📖 Associated Publication

**"When Do Genres Die? Survival Analysis as a Tool for Digital Humanities"**  


## 🎯 What This Does

Survival analysis answers questions like:
- **When do cultural phenomena "die"?** (e.g., when did Western films decline?)
- **What factors predict survival?** (e.g., do higher-budget genres last longer?)
- **Do phenomena revive after decline?** (e.g., horror's 1970s-80s revival)

Unlike simple trend analysis, survival analysis:
- ✅ Handles "censored" data (ongoing phenomena)
- ✅ Provides statistical tests for group differences
- ✅ Enables predictive modeling
- ✅ Quantifies uncertainty with confidence intervals

## 🚀 Quick Start

### Installation (from source)

```bash
# Clone repository
git clone https://github.com/kylejones200/survival-analysis-dh.git
cd survival-analysis-dh

# Install the package in editable mode (with dev tools)
pip install -e .[dev]

# Run the example script
python example_usage.py
```

Once the package is published to PyPI, you will be able to install it with:

```bash
pip install survival-analysis-dh
```

### Basic usage

```python
from survival_analysis_dh import SurvivalAnalyzer

# Initialize analyzer (will use a sample dataset if the default parquet file is missing)
analyzer = SurvivalAnalyzer()
movies = analyzer.load_data()  # or analyzer.load_data("data/your_movies.parquet")

# Analyze a single genre
western = analyzer.analyze_genre("Western")

# Compare multiple genres with survival curves
genres = ["Western", "Horror", "Comedy", "Drama"]
fig = analyzer.plot_survival_curves(genres)
```

## 📊 Example Results

Our pilot study analyzed 320,167 films (1900-2024) and discovered three distinct survival patterns:

### 1. **Absolute Decline** (Western Genre)
- Peak: 1940s-50s (8% of all films)
- Decline: Steady decrease after 1960
- Current status: ~0.5% of films (near extinction)

### 2. **Revival Pattern** (Horror Genre)  
- Initial peak: 1930s-40s
- Decline: 1950s-60s
- Revival: 1970s-80s surge
- Current status: Stable ~3-4% of films

### 3. **Stable Longevity** (Drama/Comedy)
- Consistent presence across all decades
- Gradual evolution rather than dramatic shifts
- Current status: Dominant genres (40%+ of films)

## 📁 Repository structure

```
survival-analysis-dh/
├── README.md                         # This file
├── LICENSE                           # MIT License
├── requirements.txt                  # Python dependencies
├── pyproject.toml                    # Build configuration (setuptools)
├── setup.py                          # Legacy setup script (still supported)
├── src/
│   ├── survival_analysis_dh/         # Main package
│   │   ├── __init__.py
│   │   └── toolkit.py
│   └── survival_analysis_toolkit.py  # Compatibility shim for older imports
├── example_usage.py                  # End-to-end demo script
├── notebooks/
│   └── tutorial.ipynb                # Step-by-step tutorial
├── figures/                          # Example output figures
├── docs/
│   ├── survival_analysis_references.bib  # Bibliography
│   └── methodology.md                # Brief methods overview
├── tests/
│   └── test_basic.py                 # Minimal test suite
└── data/
    └── README.md                     # Data access instructions
```

## 🔬 Methodology

### Core Techniques

1. **Kaplan-Meier Estimation**: Non-parametric survival curves
2. **Log-Rank Tests**: Statistical comparison between groups  
3. **Threshold Analysis**: Defining "death" vs. "survival" objectively
4. **Censoring Handling**: Managing ongoing/incomplete observations

### Key Innovation

We define genre "death" as falling below 1% of annual film production for 5+ consecutive years. This threshold:
- ✅ Captures meaningful cultural decline
- ✅ Avoids noise from year-to-year fluctuations  
- ✅ Enables statistical comparison across genres
- ✅ Handles both temporary dips and permanent decline

## 📈 Applications Beyond Film

This toolkit can analyze any cultural phenomenon with time-series data:

- **Literature**: Genre evolution in published books
- **Music**: Rise and fall of musical styles  
- **Art**: Artistic movement lifecycles
- **Language**: Word usage patterns over time
- **Technology**: Adoption and obsolescence cycles
- **Fashion**: Style trend lifecycles

## 🛠 Requirements

- Python 3.11+
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- lifelines >= 0.27.0 (survival analysis library)
- scipy >= 1.7.0

## 🧪 Testing and release

- **Run tests** (from the repository root):

  ```bash
  pip install -e .[dev]
  pytest
  ```

- **Build distribution artifacts**:

  ```bash
  python -m build
  ```

- **Upload to PyPI** (after configuring credentials):

  ```bash
  twine upload dist/*
  ```

## 📚 Citation

If you use this toolkit in your research, please cite the associated article and
software record (details to be added once final DOIs are available).
## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **IMDb**: For providing comprehensive film metadata
- **lifelines library**: For excellent survival analysis tools
- **Digital Humanities community**: For methodological inspiration
- **American University**: For institutional support



---

**Keywords**: survival analysis, digital humanities, cultural analytics, genre theory, film studies, temporal modeling, quantitative methods

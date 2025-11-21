# Survival Analysis for Digital Humanities

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Survival Analysis Toolkit for Cultural Phenomena Lifecycles**

This repository contains the code, data, and documentation for applying survival analysis methods from epidemiology to digital humanities research. The toolkit enables researchers to analyze the "lifecycles" of cultural phenomena—when they emerge, peak, decline, and potentially revive.

## 📖 Associated Publication

**"When Do Genres Die? Survival Analysis as a Tool for Digital Humanities"**  
*Submitted to Digital Humanities Quarterly (DHQ)*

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

### Installation

```bash
# Clone repository
git clone https://github.com/[your-username]/survival-analysis-dh.git
cd survival-analysis-dh

# Install dependencies
pip install -r requirements.txt

# Run example analysis
python src/survival_analysis_toolkit.py
```

### Basic Usage

```python
from src.survival_analysis_toolkit import GenreLifecycleAnalyzer

# Initialize analyzer
analyzer = GenreLifecycleAnalyzer()

# Load your data (CSV with columns: year, genre, count)
analyzer.load_data('data/your_cultural_data.csv')

# Run survival analysis
results = analyzer.analyze_genre_lifecycle('Western')

# Generate publication-quality plots
analyzer.plot_survival_curves(['Western', 'Horror', 'Comedy'])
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

## 📁 Repository Structure

```
survival-analysis-dh/
├── README.md                    # This file
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
├── src/
│   └── survival_analysis_toolkit.py  # Main analysis code
├── notebooks/
│   └── tutorial.ipynb          # Step-by-step tutorial
├── figures/
│   ├── fig1_western_lifecycle.png    # Western decline pattern
│   ├── fig2_horror_survival.png      # Horror revival pattern
│   ├── fig3_comedy_vs_drama.png      # Comparative analysis
│   └── fig4_all_genres_comparison.png # Overview comparison
├── docs/
│   ├── survival_analysis_references.bib  # Bibliography
│   └── methodology.md          # Detailed methods
└── data/
    └── README.md              # Data access instructions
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

- Python 3.8+
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- lifelines >= 0.27.0 (survival analysis library)
- scipy >= 1.7.0

## 📚 Citation

If you use this toolkit in your research, please cite:

```bibtex
@article{jones2024survival,
  title={When Do Genres Die? Survival Analysis as a Tool for Digital Humanities},
  author={Jones, Kyle},
  journal={Digital Humanities Quarterly},
  year={2024},
  note={Submitted}
}

@software{jones2024toolkit,
  title={Survival Analysis for Digital Humanities: Toolkit},
  author={Jones, Kyle},
  year={2024},
  url={https://github.com/[your-username]/survival-analysis-dh},
  doi={10.5281/zenodo.XXXXXXX}
}
```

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

## 📞 Contact

**Kyle Jones**  
American University  
Email: [your-email]  
ORCID: [your-orcid]

---

**Keywords**: survival analysis, digital humanities, cultural analytics, genre theory, film studies, temporal modeling, quantitative methods

# Data Directory

## IMDb Dataset Access

This project uses IMDb's publicly available datasets. Due to size constraints, the full dataset is not included in this repository.

### Download Instructions

1. **Visit IMDb Datasets**: https://datasets.imdbws.com/
2. **Download required files**:
   - `title.basics.tsv.gz` (basic title information)
   - `title.ratings.tsv.gz` (ratings information)

3. **Place files in this directory**:
   ```
   data/
   ├── title.basics.tsv.gz
   ├── title.ratings.tsv.gz
   └── README.md (this file)
   ```

4. **Run preprocessing** (if needed):
   ```bash
   python src/preprocess_imdb_data.py
   ```

### Data Format Expected

The analysis expects a CSV/Parquet file with these columns:
- `startYear`: Year of release (integer)
- `genres`: Primary genre (string)
- `titleType`: Type of title (filter for 'movie')
- `averageRating`: IMDb rating (optional)
- `numVotes`: Number of votes (optional)

### Sample Data

For testing purposes, you can create sample data:

```python
import pandas as pd
import numpy as np

# Generate sample film data
years = range(1900, 2025)
genres = ['Western', 'Horror', 'Comedy', 'Drama', 'Action']

sample_data = []
for year in years:
    for genre in genres:
        # Simulate genre popularity patterns
        if genre == 'Western':
            count = max(0, 100 - (year - 1940)**2 / 100)  # Peak in 1940s
        elif genre == 'Horror':
            count = 50 + 30 * np.sin((year - 1900) / 20)  # Cyclical pattern
        else:
            count = 80 + np.random.normal(0, 10)  # Stable with noise
        
        count = max(1, int(count))  # Ensure positive counts
        
        for _ in range(count):
            sample_data.append({
                'startYear': year,
                'genres': genre,
                'titleType': 'movie',
                'averageRating': np.random.uniform(4.0, 8.5),
                'numVotes': np.random.randint(50, 10000)
            })

df = pd.DataFrame(sample_data)
df.to_csv('data/sample_imdb_data.csv', index=False)
print(f"Created sample dataset with {len(df):,} films")
```

### Data Privacy & Ethics

- IMDb data is publicly available and used under their terms of service
- No personal information is included in the analysis
- All data is aggregated for research purposes
- Results focus on cultural patterns, not individual works

### File Size Notes

The full IMDb dataset is ~1GB compressed. For repository efficiency:
- Full data is downloaded separately by users
- Sample/test data may be included for demonstration
- Processed results are saved as smaller summary files

# Project 1: Weather Data Analysis - Complete Guide

## Overview
This project teaches fundamental NumPy concepts through practical weather data analysis. You'll learn to work with arrays, perform statistical calculations, and filter data using real-world scenarios.

## Learning Objectives
By completing this project, you will master:
- Creating and loading NumPy arrays
- Basic statistical operations
- Array indexing and slicing
- Boolean indexing for data filtering
- Array broadcasting and vectorized operations
- Data type handling and conversions

## Project Structure
```
project1_weather_analysis.py    # Main implementation file
weather_data.csv               # Generated sample data
project1_README.md            # This guide
```

## Step-by-Step Breakdown

### Step 1: Data Generation
```python
# Creates realistic weather data with seasonal patterns
temperature, humidity, precipitation = generate_sample_data()
```
**NumPy concepts:** `np.random`, `np.sin`, `np.linspace`, `np.clip`

### Step 2: Data Loading
```python
# Load CSV data into NumPy arrays
temperature, humidity, precipitation = load_weather_data()
```
**NumPy concepts:** `np.loadtxt`, structured arrays, data types

### Step 3: Basic Statistics
```python
# Calculate mean, median, standard deviation, min, max
np.mean(temperature)
np.std(temperature)
np.min(temperature)
```
**NumPy concepts:** Statistical functions, aggregation operations

### Step 4: Array Slicing
```python
# Analyze data by seasons using array slicing
winter_temp = temperature[winter_days]
spring_temp = temperature[60:152]
```
**NumPy concepts:** Array indexing, slicing, `np.arange`, `np.concatenate`

### Step 5: Boolean Indexing
```python
# Find extreme weather days
hot_days = temperature > hot_threshold
heavy_rain_days = precipitation > 10
```
**NumPy concepts:** Boolean arrays, logical operations, filtering

### Step 6: Array Operations
```python
# Temperature conversions using broadcasting
temp_fahrenheit = temperature * 9/5 + 32
```
**NumPy concepts:** Broadcasting, vectorized operations

### Step 7: Advanced Analysis
```python
# Moving averages and correlations
temp_ma = np.convolve(data, np.ones(window)/window, mode='valid')
correlation = np.corrcoef(temperature, humidity)[0, 1]
```
**NumPy concepts:** `np.convolve`, `np.corrcoef`, `np.percentile`

## How to Run

1. **Install NumPy** (if not already installed):
   ```bash
   pip install numpy
   ```

2. **Run the complete project**:
   ```bash
   python project1_weather_analysis.py
   ```

3. **Expected output**: The script will generate sample data and perform comprehensive weather analysis, displaying results for each step.

## Key NumPy Functions Learned

| Function | Purpose | Example |
|----------|---------|---------|
| `np.array()` | Create arrays | `np.array([1, 2, 3])` |
| `np.mean()` | Calculate average | `np.mean(temperature)` |
| `np.std()` | Standard deviation | `np.std(temperature)` |
| `np.min()`, `np.max()` | Find extremes | `np.max(temperature)` |
| `np.sum()` | Sum elements | `np.sum(precipitation)` |
| `np.count_nonzero()` | Count non-zero | `np.count_nonzero(precipitation)` |
| `np.percentile()` | Calculate percentiles | `np.percentile(data, 90)` |
| `np.corrcoef()` | Correlation coefficient | `np.corrcoef(x, y)` |
| `np.logical_and()` | Logical AND | `np.logical_and(hot, humid)` |
| `np.argmax()` | Index of maximum | `np.argmax(temperature)` |

## Sample Output
```
=== BASIC WEATHER STATISTICS ===
Temperature (°C):
  Mean: 15.2
  Median: 15.8
  Standard Deviation: 11.4
  Min: -12.3
  Max: 35.7
  Range: 48.0

=== SEASONAL ANALYSIS ===
Winter:
  Avg Temperature: 2.1°C
  Avg Humidity: 61.2%
  Total Precipitation: 145.3mm

=== EXTREME WEATHER ANALYSIS ===
Hot days (>26.8°C): 36 days
Heavy rain days (>10mm): 23 days
```

## Practice Exercises

After running the main script, try these modifications:

1. **Add wind speed data** and analyze correlations
2. **Create weekly summaries** instead of monthly
3. **Find consecutive dry days** using advanced indexing
4. **Calculate heat index** using temperature and humidity
5. **Implement your own moving average** function

## Common NumPy Patterns Used

### Data Loading Pattern
```python
data = np.loadtxt('file.csv', delimiter=',', skiprows=1)
```

### Statistical Analysis Pattern
```python
stats = {
    'mean': np.mean(data),
    'std': np.std(data),
    'min': np.min(data),
    'max': np.max(data)
}
```

### Boolean Filtering Pattern
```python
condition = data > threshold
filtered_data = data[condition]
count = np.sum(condition)
```

### Broadcasting Pattern
```python
# Apply operation to entire array
converted_data = original_data * conversion_factor + offset
```

## Next Steps
Once you've mastered this project:
1. Move to Project 2: Image Processing
2. Try the practice exercises above
3. Experiment with real weather data from APIs
4. Add data visualization using matplotlib

## Troubleshooting

**Common issues:**
- **Import error**: Make sure NumPy is installed (`pip install numpy`)
- **File not found**: The script generates its own data file
- **Array shape errors**: Check data dimensions with `array.shape`
- **Type errors**: Use `array.dtype` to check data types

This project provides a solid foundation in NumPy fundamentals through practical, real-world data analysis!
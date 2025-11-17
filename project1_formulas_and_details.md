# Project 1: Weather Data Analysis - Formulas & Detailed Concepts

## Mathematical Formulas Used

### 1. Statistical Measures

#### Mean (Average)
```
Mean = (x₁ + x₂ + x₃ + ... + xₙ) / n
```
**NumPy:** `np.mean(array)`
**Example:** Average temperature = Sum of all temperatures / Number of days

#### Standard Deviation
```
σ = √[(Σ(xᵢ - μ)²) / n]
```
Where:
- σ = Standard deviation
- xᵢ = Each data point
- μ = Mean of the data
- n = Number of data points

**NumPy:** `np.std(array)`
**Purpose:** Measures how spread out the data is from the mean

#### Variance
```
σ² = Σ(xᵢ - μ)² / n
```
**NumPy:** `np.var(array)`
**Relationship:** Variance = (Standard Deviation)²

#### Percentiles
```
P = (n × k/100) where k is the percentile
```
**NumPy:** `np.percentile(array, k)`
**Example:** 90th percentile means 90% of data is below this value

### 2. Temperature Conversion Formulas

#### Celsius to Fahrenheit
```
°F = (°C × 9/5) + 32
```
**NumPy Implementation:**
```python
fahrenheit = celsius * 9/5 + 32
```

#### Celsius to Kelvin
```
K = °C + 273.15
```
**NumPy Implementation:**
```python
kelvin = celsius + 273.15
```

#### Fahrenheit to Celsius
```
°C = (°F - 32) × 5/9
```

### 3. Correlation Coefficient
```
r = Σ[(xᵢ - x̄)(yᵢ - ȳ)] / √[Σ(xᵢ - x̄)² × Σ(yᵢ - ȳ)²]
```
Where:
- r = Correlation coefficient (-1 to +1)
- x̄, ȳ = Means of x and y
- Values close to +1: Strong positive correlation
- Values close to -1: Strong negative correlation
- Values close to 0: No correlation

**NumPy:** `np.corrcoef(x, y)[0, 1]`

### 4. Moving Average
```
MA = (x₁ + x₂ + ... + xₙ) / n
```
For each window of n consecutive values

**NumPy Implementation:**
```python
moving_avg = np.convolve(data, np.ones(window)/window, mode='valid')
```

### 5. Range (Peak-to-Peak)
```
Range = Maximum value - Minimum value
```
**NumPy:** `np.ptp(array)` (peak-to-peak)

## Detailed NumPy Concepts

### 1. Array Creation Methods

#### From Lists
```python
# 1D array
temp_data = np.array([20.5, 21.0, 19.8, 22.1])

# 2D array
weather_matrix = np.array([[20.5, 65.2, 0.0],
                          [21.0, 70.1, 2.5]])
```

#### Using Built-in Functions
```python
# Create array of zeros
zeros_array = np.zeros(365)  # 365 days of zeros

# Create array of ones
ones_array = np.ones(12)     # 12 months of ones

# Create range of values
days = np.arange(1, 366)     # Days 1 to 365

# Create evenly spaced values
angles = np.linspace(0, 2*np.pi, 365)  # For seasonal patterns
```

### 2. Array Indexing and Slicing

#### Basic Indexing
```python
temperature = np.array([15.2, 16.8, 14.5, 18.9, 20.1])

# Single element
first_day = temperature[0]        # 15.2
last_day = temperature[-1]       # 20.1

# Multiple elements
first_three = temperature[0:3]    # [15.2, 16.8, 14.5]
last_two = temperature[-2:]      # [18.9, 20.1]
```

#### Advanced Slicing
```python
# Every other element
every_other = temperature[::2]    # [15.2, 14.5, 20.1]

# Reverse array
reversed_temp = temperature[::-1] # [20.1, 18.9, 14.5, 16.8, 15.2]

# Seasonal slicing (assuming 365 days)
winter = temperature[0:60]        # First 60 days (winter)
spring = temperature[60:152]      # Days 60-151 (spring)
```

### 3. Boolean Indexing (Masking)

#### Creating Boolean Masks
```python
temperature = np.array([15.2, 25.8, 30.5, 18.9, 35.1])

# Create boolean mask
hot_days = temperature > 25       # [False, True, True, False, True]
cold_days = temperature < 20      # [True, False, False, True, False]
```

#### Using Boolean Masks
```python
# Filter data
hot_temperatures = temperature[hot_days]     # [25.8, 30.5, 35.1]
count_hot_days = np.sum(hot_days)           # 3

# Combined conditions
very_hot = temperature > 30                  # [False, False, True, False, True]
hot_and_very_hot = np.logical_and(hot_days, very_hot)
```

#### Logical Operations
```python
# AND operation
hot_and_humid = np.logical_and(temperature > 25, humidity > 70)

# OR operation
extreme_temp = np.logical_or(temperature > 35, temperature < 0)

# NOT operation
moderate_temp = np.logical_not(temperature > 30)
```

### 4. Statistical Functions Details

#### Aggregation Functions
```python
data = np.array([10, 15, 20, 25, 30])

# Basic statistics
mean_val = np.mean(data)          # 20.0
median_val = np.median(data)      # 20.0
sum_val = np.sum(data)           # 100
min_val = np.min(data)           # 10
max_val = np.max(data)           # 30

# Position of min/max
min_index = np.argmin(data)       # 0
max_index = np.argmax(data)       # 4
```

#### Advanced Statistics
```python
# Percentiles
q25 = np.percentile(data, 25)     # 25th percentile
q75 = np.percentile(data, 75)     # 75th percentile
iqr = q75 - q25                   # Interquartile range

# Counting
non_zero_count = np.count_nonzero(data)
zero_count = np.count_nonzero(data == 0)
```

### 5. Array Broadcasting

#### Scalar Operations
```python
temperature_c = np.array([0, 10, 20, 30, 40])

# Add scalar to all elements
temp_plus_5 = temperature_c + 5   # [5, 15, 25, 35, 45]

# Multiply all elements
temp_doubled = temperature_c * 2  # [0, 20, 40, 60, 80]

# Temperature conversion (broadcasting)
temp_f = temperature_c * 9/5 + 32 # [32, 50, 68, 86, 104]
```

#### Array Operations
```python
temp_morning = np.array([15, 18, 22, 25])
temp_evening = np.array([20, 23, 27, 30])

# Element-wise operations
temp_difference = temp_evening - temp_morning  # [5, 5, 5, 5]
temp_average = (temp_morning + temp_evening) / 2
```

### 6. Data Loading and Saving

#### Loading from CSV
```python
# Simple loading
data = np.loadtxt('weather.csv', delimiter=',', skiprows=1)

# Structured loading with column names
data = np.loadtxt('weather.csv', delimiter=',', skiprows=1,
                  dtype={'names': ('date', 'temp', 'humidity'),
                         'formats': ('U10', 'f4', 'f4')})

# Access columns
temperature = data['temp']
humidity = data['humidity']
```

#### Saving to CSV
```python
# Save single array
np.savetxt('temperatures.csv', temperature, delimiter=',')

# Save multiple arrays
combined_data = np.column_stack((temperature, humidity, precipitation))
np.savetxt('weather_data.csv', combined_data, delimiter=',',
           header='Temperature,Humidity,Precipitation')
```

## Weather Analysis Specific Formulas

### 1. Heat Index Calculation
```
HI = c₁ + c₂T + c₃R + c₄TR + c₅T² + c₆R² + c₇T²R + c₈TR² + c₉T²R²
```
Where:
- T = Temperature in °F
- R = Relative Humidity (%)
- c₁ to c₉ are constants

### 2. Dew Point Calculation
```
Td = T - ((100 - RH)/5)
```
Simplified formula where:
- Td = Dew point
- T = Temperature
- RH = Relative humidity

### 3. Seasonal Pattern Generation
```python
# Sinusoidal pattern for temperature
seasonal_temp = base_temp + amplitude * np.sin(2 * np.pi * day_of_year / 365)
```

### 4. Moving Average for Smoothing
```python
def moving_average(data, window_size):
    """Calculate moving average"""
    return np.convolve(data, np.ones(window_size)/window_size, mode='valid')

# 7-day moving average
smooth_temp = moving_average(daily_temp, 7)
```

## Common Array Operations

### 1. Reshaping Arrays
```python
# 1D to 2D
daily_data = np.arange(365)
monthly_data = daily_data.reshape(12, -1)  # 12 months, auto-calculate days

# Flatten array
flat_data = monthly_data.flatten()
```

### 2. Concatenating Arrays
```python
# Combine arrays
winter_temp = np.array([5, 3, 7, 2])
summer_temp = np.array([25, 28, 30, 27])
yearly_temp = np.concatenate([winter_temp, summer_temp])

# Stack arrays
temp_humidity = np.column_stack([temperature, humidity])
```

### 3. Sorting and Searching
```python
# Sort array
sorted_temp = np.sort(temperature)

# Get sorting indices
sort_indices = np.argsort(temperature)

# Find values
hot_day_indices = np.where(temperature > 30)
```

## Performance Tips

### 1. Vectorization vs Loops
```python
# Slow (Python loop)
result = []
for temp in temperature:
    result.append(temp * 9/5 + 32)

# Fast (NumPy vectorization)
result = temperature * 9/5 + 32
```

### 2. Memory Efficient Operations
```python
# In-place operations (saves memory)
temperature *= 1.1  # Increase by 10%
temperature += 5    # Add 5 degrees

# Copy when needed
temp_backup = temperature.copy()
```

### 3. Boolean Operations
```python
# Efficient counting
hot_days_count = np.sum(temperature > 25)  # Faster than len()

# Efficient filtering
extreme_temps = temperature[np.abs(temperature - np.mean(temperature)) > 2*np.std(temperature)]
```

## Error Handling and Data Validation

### 1. Check Array Properties
```python
print(f"Array shape: {temperature.shape}")
print(f"Array dtype: {temperature.dtype}")
print(f"Array size: {temperature.size}")
print(f"Array dimensions: {temperature.ndim}")
```

### 2. Handle Missing Data
```python
# Check for NaN values
has_nan = np.isnan(temperature).any()

# Remove NaN values
clean_temp = temperature[~np.isnan(temperature)]

# Replace NaN with mean
temperature[np.isnan(temperature)] = np.nanmean(temperature)
```

### 3. Data Range Validation
```python
# Check for reasonable temperature range
valid_temp = np.logical_and(temperature >= -50, temperature <= 60)
invalid_count = np.sum(~valid_temp)

if invalid_count > 0:
    print(f"Found {invalid_count} invalid temperature readings")
```

## Summary of Key Learning Points

1. **Arrays are faster than lists** for numerical operations
2. **Broadcasting** allows operations between arrays of different shapes
3. **Boolean indexing** is powerful for filtering data
4. **Vectorization** eliminates the need for explicit loops
5. **Statistical functions** provide quick insights into data
6. **Memory efficiency** matters for large datasets
7. **Data validation** prevents errors in analysis

Ye comprehensive guide aapko Project 1 ke saare concepts aur formulas samjhane ke liye hai!
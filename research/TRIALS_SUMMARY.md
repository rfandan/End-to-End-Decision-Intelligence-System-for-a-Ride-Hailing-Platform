# Research Trials Documentation: Data Preprocessing & Analysis (Detailed)

This document provides a technical reference for the ride-hailing data pipeline developed in `research/trials.ipynb`.

---

## 1. Memory Optimization (Strategic Downcasting)
To handle 150k rows efficiently, numerical types were downcasted:
```python
float_32_cols = ['Avg VTAT', 'Avg CTAT', 'Driver Ratings', 'Customer Rating', 
                 'Cancelled Rides by Customer', 'Cancelled Rides by Driver', 
                 'Incomplete Rides', 'Booking Value', 'Ride Distance']

for col in float_32_cols:
    df[col] = df[col].astype('float32') # float32 used for smaller ranges like ratings
```

## 2. Feature Engineering Logic

### Temporal Categorization
We binned the 24-hour cycle into business-relevant slots:
```python
def get_time_slot(hour):
    if 6 <= hour < 11: return 'Morning Rush'
    elif 11 <= hour < 16: return 'Afternoon'
    elif 16 <= hour < 21: return 'Evening Rush'
    else: return 'Night'

df['time_slot'] = pd.Categorical(df['hour'].apply(get_time_slot),
                                 categories=['Morning Rush', 'Afternoon', 'Evening Rush', 'Night'],
                                 ordered=True)
```

### Historical Profiling (Behavioral Features)
Calculated historical behavior per `Customer ID` to provide the model with "memory":
```python
# Rate at which this customer cancels
df['customer_cancel_rate'] = df.groupby('Customer ID')['Cancelled Rides by Customer'].transform('mean')

# Rate at which drivers cancel on this specific customer
df['driver_cancel_rate'] = df.groupby('Customer ID')['Cancelled Rides by Driver'].transform('mean')
```

## 3. Advanced Imputation Strategy
We avoided simple mean/median filling because a "Bike" ride distance is fundamentally different from a "Premier Sedan".

```python
# Hierarchical grouped median imputation
cols_to_fill_by_group = ['Avg VTAT', 'Avg CTAT', 'Ride Distance', 'Booking Value']

for col in cols_to_fill_by_group:
    # 1. Fill using median of the specific Vehicle Type
    df[col] = df[col].fillna(df.groupby('Vehicle Type')[col].transform('median'))
    
    # 2. Global fallback for any remaining edge cases
    df[col] = df[col].fillna(df[col].median())
```

## 4. Statistical Normalization
The `fare_per_km` feature was highly right-skewed, which can bias many ML algorithms.

```python
# Natural log transformation to handle skewness
df['log_fare_per_km'] = np.log1p(df['fare_per_km'])
```
*   **Finding**: The skewness dropped from a high positive value to near-zero (~0.2-0.5), making it much better for linear and distance-based models.

## 5. Summary of Conclusions
- **Synthetic Data**: The uniform distributions and perfectly balanced categorical counts confirm the data is synthetic.
- **Leakage Warning**: Ensure that when building the modular pipeline, the `cancel_rates` are calculated using a **rolling window** or **expanding window** to avoid target leakage (using future information to predict the past).
- **Target Variable**: `any_cancellation` is the most robust target for a binary classification task to predict if a ride will fail.

---
**Reference**: See `research/trials.ipynb` for the iterative exploration that led to these choices.

# Simple house-price predictor

This example trains a linear regression model from `housing_data.csv` using
four features: area, bedrooms, bathrooms, and house age.

The included CSV is synthetic demo data, not real market data. Replace it with
local, recent house sales for meaningful estimates. Keep the header and columns:
`area_sqft,bedrooms,bathrooms,age_years,price_usd`.

## Run

Install the dependency:

```powershell
python -m pip install -r requirements.txt
```

Train on the included data and predict the default example (1,800 sq ft,
3 bedrooms, 2 bathrooms, 10 years old):

```powershell
python house_price_model.py
```

Provide a different house or training CSV:

```powershell
python house_price_model.py --area 2200 --bedrooms 4 --bathrooms 3 --age 8
python house_price_model.py --data my_sales.csv --area 2200 --bedrooms 4 --bathrooms 3 --age 8
```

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

## Build and run with Docker

Install and start Docker Desktop, then open a terminal in this project folder.
Build the image:

```powershell
docker build -t house-price-predictor .
```

Run the default prediction:

```powershell
docker run --rm house-price-predictor
```

Pass different house details:

```powershell
docker run --rm house-price-predictor --area 2200 --bedrooms 4 --bathrooms 3 --age 8
```

The image includes the bundled `housing_data.csv`. To use another training CSV,
mount its folder and pass its path inside the container:

```powershell
docker run --rm -v "${PWD}:/data" house-price-predictor --data /data/my_sales.csv --area 2200 --bedrooms 4 --bathrooms 3 --age 8
```

## Publish to Docker Hub with GitHub Actions

Create a Docker Hub repository named `house-price-predictor`. In GitHub, add
these repository secrets under **Settings → Secrets and variables → Actions**:

- `DOCKERHUB_USERNAME`: your Docker Hub username
- `DOCKERHUB_TOKEN`: a Docker Hub access token (not your account password)

The workflow in `.github/workflows/docker-publish.yml` runs when changes are
pushed to `main`, when a `v*` version tag is pushed, or when started manually
from the **Actions** tab. It publishes `latest` and `main` tags for `main`
branch pushes, and version tags for version releases.

Commit and push the Dockerfile, workflow, and application files to GitHub. Then
open **Actions → Build and push Docker image** to check the run. After a
successful run, pull the image with:

```powershell
docker pull YOUR_DOCKERHUB_USERNAME/house-price-predictor:latest
```

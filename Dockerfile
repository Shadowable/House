FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY house_price_model.py housing_data.csv ./

RUN useradd --create-home appuser
USER appuser

ENTRYPOINT ["python", "house_price_model.py"]

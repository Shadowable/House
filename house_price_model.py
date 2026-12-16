import argparse
import csv
from pathlib import Path

from sklearn.linear_model import LinearRegression


FEATURES = ("area_sqft", "bedrooms", "bathrooms", "age_years")
TARGET = "price_usd"
DEFAULT_DATA = Path(__file__).with_name("housing_data.csv")


def load_data(csv_path: Path) -> tuple[list[list[float]], list[float]]:
    """Load house features and prices from a CSV file."""
    with csv_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required_columns = set(FEATURES) | {TARGET}
        missing_columns = required_columns - set(reader.fieldnames or ())
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"CSV is missing required columns: {missing}")

        houses = []
        prices = []
        for line_number, row in enumerate(reader, start=2):
            try:
                houses.append([float(row[feature]) for feature in FEATURES])
                prices.append(float(row[TARGET]))
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"Invalid or missing numeric value on CSV line {line_number}"
                ) from error

    if not houses:
        raise ValueError("CSV must contain at least one house")
    return houses, prices


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Train a simple house-price model and estimate a house's price."
    )
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Training CSV")
    parser.add_argument("--area", type=float, default=1800, help="Area in square feet")
    parser.add_argument("--bedrooms", type=float, default=3, help="Number of bedrooms")
    parser.add_argument("--bathrooms", type=float, default=2, help="Number of bathrooms")
    parser.add_argument("--age", type=float, default=10, help="House age in years")
    args = parser.parse_args()

    try:
        houses, prices = load_data(args.data)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    model = LinearRegression()
    model.fit(houses, prices)
    estimated_price = model.predict(
        [[args.area, args.bedrooms, args.bathrooms, args.age]]
    )[0]

    print(f"Trained on {len(houses)} houses from {args.data}")
    print(f"Estimated price: ${estimated_price:,.0f}")
    print("Note: The included training data is synthetic; use local sales data for real estimates.")


if __name__ == "__main__":
    main()

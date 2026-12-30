# Sales Report

Python script that cleans order data and reports revenue by product.

## Business question
How much revenue did we make, and which product earned the most?

## Data
Seven sample orders created for practice, with deliberate problems:
extra spaces, mixed capitalization, a `$` sign and a missing quantity.

## Cleaning steps
- Removed extra spaces and made product names lowercase
- Removed `$` from prices and converted text to numbers
- Skipped rows with an invalid quantity or price, and counted them

## Results
| Product | Revenue |
|---|---|
| Monitor | $200.00 |
| Keyboard | $180.00 |
| Mouse | $175.00 |
| **Total** | **$555.00** |

Monitor was the top product. One row (webcam) was skipped, so the
total does not include that order.

## How to run
Put `sales_report.py` and `orders.csv` in the same folder, then run:

    python sales_report.py

Requires Python 3. No extra libraries to install.

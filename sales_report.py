import csv

def clean_name(txt):
  try:
    return txt.strip().lower()
  except AttributeError:
    return None

def clean_quantity(txt):
  try:
    return int(txt)
  except ValueError:
    return None

def clean_price(txt):
  try:
    return float(txt.replace("$", ""))
  except ValueError:
    return None

with open("orders.csv", newline="") as f:
  total = 0
  totals = {}
  bad_count = 0

  for row in csv.DictReader(f):
    
    price = clean_price(row["price"])
    quantity = clean_quantity(row["quantity"])
    product = clean_name(row["product"])
    if quantity is None or price is None:
      bad_count += 1

    else:
      total += price * quantity 
      totals[product] = totals.get(product, 0) + price * quantity

  print("Total bad rows:", bad_count)
  print("Revenue:", total)

  for product, revenue in totals.items():
    print(f"{product}: ${revenue:.2f}") 
  
  top_product = None
  top_revenue = 0

  for product, revenue in totals.items():
    if revenue > top_revenue:
        top_product = product
        top_revenue = revenue

  print(f"Top product: {top_product} (${top_revenue:.2f})")

# Data

The raw CSV files are not committed to this repo (about 120 MB).

1. Go to the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle (free account needed).
2. Click **Download** and unzip the archive into this `data/` folder.
3. You should have these 9 files here:

```
olist_customers_dataset.csv
olist_geolocation_dataset.csv
olist_order_items_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
olist_orders_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
product_category_name_translation.csv
```

4. From the project root, run `python scripts/setup_db.py` to load them into `olist.duckdb`.

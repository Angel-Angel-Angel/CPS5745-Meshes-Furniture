# Dataset notes

The original Kaggle IKEA dataset (version 2) is linked in README. The CSV mirror contains 3,694 rows and 14 columns as reported in the TidyTuesday source documentation. Price is in Saudi Riyals as of 2020-04-20; dimensions are centimetres. The mirror's README explicitly says the data comes from Kaggle. It does not provide a license statement for the original Kaggle upload. **Before submission, open the Kaggle dataset page and copy its displayed license exactly.**

Cleaning performed in app.py: coerce price to numeric; trim category and product name; remove rows missing item ID, name, category or price; remove empty categories and nonpositive prices; convert item_id to integer; parse online availability to boolean/nullable. No dimensions are imputed because they are not used in the charts.

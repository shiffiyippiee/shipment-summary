# Shipment Summary

This project runs a small Python program in your web browser. It reads `orders.csv`, calculates shipped revenue for each warehouse, counts pending and cancelled orders, and creates `summary.txt`.

## How to open the page

Keep all five project files together in the same folder.

For a quick local test, open a terminal in that folder and run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser. The page needs an internet connection to load Pyodide.

You can also publish the folder with GitHub Pages by following `PUBLISHING.md`.

## How to change the order data

Open `orders.csv` in a spreadsheet program or text editor. Keep the header row and these columns in this order:

`order_id,warehouse,item,quantity,unit_price,status`

Add, edit, or remove order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv` in the same folder as `index.html`, then reload the page.

# Publish the Shipment Summary on GitHub Pages

1. Sign in to GitHub.
2. Create a **new public repository**. Give it a name such as `shipment-summary`.
3. Open the repository.
4. Upload these five files to the top level of the repository:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`

   Do not put them inside another folder.
5. Open the repository's **Settings**.
6. Select **Pages** from the sidebar.
7. Under **Build and deployment**, choose **Deploy from a branch**.
8. For the branch, choose **main**.
9. For the folder, choose **/(root)**.
10. Click **Save**.
11. Wait for GitHub Pages to publish the site. Return to the Pages section and open the website link shown there.

The page loads Pyodide from the internet, so visitors need an internet connection. The first load may take a little time.

## Troubleshooting

### A file is missing

Check that all five files are in the repository's top level, beside `index.html`. Check the spelling and capitalization of `shipment_summary.py` and `orders.csv`. The page fetches those exact filenames from the same folder.

### My changes do not appear yet

Make sure you saved and committed the changed file to the `main` branch. GitHub Pages can take a few minutes to update. Reload the page; if the old version still appears, try a hard refresh or clear the browser cache.

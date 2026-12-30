# SmartCart Clustering System — Interactive Dashboard

An interactive, single-file customer segmentation dashboard built with HTML, CSS, and vanilla JavaScript. It analyzes SmartCart customer data across **all 22 original columns** with zero external library dependencies.

## Features

### 4 Interactive Tabs

1. **Overview & Segments** — Displays high-level KPIs (total customers, preserved columns, active clusters, average income), clickable cluster summary cards, cluster size distribution bars, and recommended marketing strategies.
2. **Interactive Cluster Map** — A canvas scatter plot comparing **Yearly Income vs. Total Spending** with hover inspection, cluster filtering, a live marker for the simulated customer, and a cluster averages profile table.
3. **Live Customer Simulator** — Adjust customer attributes with sliders or quick presets (`VIP Spender`, `Budget Deal Hunter`, `At-Risk Inactive`, `Regular Family`) to predict their segment in real time and plot them on the Cluster Map.
4. **Full 22-Column Dataset** — Explore all 22 original attributes with expanding search, stackable custom filters (`contains`, `=`, `>=`, `<=`), removable filter chips, and CSV export.

### Interactive UI & Micro-Interactions

* **Search Expand** — The dataset search bar smoothly expands on focus or when containing text.
* **Skeleton Handoff** — A brief shimmer skeleton appears when switching between tabs.
* **Tab Pill Glide** — A sliding pill indicator transitions smoothly across active tabs.
* **Toggle Squash** — Cluster filter cards, preset buttons, and the like button use a tactile squash-and-stretch animation.
* **Origin-Aware Menu** — The header `Actions` menu scales in directly from its button corner.
* **Magnetic Button** — Primary action buttons subtly pull toward the cursor on hover.
* **Button to Progress** — `Upload smartcart_customers.csv` and `Run Segment Prediction` morph into progress indicators while running.
* **Velocity Tilt** — Overview metric and cluster cards tilt subtly in 3D on pointer movement.
* **Hold to Confirm** — The `Hold to Reset Filter` button prevents accidental resets by requiring a press-and-hold.

## Dynamic Filtering

On the **Full 22-Column Dataset** tab:

* Click **`+ Add Filter`** to build custom rules on any of the 22 columns (text or numeric comparisons).
* Stack multiple filters together and remove individual rules with the `×` button on each chip.
* Click **`Clear All Filters`** to instantly reset the search bar, active cluster filter, and all custom filter rules.

| Cluster | Segment Name | Profile | Recommended Action |
| :--- | :--- | :--- | :--- |
| **C0** | VIP High Spenders | High income, high wine & meat spending, low recency | Loyalty rewards, early access, and premium bundles |
| **C1** | Regular Family Shoppers | Moderate income, balanced household spending | Family combo packs and repeat-purchase reminders |
| **C2** | Budget Deal Hunters | Lower income, frequent web visits, discount-driven | Flash-sale alerts, coupons, and free-shipping thresholds |
| **C3** | At-Risk / Inactive | High recency (many days since last purchase) | Win-back email campaigns with comeback discounts |

## All 22 Original Columns Preserved

`ID`, `Year_Birth`, `Education`, `Marital_Status`, `Income`, `Kidhome`, `Teenhome`, `Dt_Customer`, `Recency`, `MntWines`, `MntFruits`, `MntMeatProducts`, `MntFishProducts`, `MntSweetProducts`, `MntGoldProds`, `NumDealsPurchases`, `NumWebPurchases`, `NumCatalogPurchases`, `NumStorePurchases`, `NumWebVisitsMonth`, `Complain`, `Response`

## How to Run

1. Save the dashboard file as `index.html`.
2. Double-click `index.html` to open it in any modern browser (Chrome, Edge, Firefox, Safari).
3. *(Optional)* Click **Upload smartcart_customers.csv** in the header to load your own full CSV dataset instead of the built-in 24-row sample.
4. *(Optional)* Use **Actions → Export Current Table CSV** to download the segmented dataset with its assigned cluster column.
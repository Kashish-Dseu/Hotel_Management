# Hotel Management System

A **menu-driven Python application** for managing core hotel operations — including customer records, room bookings, laundry billing, and restaurant orders. Built using `pandas` for data handling and `matplotlib` for visualisation.

---

## Repository Structure

```
Hotel_Management/
├── hotel.py           # Main application script
├── mukesh.csv         # Customer records dataset
├── roomtype.csv       # Room types and rent data
├── laundry.csv        # Laundry service price list
└── RESTUARANT.csv     # Restaurant menu and prices
```

---

## Features

The system presents an interactive console menu with the following options:

| # | Option | Description |
|---|--------|-------------|
| 1 | About the project | Displays project description |
| 2 | Show all customer details | Reads and prints all customer records |
| 3 | Show details with renamed columns | Displays customer data with user-friendly column names |
| 4 | Show customer details by name | Sorts and displays customer records alphabetically |
| 5 | Show types of rooms available | Lists all room types with bar chart visualisation |
| 6 | Ask customer's room choice & calculate charges | Calculates total rent based on room type & duration |
| 7 | Rent increment | Increases all room rents by ₹500 |
| 8 | List laundry charges table | Displays laundry price list with bar chart |
| 9 | Show laundry bill | Calculates laundry bill based on item type & quantity |
| 10 | Show restaurant menu | Displays food menu with bar chart |
| 11 | Restaurant bill | Calculates food bill based on item choice & quantity |
| 12 | Exit | Exits the application |

---

## Room Types & Rates

| Room Type | Total Rooms | Rent per Night |
|-----------|-------------|----------------|
| Single    | 18          | ₹2,000         |
| Double    | 13          | ₹3,000         |
| Triple    | 10          | ₹4,000         |
| King Size | 5           | ₹7,000         |

---

## Restaurant Menu

| Item    | Price  |
|---------|--------|
| Tea     | ₹20    |
| Coffee  | ₹50    |
| Soup    | ₹250   |
| Pasta   | ₹150   |
| Burger  | ₹75    |

---

## Laundry Charges

| Item    | Price per Piece |
|---------|-----------------|
| Shirt   | ₹75             |
| Trouser | ₹100            |
| Suit    | ₹150            |
| Saree   | ₹200            |
| Other   | ₹300            |

---

## Steps to Run 

### Prerequisites

- Python 3.x
- Required libraries:
  ```bash
  pip install pandas matplotlib
  ```

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kashish-Dseu/Hotel_Management.git
   cd Hotel_Management
   ```

2. **Update file paths in `hotel.py`**

   The CSV files are currently referenced with absolute paths (e.g., `C:/Users/Admin/Documents/`). Update each path to use relative paths so the project works on any machine:

   ```python
   # Replace this:
   df = pd.read_csv("C:/Users/Admin/Documents/mukesh.csv", index_col=0)

   # With this:
   df = pd.read_csv("mukesh.csv", index_col=0)
   ```

   Do this for all four CSV files: `mukesh.csv`, `roomtype.csv`, `laundry.csv`, and `RESTUARANT.csv`.

3. **Run the application**
   ```bash
   python hotel.py
   ```

4. **Interact with the menu** — enter a number (1–12) to choose an option.

---

## Data Files

| File | Description |
|------|-------------|
| `mukesh.csv` | Customer records — name, address, phone, check-in & check-out dates |
| `roomtype.csv` | Room inventory — room type, count, and rent per night |
| `laundry.csv` | Laundry service — item names and prices |
| `RESTUARANT.csv` | Restaurant menu — food items and prices |

---

## Technologies Used

- **Python 3** — Core programming language
- **pandas** — Data loading, manipulation, and display
- **matplotlib** — Bar chart visualisations for rooms, laundry, and restaurant data
- **CSV** — Lightweight flat-file data storage

---

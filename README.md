# DroneDash CLE 

Autonomous drone delivery order desk and fleet manager for the greater Cleveland metropolitan area.

---

## Choose one of the options to run the code

* **[Option 1](#option-1-easiest--fastest-using-uv--recommended)**: If you use `uv` (zero configuration).
* **[Option 2](#option-2-standard-python--pip)**: Standard Python without a virtual environment.
* **[Option 3](#option-4-github-codespaces)**: If you are running inside a GitHub Codespace in your web browser.

---

### Option 1: Easiest & Fastest (Using `uv`)

If you have [`uv`](https://docs.astral.sh/uv/) installed:

```bash
uv run app.py
```

*That is literally all! `uv` automatically manages the environment, installs Flask, and starts the web server.*

* To run the automated tests:
  ```bash
  uv run test_orders.py
  ```

---

### Option 2: Standard Python & pip

If you already have Python 3.10+ installed and want to run directly:

1. Open your terminal in this repository folder (`se-ddos`).
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(If `pip` gives an error or is not found, try: `python -m pip install -r requirements.txt` or `python3 -m pip install -r requirements.txt`)*
3. Run the application:
   ```bash
   python app.py
   ```
   *(On Mac or Linux, use `python3 app.py` if `python` defaults to Python 2)*
4. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your web browser.

---

### Option 3: GitHub Codespaces

If you are using a browser-based GitHub Codespace:

1. Look at the bottom panel for the **Terminal** tab.
2. In the terminal, run:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```
3. A popup will appear in the lower-right corner saying **"Your application running on port 5000 is available."** Click **Open in Browser**.

---

## Accounts & Testing the App

Once `python app.py` is running, open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

### 1. Log in as Operator (Fleet Desk)
* **Email**: `operator@kent.edu`
* **Password**: `password`
* **What you can do**: View incoming orders across all Cleveland landing pads, filter orders by delivery status or station, and assign available drones to dispatch deliveries.

### 2. Log in as Customer
* On the login page, click **"Create an account"**.
* Fill out your name, email, and password.
* **What you can do**: Schedule drone delivery orders, select origin and destination pads, specify time windows, and track live status.

### 3. Stop the Server
* In your terminal window, press `Ctrl + C`.

---

## Running Automated Tests

Run the test suite anytime to verify that database persistence, order scheduling, validation, and role permissions work:

* **With uv**:
  ```bash
  uv run test_orders.py
  ```
* **With Python**:
  ```bash
  python -m unittest test_orders.py
  ```

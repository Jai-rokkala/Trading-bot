# 🚀 Binance Futures Testnet Trading Bot

## 📌 Overview

This is a CLI-based Python trading bot that interacts with Binance Futures Testnet (USDT-M).
It allows users to place MARKET and LIMIT orders with proper validation, logging, and error handling.

---

## ⚙️ Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL
* CLI-based input using argparse
* Input validation
* Structured project architecture
* Logging of API requests, responses, and errors
* Exception handling for invalid input and API failures

---

## 🏗️ Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── cli.py
│
├── logs/
│   └── app.log
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🔧 Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Create Virtual Environment

```
python -m venv venv
```

Activate:

* Windows:

```
venv\Scripts\activate
```

* Mac/Linux:

```
source venv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Create a `.env` file:

```
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

---

## ▶️ Usage

### MARKET Order

```
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000
```

---

## 📄 Output Example

```
📤 Order Request:
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}

✅ Order Response:
Order ID: 123456
Status: FILLED
Executed Qty: 0.001
Avg Price: 65000
```

---

## 🧾 Logging

Logs are stored in:

```
logs/app.log
```

Includes:

* API requests
* API responses
* Errors

---

## ⚠️ Assumptions

* Only Binance Futures Testnet is used
* Supported order types: MARKET, LIMIT
* LIMIT orders must respect market price rules

---

## 📌 Notes

* Testnet behavior may differ from live trading
* MARKET orders may show `NEW` status briefly before execution

---

## 📦 Requirements

* Python 3.x
* python-binance
* python-dotenv

# Budget Category Project

This project implements a simple **budgeting system** in Python, allowing you to manage categories such as Food, Clothing, and Entertainment. It includes functionality to deposit, withdraw, transfer funds, and visualize spending with a text-based chart.

---

## Features

* **Category Class**

  * Track deposits, withdrawals, and balances per category
  * Transfer funds between categories
  * Automatically check available balance before spending
  * Display a formatted ledger for each category

* **Expenditure Tracking**

  * Calculate the total spending for each category

* **Spending Chart**

  * Generate a text-based bar chart showing the percentage spent per category (up to 4 categories)

---

## Usage

### 1. Create a Category

```python
from budget import Category, create_spend_chart

food = Category("Food")
clothing = Category("Clothing")
entertainment = Category("Entertainment")
```

### 2. Add Deposits and Withdrawals

```python
food.deposit(1000, "Initial deposit")
food.withdraw(200, "Groceries")
clothing.deposit(500, "Allowance")
clothing.withdraw(150, "Clothes")
entertainment.deposit(300, "Pocket money")
entertainment.withdraw(50, "Movies")
```

### 3. Transfer Funds Between Categories

```python
food.transfer(100, entertainment)
```

### 4. Print a Category Ledger

```python
print(food)
```

Example Output:

```
*************Food*************
Initial deposit         1000.00
Groceries               -200.00
Transfer to Entertainment -100.00
Total: 700.00
```

### 5. Generate a Spending Chart

```python
print(create_spend_chart([food, clothing, entertainment]))
```

Example Output:

```
Percentage spent by category
100|          
 90|          
 80|          
 70|          
 60| o        
 50| o        
 40| o        
 30| o  o     
 20| o  o  o  
 10| o  o  o  
  0| o  o  o  
    -----------
     F  C  E  
     o  l  n  
     o  o  t  
     d  t  e  
        h  r  
        i  t  
        n  a  
        g  i  
           n  
           m  
           e  
           n  
           t  
```

---

## Files

* **`Budget.py`** → Contains the `Category` class and helper functions (`expenditure`, `create_spend_chart`)
* **`README.md`** → Project documentation

---

## Requirements

* Python 3.6+
* No external libraries needed

---

## Notes

* The chart supports up to **4 categories**.
* Ledger entries automatically truncate descriptions longer than 23 characters.

---

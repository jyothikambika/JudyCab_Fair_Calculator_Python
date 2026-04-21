# 🚖 JudyCab Fare Calculator

## 📌 Overview

JudyCab Fare Calculator is a Python-based console application that calculates cab fares based on distance, vehicle type, and time of travel. It also includes surge pricing during peak hours.

This project demonstrates basic programming concepts like functions, loops, conditional statements, and exception handling.

---

## ⚙️ Features

* Multiple vehicle types supported (Economy, Premium, SUV)
* Fare calculation based on distance
* Surge pricing (1.5x) during peak hours (5 PM – 8 PM)
* Input validation and error handling
* User-friendly interactive console program

---

## 🚗 Vehicle Pricing

| Vehicle Type | Rate per KM (₹) |
| ------------ | --------------- |
| Economy      | 10              |
| Premium      | 18              |
| SUV          | 25              |

---

## ⏰ Surge Pricing

* Applied between 17:00 to 20:00
* Multiplier: 1.5x

---

## 🧠 How It Works

1. User inputs:

   * Distance (km)
   * Vehicle type
   * Time (0–23 hours)

2. Program:

   * Validates inputs
   * Calculates base fare
   * Applies surge pricing if applicable

3. Output shows:

   * Distance
   * Vehicle type
   * Base fare
   * Surge status
   * Final fare

---

## ▶️ How to Run

1. Install Python (if not already installed)
2. Save the file as:

   ```
   judycab.py
   ```
3. Run the program:

   ```
   python judycab.py
   ```

---

## 💻 Example Output

```
====== JudyCab Fare Estimator ======
Enter distance (km): 10
Enter vehicle type (Economy/Premium/SUV): Economy
Enter time in hours(0-23): 18

------ Price Receipt ------
Distance: 10.0 km
Vehicle: Economy
Base Fare: ₹ 100.0
Surge Applied: YES (Peak hours)
Final Fare: ₹ 150.0
---------------------------
```

---

## ❗ Error Handling

* Distance must be greater than 0
* Hour must be between 0 and 23
* Invalid vehicle types are rejected
* Non-numeric inputs are handled using try-except

---

## 📂 Project Structure

```
JudyCab_Fare_Calculator_Python/
│── JudyCab Fare Calculator.py
│── README.md
```

---

## 🚀 Future Improvements

* Add graphical interface (GUI)
* Integrate real-time pricing APIs
* Add discounts and coupons
* Store ride history

---

## 👨‍💻 Author

R. Jyothi kambika


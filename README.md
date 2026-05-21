# Interactive Smart E-Commerce System

## 📌 Project Overview
[cite_start]This project is a terminal-based application designed to demonstrate advanced Object-Oriented Programming (OOP) concepts in a real-world e-commerce scenario[cite: 4, 5]. [cite_start]It allows users to browse products, manage a shopping cart, and perform a "Smart Checkout" with automated logic[cite: 7].

## 🚀 Features
* [cite_start]**Dual Product Catalog:** Support for both physical and digital goods[cite: 8].
* [cite_start]**Dynamic Shopping Cart:** Users can add items by ID or Name and view their cart neatly formatted[cite: 9, 10].
* [cite_start]**Smart Checkout:** Automatically calculates totals using specialized discount and shipping logic[cite: 11, 28].
* [cite_start]**Robust Error Handling:** The system handles non-numeric inputs and invalid selections gracefully without crashing[cite: 31].

## 🏗️ Technical Implementation
[cite_start]This system is built using four core programming pillars as required by the assignment[cite: 47, 48]:

1. [cite_start]**Blueprint (Abstraction):** A general template (Abstract Base Class) defines the structure for all products but cannot be created directly[cite: 15, 16].
2. [cite_start]**Specialization (Inheritance):** Specific classes for `PhysicalProduct` (adds shipping weight) and `DigitalProduct` (adds file size)[cite: 19, 20, 21].
3. **Data Protection (Encapsulation):** Sensitive data like `price` and `stock` are protected. [cite_start]Dedicated functions validate inputs to prevent illogical values like negative prices[cite: 22, 23, 24].
4. [cite_start]**Smart Behavior (Polymorphism):** Every item responds to the same `apply_discount()` call in its own unique way (e.g., digital items get 20% off, while physical items get 10% off plus shipping fees)[cite: 25, 27, 28].

## 🛠️ How to Run
1. Ensure you have **Python 3.x** installed.
2. Download the `main.py` file.
3. Open your terminal or VS Code terminal.
4. Run the program using:
   ```bash
   python main.py
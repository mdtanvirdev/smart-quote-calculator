# Smart Quote Calculator

A Python program that creates a simple customer quote based on service price and quantity.

## Features

- Accepts customer name and service
- Calculates subtotal based on price and quantity
- Gives a 15% discount for orders of $1000 or more
- Gives a 10% discount for orders of $500 or more
- Calculates 10% GST after the discount
- Calculates the final quote total

## Discount Rules

- $1000 or more: 15% discount
- $500 to $999.99: 10% discount
- Below $500: No discount

## Example

Customer: Tanvir  
Service: Web Design  
Price per service: $250  
Quantity: 5  

Subtotal: $1250.00  
Discount: $187.50  
GST: $106.25  
Total: $1168.75

## Built With

- Python

## What I Learned

This project helped me practise:

- Python variables
- User input
- `float()` and `int()`
- Mathematical calculations
- `if`, `elif`, and `else`
- f-strings
- Formatting numbers to two decimal places
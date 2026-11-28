# Retail Billing with Multiple Discount Rules

## 1. Problem Statement
The Retail Billing System is designed to process customer purchases involving multiple products and quantities. It calculates product-wise costs, applies category-specific taxes, provides discounts based on predefined purchase thresholds, and enforces maximum concession limits to generate an accurate itemized invoice.

## 2. Objectives
- Process multiple products in a single transaction.
- Calculate product costs based on quantity and unit price.
- Apply category-specific tax rates.
- Apply discounts based on purchase thresholds.
- Enforce maximum discount or concession limits.
- Calculate the final payable amount.
- Generate a detailed itemized invoice.

## 3. Input Requirements
The system accepts the following details:

- Customer Name
- Product Name
- Product Category
- Product Quantity
- Unit Price
- Category-Specific Tax Rate
- Discount Eligibility
- Discount Threshold
- Maximum Concession Limit

## 4. Billing Calculation
The total retail bill is calculated using the following components:

- **Product Subtotal:** Unit price multiplied by product quantity.
- **Category-Specific Tax:** Tax calculated according to the product category.
- **Threshold Discount:** Discount applied when the purchase amount reaches the specified threshold.
- **Maximum Concession Limit:** Ensures that the total discount does not exceed the predefined maximum limit.

**Item Total = Quantity × Unit Price**

**Final Bill = Subtotal + Total Tax - Total Discount**

## 5. Discount Rules
The system applies multiple discount conditions:

- Check whether the purchase amount meets the discount threshold.
- Apply the corresponding discount percentage.
- Calculate discounts according to predefined rules.
- Ensure the total concession does not exceed the maximum permitted limit.
- Calculate the final payable amount after discounts and taxes.

## 6. Tax Calculation
Different product categories may have different tax rates.

The system calculates taxes separately for each category and adds them to the subtotal to determine the total tax amount.

## 7. Technologies Used
- Programming Language: Python
- Concepts Used:
  - Variables and Data Types
  - Conditional Statements
  - Loops
  - Lists and Dictionaries
  - Functions
  - Arithmetic Operations
  - Input Validation
  - Sorting and Comparisons
  - String Formatting

## 8. Algorithm
1. Start the program.
2. Enter customer details.
3. Accept the number of products.
4. Enter product names, categories, quantities, and unit prices.
5. Calculate the subtotal for each product.
6. Apply category-specific tax rates.
7. Calculate the total purchase amount.
8. Check discount eligibility based on purchase thresholds.
9. Apply applicable discount rules.
10. Validate the maximum concession limit.
11. Calculate the final payable amount.
12. Generate an itemized invoice.
13. Display product-wise and overall billing details.
14. Stop the program.

## 9. Expected Output
The program displays:
- Customer details.
- Product names and categories.
- Product quantities and unit prices.
- Individual product subtotals.
- Category-specific tax amounts.
- Applied discount details.
- Maximum concession validation.
- Total subtotal.
- Total tax amount.
- Final discount amount.
- Final payable bill.
- Itemized invoice.

## 10. Conclusion
This project demonstrates how Python can be used to automate retail billing operations. It simplifies multiple product calculations, applies category-specific taxes and threshold-based discounts, enforces concession limits, and generates accurate itemized invoices.

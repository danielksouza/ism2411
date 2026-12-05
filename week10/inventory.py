# ISM2411 Module 10 Lab - Inventory List Manager
# Name: Daniel
#
# REFLECTION
#
# Q1: What surprised me most about lists?
# I didn't expect slices to stop one spot before the end number, so [0:3] only
# gives three items. I also didn't expect lists to change in place, so methods
# like append() and sort() update the original list instead of making a new one.
#
# Q2: A business situation where a list beats Excel
# Think of a small shop tracking each day's sales. In Python the numbers sit in
# one list, so sum(), max() and min() give the total and the best and worst days
# in one line each, and I can rerun it whenever new numbers come in.


# --- Exercise 1 ---
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))


# --- Exercise 2 ---
print(inventory[0])                      # first item
print(inventory[-1])                     # last item
print(inventory[len(inventory) // 2])    # middle item, computed from the length


# --- Exercise 3 ---
print(inventory[:3])     # first three items
print(inventory[-2:])    # last two items
print(inventory[::2])    # every other item


# --- Exercise 4 ---
inventory.append("envelope")
print("After append:", inventory)

inventory.remove("tape")
print("After remove:", inventory)

inventory.sort()
print("After sort:", inventory)


# --- Exercise 5 ---
coords = (40.7128, -74.0060)    # NYC
try:
    coords[0] = 99
except TypeError as error:
    print("TypeError:", error)
    print("Tuples can't be changed, so coordinates stay safe from accidental edits.")
print(coords)


# --- Exercise 6 ---
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print(f"Total: {total}")
print(f"Count: {count}")
print(f"Average: {average}")
print(f"Best: {max(sales)}")
print(f"Worst: {min(sales)}")


# --- Exercise 7 ---
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.90, 2))   # 10% off
print("Original:  ", prices)
print("Discounted:", discounted)


# --- Exercise 8 ---
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for day in sales:
    if day > 300:
        high_sales.append(day)
print(high_sales)
print(f"Count: {len(high_sales)}")
print(f"Avg: {sum(high_sales) / len(high_sales):.2f}")

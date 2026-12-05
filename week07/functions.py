# ISM2411 Module 7 Lab - Functions + Debug First, Then Ask
# Name: Daniel
#
# AI DISCLOSURE:
# I used Claude on this lab. I wrote the code and self assessment, but used 
# claude to help on some ofthe fixes for broken_sales.py and reviewed it after.
#
# SELF-ASSESSMENT
#
# Q1: The first bug I caught was the missing colon after "for sale in sales."
# I found it from the traceback, since Python flags a SyntaxError before running
# anything. That tells me I lean on error messages first, and I'm weaker at
# logic bugs like total = sale, which don't crash. I should trace values with
# print() more often.
#
# Q2: apply_discount takes a price (a number) and a tier ("gold", "silver" or
# "bronze") and returns the price after the tier's discount: 15%, 10% or 5% off.
# Any other tier gets no discount, so the price comes back unchanged. Someone
# could use it without reading the code, since the name and inputs are clear.


# --- Exercise 1 ---

# Define calculate_tax function
def calculate_tax(price, rate):
    return price * rate

# Calling the function
tax1 = calculate_tax(100, 0.07)
tax2 = calculate_tax(250, 0.08)

print(f"Tax on $100 at 7%: ${tax1:.2f}")
print(f"Tax on $250 at 8%: ${tax2:.2f}")
print(f"Another Tax: ${calculate_tax(150, 0.05):.2f}")


# --- Exercise 2 ---

def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85  # 15% discount
    elif tier == "silver":
        return price * 0.90  # 10% discount
    elif tier == "bronze":
        return price * 0.95  # 5% discount
    else:
        return price  # no discount

# Calling the function
price = 200
tiers = ["gold", "silver", "bronze", "none"]

for tier in tiers:
    print(f"{tier + ':':<8}${apply_discount(price, tier):.2f}")


# --- Exercise 3 ---

# Write it out manually first, then refactor into a function
discounted = apply_discount(200, "gold")
tax = calculate_tax(discounted, 0.07)
after_tax = discounted + tax
print(f"After gold discount: ${discounted:.2f}")
print(f"After tax: ${after_tax:.2f}")

# Refactor into a function
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    tax = calculate_tax(discounted, tax_rate)
    return discounted + tax

print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')


# --- Exercise 4 ---

orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")


# --- Exercise 5 ---

# Fixed version of broken_sales.py. It had 3 bugs.
sales = [120, 80, 250, 175, 90]

# Bug 1 (logic): "total = sale" replaced total on every pass, so it ended up as
# only the last sale (90). Fix: use "total += sale" to add each sale to the
# running total.
total = 0
for sale in sales:
    total += sale
print(f"Total: ${total}")

# Bug 2 (syntax): the "for sale in sales" line had no colon at the end, so Python
# raised a SyntaxError. Fix: add the colon.
count = 0
for sale in sales:
    count += 1
print(f"Count: {count}")

# Bug 3 (index error): "while i <= len(sales)" lets i reach 5, but the list only
# has indexes 0-4, so sales[5] raised an IndexError. Fix: use "<" so the loop
# stops at the last valid index.
i = 0
while i < len(sales):
    print(sales[i])
    i += 1


# --- Exercise 6 ---

x = 100   # global variable

def double_it():
    x = 999   # local variable - different from global x!
    return x * 2

print(x)            # prints 100 (the global x)
print(double_it())  # prints 1998 (uses the local x = 999, so 999 * 2)
print(x)            # prints 100 (the global x was never changed)

# SCOPE: A variable made inside a function is local, so it exists only while that
# function runs. Even though the function's x has the same name as the global x,
# they are two separate variables. Setting x = 999 inside double_it() does not
# change the global x, which is why x is still 100 after the function runs.

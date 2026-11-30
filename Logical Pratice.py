# 1. Tax Bracket Calculator

def tax_bracket(income: float) -> str:
    if income < 30000:
        return "Low"
    elif income < 100000:
        return "Middle"
    else:
        return "High"


# 2. Loan Eligibility

def eligible_for_loan(age: int, credit_score: int, debt_to_income: float) -> bool:
    if age >= 21 and credit_score >= 650 and debt_to_income < 0.4:
        return True
    else:
        return False


# 3. Discount Determination

def apply_discount(purchase_total: float, is_member: bool) -> float:
    if purchase_total > 200 and is_member:
        return purchase_total * 0.80
    elif purchase_total > 200 and not is_member:
        return purchase_total * 0.90
    elif purchase_total < 200 and is_member:
        return purchase_total * 0.95
    else:
        return purchase_total


# 4. Temperature Advisory

def weather_advice(temp_c: float) -> str:
    if temp_c <= 0:
        return "Wear a coat"
    elif temp_c <= 15:
        return "Light jacket"
    elif temp_c <= 25:
        return "T-shirt"
    else:
        return "Stay hydrated"


# 5. Password Strength Checker

def password_strength(pwd: str) -> str:
    uppercase = any(char.isupper() for char in pwd)
    lowercase = any(char.islower() for char in pwd)
    digit = any(char.isdigit() for char in pwd)
    special = any(char in "!@#$%^&*" for char in pwd)

    count = sum([uppercase, lowercase, digit, special])

    if len(pwd) >= 12 and count == 4:
        return "Strong"
    elif len(pwd) >= 8 and count >= 3:
        return "Medium"
    else:
        return "Weak"


# Test Examples

print(tax_bracket(25000))
print(tax_bracket(50000))
print(tax_bracket(120000))

print(eligible_for_loan(25, 700, 0.3))

print(apply_discount(250, True))
print(apply_discount(250, False))
print(apply_discount(150, True))

print(weather_advice(5))
print(weather_advice(20))
print(weather_advice(30))

print(password_strength("Hello@123456"))
print(password_strength("Hello123"))
print(password_strength("hello"))
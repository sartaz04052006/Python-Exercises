def calculate_interest(principal, rate, time = 1) :
  """
  Calculate and returns the simple interest.
  Formula : SI = (P * R * T) / 100
  """
  return (principal * rate * time) / 100

# Example usage :
p = 1000
r = 5
t = 2
interest = calculate_interest(p, r, t)
print(f"Simple Interest for Principal : {p}, Rate : {r}%, Time : {t} years is {interest}")

# Using default time :
interest_default_time = calculate_interest(p, r)
print(f"Simple Interest for Principal : {p}, Rate : {r}%, Time : 1 year (default) is {interest_default_time}")
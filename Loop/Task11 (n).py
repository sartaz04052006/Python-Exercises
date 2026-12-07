numbers = [10, -5, 0, 25, -12, 8, 0, -3, 15]

positives = 0
negatives = 0
zeros = 0

for num in numbers :
  if num > 0 :
    positives += 1
  elif num < 0 :
    negatives += 1
  else:
    zeros += 1

    print(f"Positive numbers : {positives}")
    print(f"Negative numbers : {negatives}")
    print(f"Zeros : {zeros}")

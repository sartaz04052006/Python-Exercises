def generate_fibonacci(n) :
  if n <= 0 :
    return []
  elif n == 1 :
    return [0]

  sequence = [0, 1]
  while len(sequence) < n :
    sequence.append(sequence[-1] + sequence[-2])
  return sequence

  # Choose the number of terms
  n_terms = 10
  fib_sequence = generate_fibonacci(n_terms)
  print(f"The first {n_terms} terms of the Fibonacci sequence are : ")
  print(fib_sequence)
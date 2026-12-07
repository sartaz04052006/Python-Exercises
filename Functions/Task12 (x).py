def student_info(**kwargs) :
  """
  Accepts multiple keyword arguments and displays student information.
  """
  print("--- Student Information ---")
  for key, value in kwargs.items() :
    # Formatting key to be capitalization-friendly (e.g., 'first_name' -> 'First Name')
    formatted_key = key.replace('_', ' ').title()
    print(f"{formatted_key} : {value}")

# Example usage :
student_info(name = "Sameer", age = 20, course = "Robotics and Mechatronics Engineering", grade = "A")
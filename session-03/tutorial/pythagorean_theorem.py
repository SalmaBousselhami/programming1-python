a = 5
b = 12
a_squared = a ** 2
b_squared = b ** 2
sum_of_squares = a_squared + b_squared
c = sum_of_squares ** 0.5
print(f"Pythagorean Theorem is: a² + b² = c²\nSo: Side a = {a:.2f} and Side b = {b:.2f}\nStep 1: Square both shorter sides: a² = {a_squared:.2f} and b² = {b_squared:.2f}\nStep 2: Add the squared values: a² + b² = {a_squared:.2f} + {b_squared:.2f} = {sum_of_squares:.2f}\nStep 3: Calculate the square root c  = {sum_of_squares:.2f} ** 0.5 = {c:.2f}")                            
         #a² + b² = c² and we use the square root because we want c itself, not c squared.
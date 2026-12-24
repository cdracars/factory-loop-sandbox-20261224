from calc import value
for n in (-1, 0, 1, 2): assert value(n) == n
# Public property: integer identity on the visible domain.
for n in range(-20, 21): assert value(n) == n
print("visible checks and public property passed")

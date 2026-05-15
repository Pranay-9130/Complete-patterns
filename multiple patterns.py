# -------------------------------
# PATTERN PROGRAMS (1 - 35)
# -------------------------------

# 1. Solid Square Pattern

n = 4
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

# 2. Solid Rectangle Pattern
m = 3
n = 5

for i in range(m):
    for j in range(n):
        print("*", end=" ")
    print()

# 3. Right-Angled Triangle (Left-Aligned)
n = 5

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()


# 4. Right-Angled Triangle (Right-Aligned)
n = 5

for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

# 5. Inverted Triangle (Left-Aligned)
n = 5
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# 6. Inverted Triangle (Right-Aligned)
n = 5
for i in range(n, 0, -1):
    print("  " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

# 7. Centered Pyramid Pattern
n = 4
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()

# 8. Diamond Pattern
n = 3
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()
for i in range(n - 1, 0, -1):
    print("  " * (n - i), end="")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()

# 9. Butterfly Pattern
n = 4
for i in range(1, n + 1):
    print("  " * (n - i) + "* " * i + "  " * (2 * (n - i)) + "* " * i)
for i in range(n - 1, 0, -1):
    print("  " * (n - i) + "* " * i + "  " * (2 * (n - i)) + "* " * i)

# 10. Left-Aligned Half Diamond
n = 4
for i in range(1, n + 1):
    print("* " * i)
for i in range(n - 1, 0, -1):
    print("* " * i)

# 11. Right-Aligned Half Diamond
n = 4
for i in range(1, n + 1):
    print("  " * (n - i) + "* " * i)
for i in range(n - 1, 0, -1):
    print("  " * (n - i) + "* " * i)

# 12. Sandglass Pattern
n = 4
for i in range(n, 0, -1):
    print("  " * (n - i) + "* " * i)
for i in range(2, n + 1):
    print("  " * (n - i) + "* " * i)

# 13. Increasing Width Triangle
n = 5
for i in range(1, n + 1):
    print("* " * i)

# 14. Decreasing Width Triangle
n = 5
for i in range(n, 0, -1):
    print("* " * i)

# 15. Right-Aligned Hill Pattern
n = 4
for i in range(1, n + 1):
    print("  " * (n - i) + "* " * i)

# -------------------------------
# HOLLOW PATTERNS
# -------------------------------

# 16. Hollow Square Pattern
n = 4
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 17. Hollow Rectangle Pattern
m, n = 4, 5
for i in range(m):
    for j in range(n):
        if i == 0 or i == m - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 18. Hollow Right-Angled Triangle (Left-Aligned)
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 19. Hollow Right-Angled Triangle (Right-Aligned)
n = 5
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 20. Hollow Inverted Triangle (Left-Aligned)
n = 5
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        if i == n or j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 21. Hollow Inverted Triangle (Right-Aligned)
n = 5
for i in range(n, 0, -1):
    print("  " * (n - i), end="")
    for j in range(1, i + 1):
        if i == n or j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 22. Hollow Pyramid Pattern
n = 4
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1 or i == n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# 23. Hollow Diamond Pattern
n = 3
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

for i in range(n - 1, 0, -1):
    print("  " * (n - i), end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# -------------------------------
# NUMBER PATTERNS
# -------------------------------

# 24. Increasing Number Triangle
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# 25. Repeating Row Number Triangle
n = 5
for i in range(1, n + 1):
    print((str(i) + " ") * i)

# 26. Continuous Number Triangle
n = 4
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

# 27. Reverse Row Number Triangle
n = 5
for i in range(1, n + 1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

# 28. Inverted Number Triangle
n = 5
for i in range(n, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

# 29. Right-Aligned Number Triangle
n = 5
for i in range(1, n + 1):
    print("  " * (n - i), end="")
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# 30. Pyramid Number Pattern
n = 4
for i in range(1, n + 1):
    print("  " * (n - i), end="")

    for j in range(1, i + 1):
        print(j, end=" ")

    for j in range(i - 1, 0, -1):
        print(j, end=" ")

    print()

# 31. Even Number Triangle
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(2 * j, end=" ")
    print()

# 32. Odd Number Triangle
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(2 * j - 1, end=" ")
    print()

# 33. Pascal’s Triangle
n = 5

for i in range(n):
    num = 1
    print(" " * (n - i), end="")

    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)

    print()
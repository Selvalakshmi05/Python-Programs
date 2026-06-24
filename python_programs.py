# 1. Hello World
print("Hello World")

# 2. Sum of Two Numbers
a=10
b=20
print(a+b)

# 3. Even or Odd
n=5
if n%2==0:
    print("Even")
else:
    print("Odd")

# 4. Largest of Three Numbers
a,b,c=10,20,15
print(max(a,b,c))

# 5. Factorial
n=5
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)

# 6. Fibonacci Series
n=10
a,b=0,1
for i in range(n):
    print(a,end=" ")
    a,b=b,a+b

# 7. Prime Number
n=13
flag=0
for i in range(2,n):
    if n%i==0:
        flag=1
        break
print("Prime" if flag==0 else "Not Prime")

# 8. Palindrome Number
n=121
temp=n
rev=0
while n>0:
    rev=rev*10+n%10
    n//=10
print("Palindrome" if temp==rev else "Not")

# 9. Reverse String
s="python"
print(s[::-1])

# 10. Count Vowels
s="education"
count=0
for i in s:
    if i.lower() in "aeiou":
        count+=1
print(count)

# 11. Sum of Digits
n=1234
s=0
while n:
    s+=n%10
    n//=10
print(s)

# 12. GCD
a,b=12,18
while b:
    a,b=b,a%b
print(a)

# 13. LCM
a,b=12,18
lcm=(a*b)//6
print(lcm)

# 14. Armstrong Number
n=153
temp=n
s=0
while n:
    d=n%10
    s+=d**3
    n//=10
print("Armstrong" if temp==s else "Not")

# 15. Swap Two Numbers
a,b=5,10
a,b=b,a
print(a,b)

# 16. Maximum in List
l=[10,5,25,8]
print(max(l))

# 17. Minimum in List
print(min(l))

# 18. Sort List
l=[5,2,8,1]
l.sort()
print(l)

# 19. Linear Search
l=[10,20,30,40]
x=30
print("Found" if x in l else "Not Found")

# 20. Count Elements
l=[1,2,3,4,5]
print(len(l))

# 21. Count Even Numbers in List
l=[1,2,3,4,5,6]
count=0
for i in l:
    if i%2==0:
        count+=1
print(count)

# 22. Count Odd Numbers in List
count=0
for i in l:
    if i%2!=0:
        count+=1
print(count)

# 23. Second Largest Element
l=[10,20,30,40,50]
l.sort()
print(l[-2])

# 24. Remove Duplicates
l=[1,2,2,3,4,4,5]
print(list(set(l)))

# 25. Check Leap Year
year=2024
if (year%400==0) or (year%4==0 and year%100!=0):
    print("Leap Year")
else:
    print("Not Leap Year")

# 26. Multiplication Table
n=5
for i in range(1,11):
    print(n,"x",i,"=",n*i)

# 27. ASCII Value
ch='A'
print(ord(ch))

# 28. Character is Alphabet or Not
ch='a'
if ch.isalpha():
    print("Alphabet")
else:
    print("Not Alphabet")

# 29. Count Words in String
s="I Love Python"
print(len(s.split()))

# 30. String Length Without len()
s="Python"
count=0
for i in s:
    count+=1
print(count)

# 31. Check Anagram
s1="listen"
s2="silent"
print(sorted(s1)==sorted(s2))

# 32. Convert String to Uppercase
s="python"
print(s.upper())

# 33. Convert String to Lowercase
s="PYTHON"
print(s.lower())

# 34. Remove Spaces
s="Hello World"
print(s.replace(" ",""))

# 35. Count Occurrence of Character
s="banana"
print(s.count('a'))

# 36. Reverse List
l=[1,2,3,4,5]
print(l[::-1])

# 37. List Sum
l=[1,2,3,4,5]
print(sum(l))

# 38. List Average
print(sum(l)/len(l))

# 39. Find Smallest Number
l=[12,5,8,20]
print(min(l))

# 40. Find Largest Number
print(max(l))

# 41. Check Number Positive or Negative
n=-5
if n>0:
    print("Positive")
elif n<0:
    print("Negative")
else:
    print("Zero")

# 42. Decimal to Binary
n=10
print(bin(n))

# 43. Binary to Decimal
b='1010'
print(int(b,2))

# 44. Check Perfect Number
n=28
s=0
for i in range(1,n):
    if n%i==0:
        s+=i
print("Perfect" if s==n else "Not Perfect")

# 45. Check Strong Number
n=145
temp=n
s=0
while n:
    d=n%10
    fact=1
    for i in range(1,d+1):
        fact*=i
    s+=fact
    n//=10
print("Strong" if s==temp else "Not Strong")

# 46. Count Digits
n=12345
print(len(str(n)))

# 47. Power of Number
a=2
b=5
print(a**b)

# 48. Check Substring
s="python programming"
print("python" in s)

# 49. Merge Two Lists
l1=[1,2,3]
l2=[4,5,6]
print(l1+l2)

# 50. Simple Calculator
a=10
b=5
print("Add:",a+b)
print("Sub:",a-b)
print("Mul:",a*b)
print("Div:",a/b)

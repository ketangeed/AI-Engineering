def greet(name, msg="Welcome"):
    return f"{name} {msg}"

s1 = greet("Ketan")
s2 = greet("Mahesh", "Getout")

print(s1)
print(s2)



def area (l, w):
    return l * w

result = area(5, 5)
print(result)


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

s3 = is_even(5)
s4 = is_even(8)
print(s3, s4)




def simple_int(principal, year, rate=5):
    return principal * rate * year / 100

s5 = simple_int(15, 2)
print(s5)




def largest(a,b,c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c
    
s6 = largest(4,5,6)
print(s6)






def grades(marks):
    if marks > 90 :
        return "Grade A"
    elif marks > 80:
        return "Grade B"
    elif marks > 70:
        return "Grade C"
    elif marks > 40:
        return "Grade D"
    else:
        return "FAIL"
r1 = grades(78)
r2 = grades(56)
r3 = grades(99)
r4 = grades(39)

print(r1, r2, r3, r4)





def convert(temp, to="F"):
    if to == "F":
        return temp * 9/5 + 32
    else:
        return temp - 32 * 5/9

t1 = convert(55)
t2 = convert(55, 2)
print(t1)
print(t2)




def area(l, w):
    "this returns the l * w"
    return l * w
a = area.__doc__
print(a)
























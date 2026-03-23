#!/usr/bin/env python
# coding: utf-8

# In[1]:


x = int(input())

if x > 30:
    print("X is Greater than 30")
if x > 50:
    print("X is Greater than 50")


# In[3]:


r = int(input())

if r <= 3:
    print("One of Top 3")
elif r <= 10:
    print("Not Top 3 but One of Top 10")


# In[4]:


w = int(input())

if w >= 100:
    print("Box is Heavier")
elif w >= 30:
    print("Box is Heavy")


# In[7]:


h = input()
i = input()

if h == "Y":
    print("Allowed to Exam - Has Hall ticket")
elif i == "Y":
    print("Allowed to Exam - Has Identification Card")


# In[1]:


n = int(input())

if n % 10 == 0:
    print("Divisible by 10")
elif n % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 10 or 5")


# In[2]:


a = int(input())
b = int(input())
c = int(input())

print(max(a, b, c))


# In[3]:


m = int(input())

if m >= 90:
    print("Discount is 200")
elif m >= 50:
    print("Discount is 100")
else:
    print("No Discount")


# In[5]:


a = int(input())
b = int(input())

if a > b:
    print("Win")
elif a == b:
    print("Draw")
else:
    print("Lose")


# In[6]:


n = float(input())

if n > 85:
    print("A")
elif n > 70:
    print("B")
elif n >= 60:
    print("C")
else:
    print("F")


# In[7]:


t = int(input())

if 4 <= t < 12:
    print("Good Morning")
elif 12 <= t < 16:
    print("Good Afternoon")
elif 16 <= t < 20:
    print("Good Evening")
else:
    print("Good Night")
    


# In[8]:


n = int(input())

if n < 3:
    print("Not Polygon")
elif n == 3:
    print("Triangle")
elif n == 4:
    print("Quadrilateral")
elif n == 5:
    print("Pentagon")
else:
    print("Big Polygon")


# In[9]:


y = int(input())

print(y % 400 == 0 or (y % 4 == 0 and y % 100 != 0))


# In[10]:


a = int(input())
b = int(input())

if a == b:
    print("A == B")
elif a > b:
    print("A > B")
else:
    print("A < B")


# In[11]:


u = int(input())

bill = 0

if u <= 50:
    bill = u * 2
elif u <= 150:
    bill = 50*2 + (u-50)*3
elif u <= 250:
    bill = 50*2 + 100*3 + (u-150)*5
else:
    bill = 50*2 + 100*3 + 100*5 + (u-250)*8

bill = bill * 1.2

print(bill)


# In[12]:


n = int(input())

days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
print(days[n-1])


# In[13]:


a = int(input())
m = input()

if a >= 75 or m == "Y":
    print("Allowed to write exam")
else:
    print("Cannot write exam")


# In[14]:


n = input()

s = 0
for i in n:
    s += int(i)

print(s)


# In[15]:


op = input()
a = int(input())
b = int(input())

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
elif op == "%":
    print(a%b)


# In[20]:


s = input()

num = int(s[:-1])
unit = s[-1]

if unit == "T":
    print(num * 10)
elif unit == "H":
    print(num * 100)
elif unit == "K":
    print(num * 1000)


# In[21]:


d = int(input())

if d <= 50:
    print(d * 3)
else:
    print(50*3 + (d-50)*5)


# In[22]:


d = int(input())

if d <= 20:
    score = d*2
elif d <= 60:
    score = 20*2 + (d-20)*4
else:
    score = 20*2 + 40*4 + (d-60)*6

print(score + 30)


# In[23]:


d = int(input())

if d <= 40:
    score = d*2
elif d <= 60:
    score = 40*2 + (d-40)*4
elif d <= 120:
    score = 40*2 + 20*4 + (d-60)*6
else:
    score = 40*2 + 20*4 + 60*6 + (d-120)*8

print(score + 50)


# In[24]:


n = int(input())

if n % 2 == 1:
    print("Group A")
else:
    print("Group B")
    


# In[25]:


n = int(input())

r = n % 6

if r == 0:
    print("Group 6")
else:
    print("Group", r)


# In[26]:


a = int(input())

print("5:", a//5)
print("1:", a%5)


# In[27]:


a = int(input())

print(a//100)
a %= 100
print(a//50)
a %= 50
print(a//10)
a %= 10
print(a)


# In[28]:


a = int(input())

print("500:", a//500, "50:", (a%500)//50, "10:", (a%50)//10, "1:", a%10)


# In[29]:


a = int(input())

print("2000:", a//2000, end=" ")
a%=2000
print("500:", a//500, end=" ")
a%=500
print("200:", a//200, end=" ")
a%=200
print("50:", a//50, end=" ")
a%=50
print("20:", a//20, end=" ")
a%=20
print("5:", a//5, end=" ")
a%=5
print("2:", a//2, end=" ")
a%=2
print("1:", a)


# In[30]:


n = int(input())

if n in [1,2]:
    print("Week Start")
elif n in [3,4,5]:
    print("Midweek")
else:
    print("Weekend")


# In[1]:


start = input()
n = int(input())

days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

index = days.index(start)
print(days[(index + n - 1) % 7])


# In[2]:


n = int(input())

print(n * (n - 1) // 2)


# In[ ]:





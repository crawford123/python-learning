from functools import reduce

# 8.1 高阶函数
# 8.1.1 map/reduce
# map练习
print("高阶函数")
print("8.1.1 map/reduce")
print("===map练习===")
def f(x):
    return x * x

r = map(f, [1, 2, 3, 4, 5, 6, 7, 8, 9])   
print(list(r))

L = []
for n in [1, 2, 3, 4, 5, 6, 7, 8, 9]:
    L.append(f(n))
print(L)

strList = map(str, [1, 2, 3, 4, 5, 6, 7, 8, 9])
print(list(strList))

# reduce练习
print("===reduce练习===")
def add(x, y):
    return x + y
print(reduce(add, [1, 3, 5, 7, 9]))    
print(sum([1, 3, 5, 7, 9]))

def fn(x, y):
    return x * 10 + y

print(reduce(fn, [1, 3, 5, 7, 9]))   

def char2num(s):
    digits = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
    return digits[s]

print(list(map(char2num, '13579')))
print(reduce(fn, map(char2num, '13579')))

DIGITS = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
def str2int(s):
   def fn(x, y):
       return x * 10 + y
   def char2num(s):
        return DIGITS[s]
   return reduce(fn, map(char2num, s))
print(str2int('123456'))

# 使用lambda函数
def char2num1(s):
    return DIGITS[s]    

def str2int_lambda(s):
    return reduce(lambda x, y: x * 10  + y, map(char2num1, s))
print(str2int_lambda('444445'))

# 8.1.2 filter
print("8.1.2 filter")

def is_odd(n):
    return n % 2 == 1
# [1, 5, 9, 15]
print(list(filter(is_odd, [1, 2, 4, 5, 6, 9, 10, 15])))

def not_empty(s):
    return s and s.strip()
# ['A', 'B', 'C']
print(list(filter(not_empty, ['A', '', 'B', None, 'C', '  '])))

# 生成器（无限序列）
def _odd_iter():
    n = 1
    while True:
        n = n + 2
        yield n

def _not_divisible(n):
    return lambda x: x % n > 0

def primes():
    yield 2
    # 初始序列
    it = _odd_iter()
    while True:
        # 返回序列的第一个数
        n = next(it)
        yield n
        # 构造新序列
        it = filter(_not_divisible(n), it)

# 打印100以内的素数
for n in primes():
    if n < 100:
        print(n)
    else:
        break

# 8.1.3 sorted
print("8.1.3 sorted")
# [-21, -12, 5, 9, 36]
print(sorted([36, 5, -12, 9, -21]))
# [5, 9, -12, -21, 36]
print(sorted([36, 5, -12, 9, -21], key=abs))
# ['Credit', 'Zoo', 'about', 'bob']
print(sorted(['bob', 'about', 'Zoo', 'Credit']))
# ['about', 'bob', 'Credit', 'Zoo']
print(sorted(['bob', 'about', 'Zoo', 'Credit'], key=str.lower))
# ['Zoo', 'Credit', 'bob', 'about']
print(sorted(['bob', 'about', 'Zoo', 'Credit'], key=str.lower, reverse=True))

# 练习
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]
def by_name(t):
    return t[0]
L1 = sorted(L, key=by_name)
# [('Adam', 92), ('Bart', 66), ('Bob', 75), ('Lisa', 88)]
print(L1)

def by_score(t):
    return t[1] 
L2 = sorted(L, key=by_score, reverse=True)
# [('Adam', 92), ('Lisa', 88), ('Bob', 75), ('Bart', 66)]
print(L2)


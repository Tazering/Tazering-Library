"""
- The difference between arguments and parameters
- Positional and keyword arguments
- Default arguments
- Variable-length arguments (*args and **kwargs)
- Container unpacking into function arguments
- Local vs global arguments
- Parameter passing (by value or by reference?)
"""

# def foo(a, b, *args, **kwargs):
#     print(a, b)
#     for arg in args:
#         print(arg)
    
#     for key in kwargs:
#         print(key, kwargs[key])

# foo(1, 2, 3, 4, 5, six = 6, seven = 7)


# def foo(a, b, *, c, d):
#     print(a, b, c, d)

# foo(1, 2, c = 3, d = 4)


# def foo(a, b, c):
#     print(a, b, c)

# my_dict = {"a": 1, "b": 2, "c": 3}
# foo(**my_dict)

# def foo(x):
#     x = 5

# var = 10
# foo(var)
# print(var)

def foo(a_list):
    a_list = a_list + [200, 300, 400]

my_list = [1, 2, 3]
foo(my_list)
print(my_list)
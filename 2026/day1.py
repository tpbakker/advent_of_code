# examples and input

EXAMPLE = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

# functions

def find_top_n(l, n):
    top_n = []
    for number in range(n):
        most_common = max(set(l), key=l.count)
        top_n.append(most_common)
        l = [i for i in l if i != most_common]
    return top_n

def find_bottom_n(l, n):
    bottom_n = []
    for number in range(n):
        least_common = min(set(l), key=l.count)
        bottom_n.append(least_common)
        l = [i for i in l if i != least_common]
    return bottom_n

def multiply_list(l):
    res = 1
    for item in l:
        res *= item
    return res

# change data

data = PUZZLE_INPUT

# define and print answers

answer_a = multiply_list(find_top_n(data, 3))
answer_b = multiply_list(find_bottom_n(data, 3))

print(answer_a)
print(answer_b)

import numpy as np


def derivative(function):
    if len(function) == 1:
        return [0]
    der = []

    for k in range(0,len(function)):
        der.append(0)
    
    der = [function[i] * i for i in range(1, len(function))]

    
    return der

def add(function1, function2):

    results = []
    if len(function1) > len(function2):
        length  = len(function1)

    else:
        length = len(function2)

    for k in range(0,length):
        results.append(0)

    for i in range(length):
        a = function1[i] if i < len(function1) else 0
        b = function2[i] if i < len(function2) else 0
        results[i] = a + b
    
    return results

def multiply(function1, function2):
    results = []

    results = [0] * (len(function1) + len(function2) - 1)

    for i in range(0,len(function1)):
        for j in range(0,len(function2)):
            results[i+j] += function1[i] * function2[j]

    return results 

def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    df = derivative(f_coeffs)
    dg = derivative(g_coeffs)

    der = add(multiply(f_coeffs, dg), multiply(df, g_coeffs))

    while len(der) > 2 and der[-1] == 0:
        der.pop()

    return [round(float(x), 4) for x in der]
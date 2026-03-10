import math

"""
function to check the similarity between two sentences.
"""
def sente(g,g1):
    v1=sorted(g.split())
    v2=sorted(g1.split())
    v1 = [1 if i in g else 0 for i in g1]
    v2 = [1 if i in g1 else 0 for i in g]
    return v1, v2


#To get the product of two sentences
def sumprod(v1, v2):
    return sum(a*b for a,b in zip(v1,v2))


# Calculate the magnitude of the sentences
def magni(v1, v2):
    a=math.sqrt(sum(i**2 for i in v1))
    b=math.sqrt(sum(j**2 for j in v2))
    return a*b


# calculate the similarity % between to setences
def simi(prod, mag):
    try:
        return f"There is similarity of: {round(int(prod)/float(mag), 2)}"

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."


def main(g, g1):
    #g=input("Enter first string: ")
    #g1=input("Enter second string: ")
    
    k, k1 = sente(g.lower(), g1.lower())

    prod = sumprod(k,k1)
    mag = magni(k,k1)
    rs = simi(prod, mag)
    return rs

#main function

#print(main())



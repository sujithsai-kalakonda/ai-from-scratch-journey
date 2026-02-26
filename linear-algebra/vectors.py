# vector is just an arrow in a vector spacec, which has both magnitude and direction.


vector = [1, 2, 3]

# vector addition
v1 = [1, 2, 3]
v2 = [4, 5, 6]

# vector addition of v1 and v2 looks like [1+4, 2+5, 3+6]

v3 = []
for i in range(len(v1)):
    v3.append(v1[i] + v2[i])

print(f"Vector addition of v1:{v1} and v2:{v2} is {v3}")

## NOTE: here as we can see we can only perform vector addition if both vectors have same number of components
##      - But these kind of stuff is taken care of numpy which is called as broadcasting. Which scales the lower dim vector to larger ones

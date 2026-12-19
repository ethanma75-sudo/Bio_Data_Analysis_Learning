# Day 2 Basic NumPy Operation

#

import numpy as np

protein = np.array([10, 20, 30])

# Can you predict the output of this code?

print(protein + 5)
print(protein * 2)

# This is called "element-wise operation", meaning that NumPy will do operations on each element
# instead of simply repeating the whole list.

# This is useful for biological data. Because now you do not have to run a for loop.

# What if we replace the number 2 with an array with the same shape?

a = np.array([10, 20, 30])
b = np.array([2, 4, 5])

print(a * b)

# We could say that the operation +-*/ between two arrays that share the same shape, the operation
# is element-wise.

print(a + b)
print(a - b)
print(a * b)
print(a / b) # Remember the float type.

# What if we have a 2-D array?

protein = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(protein * 2)

# Do you think that this operation will change the shape of the array?

# The element-wise operation only change the value of the element.

# But what if we need to change the shape of the array. First guess the output:

a = np.arange(6)

print(a)
print(a.shape)

b = a.reshape(2, 3)

print(b)
print(b.shape)

# reshape() would literally  "re-shape" the array. In this case, a will be divided into [0 1 2] and
# [3 4 5]

# So reshape() cannot change the number of elements. Just like you cannot divide 6 numbers into
# 8 groups, you cannot write something like b = a.reshape(2, 4)

# Sometimes there a so many data that we cannot figure out the math, we could use a trick:
# Predict the output:

a = np.arange(12)

b = a.reshape(3, -1)
print(b)
print(b.shape)

b = a.reshape(-1, 3)
print(b)
print(b.shape)

# The -1 in the reshape actually tells NumPy to figure out what dimension we should have.
# But you CANNOT leave both dimension unknown.

# Now let's learn some basic 2D array operations.

# First guess how NumPy handle this:

protein = np.array([
    [10, 20, 30],
    [40, 50, 60]
]) # Rows = samples; Columns = protein

adjustment = np.array([1, 2, 3])

print(protein + adjustment)

# ==========================================
# Broadcasting Rules
# ==========================================

# Compare dimensions from RIGHT to LEFT.
#
# Two dimensions are compatible if:
# 1. They are equal, OR
# 2. One of them is 1.
#
# Examples:
#
# (3, 4) +    (4,)  -> works
# (3, 4) +  (1, 4)  -> works
# (3, 4) +  (3, 1)  -> works
# (3, 4) +    (3,)  -> does NOT work

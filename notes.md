# Day 1 – NumPy Foundations

## Learning Objective

Understand why NumPy exists and learn the fundamentals of working with NumPy arrays.

---

## Topics Covered

- Why NumPy?
- Python Lists vs NumPy Arrays
- Installing and Importing NumPy
- import numpy as np
- np.array()
- np.arange()
- np.linspace()
- shape
- ndim
- dtype
- Indexing
- Slicing
- Boolean Masking
- Vectorization

---

## Key Learnings

### Why NumPy?

Python lists are flexible but are not optimized for large-scale numerical computation.

NumPy provides:

- Faster numerical operations
- Less memory usage
- Vectorized computation
- Mathematical functions
- Scientific computing support

---

### Python List

Example

numbers = [10,20,30]

Can store different data types.

---

### NumPy Array

numbers = np.array([10,20,30])

Stores homogeneous data.

Optimized for mathematical operations.

---

### shape

Returns the dimensions of an array.

---

### ndim

Returns the number of dimensions.

---

### dtype

Returns the data type.

---

### Indexing

Access one value.

Example

array[0]

---

### Slicing

Access multiple values.

Example

array[2:6]

---

### Boolean Masking

Filter data using conditions.

Example

array[array > 10000]

---

### Vectorization

Apply operations to an entire array.

Example

invoice_amounts + 500

instead of using loops.

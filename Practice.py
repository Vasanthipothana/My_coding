# a="65"

# print(type(a))

#✅ex-2
# a="65"

# print(int(a))


#✅ex:3
# a="65"

# print(float(a))

#✅ex:4
# a="65"

# print(complex(a))

# ✅ex:5
# a="65"

# print(None(a))

# Error
# None in Python represents “no value” or “nothing here” — it’s a special constant, not a string, not a number, and not a class you can convert to or from.
# So you cannot convert a string (like "65") to None.

# ✅ex:6:
# a="65"

# print(set(a))


# ✅ex 7:
# a="65"

# print(frozenset(a))



#✅ex8:
# a="65"

# print(list(a))


# ✅ex:9
# a="65"

# print(tuple(a))


#✅ex10:
# a="65"

# print(dict(a))


# ✅ex11:
# a="65"
# print(bool(a))


#✅🔚 Summary (in words)

# From a string "65", you can successfully convert it into int, float, complex, list, tuple, set, frozenset, and bool.
# You cannot convert it directly into a dict or call it with None, because those are not valid type conversions.



# ✅ex12:
# a="vasanthi"
# print(type(a))


## ✅ex13:
# a="vasanthi"
# print(bool(a))

# ✅ex14:
# a="vasanthi"
# print(int(a))

# ❌ Explanation: int() can only convert numeric strings (like "65"). "vasanthi" has letters, so Python cannot convert it to an integer.




# ✅ex15:
# a="vasanthi"
# print(float(a))

# ❌ Explanation: Same as int(). Only numeric strings can become floats.





# ✅ex16:

# a="vasanthi"
# print(complex(a))


# ❌ Explanation: complex() can convert numeric strings, e.g., "65" → (65+0j). "vasanthi" is letters, so it fails.


# ✅ex17:
# a="vasanthi"
# print(dict(a))

# ❌ Explanation: A dictionary requires key–value pairs. "vasanthi" has only characters, not pairs, so it cannot convert.





# ✅ex18:
# a="vasanthi"
# print(list(a))




# ✅ex19:
# a="vasanthi"
# print(tuple(a))


# ✅ex20:
# a="vasanthi"
# print(set(a))


# ✅ex21:
# a="vasanthi"
# print(frozenset(a))

# ✅✅✅The different order you see is normal and does not mean an error.
# Python sets and frozensets are unordered collections, so the display order can change every time you run it.


# ✅ex22:
# a="vasanthi"
# print(None(a))


# ❌ Explanation: None is not a function, it represents “no value”. You cannot call it like None(a).



# ⚡ Key Takeaways

# ✅✅✅only numeric strings can be converted to int(), float(), or complex().

# ✅✅✅ Any string can be converted to lists(),tuple(),set(), frozenset().

# ✅✅✅ sets/frozensets remove duplicates and do not preserve order.

# ✅✅✅ None can be called; dictionaries needs key-value pairs.

# ✅✅✅ Non-empty strings always convert True in bool().




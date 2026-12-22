
subjects = {"Python", "Java", "C", "Python"}
print("Original Set:", sorted(subjects))

subjects.add("Cyber Security")
print("After Add:", sorted(subjects))

subjects.update(["HTML", "CSS"])
print("After Update:", sorted(subjects))

subjects.remove("C")
print("After Remove:", sorted(subjects))

subjects.discard("Java")
subjects.discard("PHP")
print("After Discard:", sorted(subjects))

temp = {7}
removed = temp.pop()
print("Popped Element:", removed)
print("After Pop:", temp)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", sorted(a.union(b)))

print("Intersection:", sorted(a.intersection(b)))

print("Difference:", sorted(a.difference(b)))

print("Symmetric Difference:",
      sorted(a.symmetric_difference(b)))

print("Subset:", {1, 2}.issubset(a))

print("Superset:", a.issuperset({1, 2}))

print("Disjoint:", {1, 2}.isdisjoint({5, 6}))

new_set = a.copy()
new_set.add(10)

print("Original Set:", sorted(a))
print("Copied Set:", sorted(new_set))

subjects.clear()
print("After Clear:", subjects)

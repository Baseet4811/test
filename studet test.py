def test(lst):
    result = {}
    for iteam in lst:
        result[iteam[0]] = iteam[1:]
    return result

students = [[1, 'Jean Castro', 'V'], [2, 'Lula Powell', 'v'], [3, 'Brain Howell', 'VI'], [4, 'Lynne Fost, V']]

print("\nOriginal list of lists:")
print(students)
print("\nCoverted list to a dictionary:")
print(test(students))
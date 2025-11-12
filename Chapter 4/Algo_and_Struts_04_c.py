
def to_str(n, base):
    #This is used to allow upto base 16
    convert_string = "0123456789ABCDEF"
    if n < base:
        return convert_string[n]
    else:
        return to_str(n // base, base) + convert_string[n % base]


print(to_str(49, 2))
print(to_str(3501, 16))
print(to_str(10,2))
def string_dictionary(strings):
    result = {}

    for s in strings:
        length = len(s)
        parity = "even" if length % 2 == 0 else "odd"

        result[s] = {

            "length": length,
            "parity": parity,
        }

    return result

strings = ["data", "science"]
output = string_dictionary(strings)
print(output)
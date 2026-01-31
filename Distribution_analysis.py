def distibutionAnalysis(numberList):
    total_elements = len(numberList)
    distribution_dict = {}

    for key in sorted(set(numberList)):
        count_less_or_equal = 0

        for value in numberList:
            if value <= key:
                count_less_or_equal += 1

        percentage = (count_less_or_equal / total_elements) * 100
        distribution_dict[key] = round(percentage, 2)

    return distribution_dict


numbers = [3, 1, 2, 3, 5, 6, 4]
print(distibutionAnalysis(numbers))
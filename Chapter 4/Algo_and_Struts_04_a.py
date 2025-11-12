def list_sum(num_list):
    the_sum = 0
    for i in num_list:
        the_sum = the_sum + i
    return the_sum

print(list_sum([1, 3, 5, 7, 9]))


def list_sum_recursive(num_list):
    if len(num_list) == 2:
        return num_list[0] + num_list[1] 
    else:
        our_number = num_list[0]
        smaller_answer = list_sum_recursive(num_list[1:]) #Makes the next list without the first item
        larger_answer = our_number + smaller_answer #Runs after the base case is done
        return larger_answer
    
    
    
print(list_sum_recursive([1, 3, 5, 7, 9]))

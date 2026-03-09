# function to perform basic arithmetic operations
def lambda_handler(event, context):
    # Extracting input params from the event object
    number_one = int(event.get('number_one', 0))
    number_two = int(event.get('number_two', 0))

    # performing operations
    sum_result = number_one + number_two
    product_result = number_one * number_two
    difference_result = number_two - number_one
    division_result = number_two / number_one if number_one != 0 else None

    # Returning result
    return {
        'sum': sum_result,
        'product': product_result,
        'difference': difference_result,
        'division': division_result
    }

# ## sample test event
# {
#     "number_one": 5,
#     "number_two": 10
# }
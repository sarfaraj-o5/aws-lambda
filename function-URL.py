def lambda_handler(event, context):
    number1 = event.get("number1", 10)
    number2 = event.get("number2", 20)
    return {
        "statusCode": 200,
        "body": f"The sum is {number1 + number2}"
    }

# ## using function url with HTTP methods
# GET Method 
# pass values directly in URL path eg. /number1/number2

# POST Method with POSTMAN
# include input values in request body as JSON

# eg. for JSON Payload for POST
# {
#     "number1": 15,
#     "number2": 25
# }

# read input in Lambda
# use event object to access inpusts
# path params: as event['path']
# Request Body: parse the raw input into JSON
# view logs in CloudWatch

# Monitoring metrics
# Invocation count : no. of func triggers
# Error count: no. of errors encountered
# Duration: time taken to exec.
# Success Rate: % of successule invocations

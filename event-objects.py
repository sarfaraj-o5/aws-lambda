import json

def lambda_handler(event, context):
    if event['requestContext']['http']['method'] != 'POST':
        return {
            'statusCode': 403,
            'body': "We are supporting only post requests"
    }

    print("*********")
    print(event)
    print("*********")

    request_body = json.loads(event['body'])
    print("request body---")
    print(request_body)
    number1 = request_body['number1']
    number2 = request_body['number2']

    sum = number1 + number2
    mul = number1 * number2
    sub = number2 - number1
    div = number2 / number1    

    return {
        'statusCode': 200,
        'body': {
            "sum": sum,
            "sub": sub,
            "mul": mul,
            "div": div
        }
    }


# Trigger the fucnt URL via Postman or browser
# # send JSON payload like
# {
#     "number1": 600,
#     "number2": 10
# }

## ERRORS
# Internal Server Error, Attribute

# Adding request validation
# to restrict fucnt to only process POST requests:
if event["requestContext"]["http"]["method"] != "POST":
    return {
        "statusCode": 403,
        "body": json.dumps({"message": "We support only POST requests"})
    }


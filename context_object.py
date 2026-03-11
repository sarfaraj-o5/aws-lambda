import json

def lambda_handler(event, context):
    print("Event", event) # info about the trigger
    print("Context", context) # details about the lambda env

    return {
        "statusCode": 200,
        "body": json.dumps("Hello from Lambda!")
    }


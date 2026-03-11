import json
import os

def lambda_handler(event, context):

    name = os.environ['myname'] # Retrieve 'myname' from env vars
    age = os.environ['age'] # Retrieve 'age' from env vars
    response = f"my name is {name} and my age is {age}"

    return {
        'statusCode': 200,
        'body': json.dumps(response)
    }

## Feature Toggles
feature_toggle = os.getenv('ENABLE_FEATURE', 'false')
if feature_toggle == 'true':
    # execute feature-specific logic

timeout = os.getenv('TIMEOUT', '30') # Defaults to 30 if TIMEOUT is not set
import json
import os

def lambda_handler(evnet, context):
    response = {
        "message": "Hello from AWS Lambda!",
        "memory_limit": context.memory_limit_in_mb,
        "timeout": context.get_remaining_time_in_millis()
    }
    return {
        'statusCode': 200,
        'body': json.dumps(response)
    }
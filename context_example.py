import json

def lambda_handler(event, context):
    print("Function Name:", context.function_name)
    print("Memory Limit(mb):", context.memory_limit_in_mb)
    print("Function Version:", context.function_version)
    print("Invocation ARN:", context.invoked_function_arn)
    print("AWS Request ID:", context.aws_request_id)
    print("Remaining Time(ms):", context.get_remaining_time_in_millis())

    return {
        "statusCode": 200,
        "body": json.dumps("Context object explored!")
    }
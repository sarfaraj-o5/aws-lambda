import json
import time

cold_start_time = None

def lambda_handler(event, context):

    global cold_start_time

    if cold_start_time is None:
        time.sleep(3) # simulate initialization delay
        cold_start_time = time.time()
        start_type = "cold start"
    else:
        start_type = "hot start"

    current_time = time.time()
    response = {
        "current_time": current_time,
        "start_type": start_type,
        "cold_start_time": cold_start_time
    }

    return {
        'statusCode': 200,
        'body': json.dumps(response)
    }

# Performance Optimization Tips
# To minimize Cold Start impact:Programming

# Optimize Initialization: Keep your Lambda function lightweight and avoid heavy dependencies.
# Increase Memory Allocation: Higher memory reduces startup time.
# Warm-Up Functions: Use tools or schedulers to invoke the function periodically and keep the environment warm.
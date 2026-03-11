import time
import json

def lambda_handler(event, context):
    time.sleep(5) # simulates processing time
    print("Processing complete")
    return {
        "statusCode": 200, 
        "body": json.dumps("Hello from Lambda!")
    }

## Asynchronous Invocation via AWS CLI
# aws lambda invoke --function-name yourLambdaFuctionName --invocation-type Event output.txt
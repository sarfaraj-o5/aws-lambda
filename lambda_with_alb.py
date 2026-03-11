import json

def lambda_handler(evnet, context):
    return {
        'statusCode': 200,
        'body': json.dumps("Hello from AWS Lambda via ALB!")
    }

## test using curl command:
# curl http://<ALB-DNS-Name>

## Example ALB Event Object
{
    "requestContext": {
        "elb": {
            "targetGroupArn": "arn:aws:elasticloadbalancing:us-east-1:123456:targetgroup/lambda-target-group/123456abc"
        }
    },
    "httpMethod": "GET",
    "path": "/",
    "queryStringParameters": {
        "param1": "value1"
    },
    "headers": {
        "accept": "application/json",
        "host": "lambda-alb.amazonaws.com"
    },
    "body": null,
    "isBase64Encoded": false
}


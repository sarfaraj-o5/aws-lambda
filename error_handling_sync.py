# error handling in sync
def lambda_handler(event, context):
    # Intentional errot
    print("Hello World"[:5) # syntax error
    return {"status": "Success"}

# error handling in sync
# aws lambda invoke --function-name myFunction output.txt


## error handling in async
# aws lambda invoke --function-name myFunction --invocation-type Event output.txt

## Idempotent Functions = repeated invocations of same event without side effect

with open("/etc/hosts", "r+") as f:
    lines = f.readlines()
    if "127.0.0.1 localhost" not in lines:
        f.write("127.0.0.1 localhost\n")
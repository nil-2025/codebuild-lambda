import json

def lambda_handler(event, context):
    """
    Handles requests from an Application Load Balancer.
    The 'event' object contains the HTTP request data.
    """
    
    # Optional: Log the incoming event for debugging
    # print("Received event: " + json.dumps(event, indent=2))
    
    return {
        'statusCode': 200,
        'statusDescription': 'OK',
        'isBase64Encoded': False,
        'headers': {
            'Content-Type': 'text/html'
        },
        'body': '<h1>Hello from AWS Lambda via ALB!</h1>'
    }

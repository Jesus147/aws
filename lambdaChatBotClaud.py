import boto3
import json

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='us-east-1'
)

#"anthropic.claude-haiku-4-5-20251001-v1:0"
modelId = 'anthropic.claude-3-sonnet-20240229-v1:0'

def lambda_handler(event, context):
    print('Event: ', json.dumps(event))
    if "body" in event:
        request_body = json.loads(event["body"])
    else:
        request_body = event
    
    role = request_body['role']
    text = request_body['text']
    # If you want want to use image, you need to convert image to base64
    # { "type": "image", "source": { "type": "base64", "media_type": "image/jpeg", "data": "content image bytes" } },
    # image = request_body['image']
    # Additional documentation: https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages-request-response.html
    

    body = json.dumps({
    "anthropic_version": "bedrock-2023-05-31", 
    "max_tokens": 400,
    # "system": string,    if request_body['system'] is not None
    "messages": [
        {
            "role": role,
            "content": [
                { "type": "text", "text": text }
            ]
        }
    ],
    "temperature": .5,
    "top_k": 50
    
    })

    bedrockResponse = bedrock.invoke_model(
        modelId=modelId,
        body=body,
        accept='application/json',
        contentType='application/json'
    )

    model_response = json.loads(bedrockResponse["body"].read())
    response = model_response["content"][0]["text"]
    
    return {
        'statusCode': 200,
        'body': json.dumps({
            'prompt': text,
            'response': response
        })

    }

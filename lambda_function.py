import json
import boto3
import base64

def lambda_handler(event, context):
    
    if event.get('requestContext', {}).get('http', {}).get('method') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS'
            },
            'body': ''
        }
    
    body = json.loads(event['body'])
    image_data = base64.b64decode(body['image'])
    
    rekognition = boto3.client('rekognition', region_name='ap-southeast-1')
    
    response = rekognition.detect_labels(
        Image={'Bytes': image_data},
        MaxLabels=10,
        MinConfidence=70
    )
    
    labels = []
    for label in response['Labels']:
        labels.append({
            'name': label['Name'],
            'confidence': round(label['Confidence'], 1)
        })
    
    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': '*',
            'Access-Control-Allow-Methods': 'POST, OPTIONS'
        },
        'body': json.dumps({'labels': labels})
    }

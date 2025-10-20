import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('SkillRoute_StudentDatabase')

def lambda_handler(event, context):
    # CORS headers
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token',
        'Access-Control-Allow-Methods': 'POST,OPTIONS'
    }
    
    # Handle preflight OPTIONS request
    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps('OK')
        }
    
    try:
        # Parse body if it's a string
        if isinstance(event.get('body'), str):
            body = json.loads(event['body'])
        else:
            body = event
            
        college_email = body['college_email'].lower()
        password = body['password']
        college_name = body['college_name']
        
        response = table.get_item(Key={'college_email': college_email})
        
        if 'Item' not in response:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('student not registered in Skill Route')
            }
        
        if response['Item']['college_name'] != college_name:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('Your college didn\'t registered in Skill Route') 
            }

        if response['Item']['password'] != password:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('Incorrect password')
            }
        
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps('Student login successfully into Skill Route')
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps(f'Error: {str(e)}')
        }
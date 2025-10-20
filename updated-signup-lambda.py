import json
import boto3
from datetime import datetime
from botocore.exceptions import ClientError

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
            
        # Log input (for debugging)
        print("Received event:", json.dumps(body))

        #Check if the user already exists
        response = table.get_item(Key={'college_email': body['college_email']})
        
        if not all([body.get('college_email'), body.get('full_name'), body.get('password'), body.get('college_name')]):
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('All fields are required')
            }
        
        if 'Item' in response:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('User already exists in Skill Route')
            }

        #check if the college_email is valid and they are from MITS University
        if not (body['college_email'].endswith('@mits.ac.in') and len(body['college_email']) == 21):
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('Invalid college email')
            }
        if body['college_name'] != 'MITS University':
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps('Your college has not registered in Skill Route')
            }

        college_email = body['college_email'].lower()
        full_name = body['full_name']
        password = body['password']
        college_name = body['college_name']

        roll_no = college_email[:10]
        unique_id = 'skillroute-mits-' + roll_no
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")
        user_type = 'free'

        #Add all the data into table
        table.put_item(
            Item={
                'college_email': college_email,
                'full_name': full_name,
                'password': password,
                'college_name': college_name,
                'roll_no': roll_no,
                'unique_id': unique_id,
                'account_creation_date': date_str,
                'account_creation_time': time_str,
                'user_type': user_type
            }
        )
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps('User registered successfully in Skill Route')
        }

    except ClientError as e:
        print("DynamoDB ClientError:", e.response['Error']['Message'])
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps(f"DynamoDB error: {e.response['Error']['Message']}")
        }
    except Exception as e:
        print("General Exception:", str(e))
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps(f"Error registering user in Skill Route: {str(e)}")
        }
import json
import os
import boto3
from dotenv import load_dotenv

load_dotenv()

try:
    sqs = boto3.client(
        'sqs',
        aws_access_key_id=os.environ['AWS_ACCESS_KEY_ID'],
        aws_secret_access_key=os.environ['AWS_SECRET_ACCESS_KEY'],
        aws_session_token=os.environ['AWS_SESSION_TOKEN'],
        region_name=os.environ['AWS_REGION']
    )

    queue_url = 'https://sqs.us-east-1.amazonaws.com/408849649212/prioridad_2'

    mensajes = [
        {"prioridad": "ALTA", "mensaje": "El servidor está caído"},
        {"prioridad": "BAJA", "mensaje": "Revisar logs de la semana"},
    ]

    for datos in mensajes:
        response = sqs.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(datos)
        )
        print(response)
        print(f"Enviado: {datos} | MessageId: {response['MessageId']}")

except Exception as e:
    print("Error")
    print(e)
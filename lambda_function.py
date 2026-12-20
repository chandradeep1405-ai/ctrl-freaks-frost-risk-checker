import json
import os
import boto3

def calculate_frost_risk(temp_c: float, dew_point_c: float) -> dict:
    spread = temp_c - dew_point_c
    if temp_c <= 0.0:
        level = "HIGH"
    elif temp_c <= 2.0 and spread <= 2.0:
        level = "MODERATE"
    elif temp_c <= 4.0 and spread <= 3.0:
        level = "LOW"
    else:
        level = "NONE"
    return {
        "temperature_c": temp_c,
        "dew_point_c": dew_point_c,
        "spread_c": round(spread, 2),
        "risk_level": level,
        "alert_needed": level in ("HIGH", "MODERATE"),
    }

def lambda_handler(event, context):
    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    temp_c = float(event.get("temperature_c", 1.5))
    dew_point_c = float(event.get("dew_point_c", 0.5))

    result = calculate_frost_risk(temp_c, dew_point_c)

    if result["alert_needed"] and topic_arn:
        sns = boto3.client("sns", region_name="us-east-1")
        message = (
            f"Frost Alert [{result['risk_level']}]: "
            f"Temp {temp_c}°C, Dew Point {dew_point_c}°C. "
            "Protect sensitive crops/plants tonight."
        )
        response = sns.publish(
            TopicArn=topic_arn,
            Subject=f"Frost Risk Alert: {result['risk_level']}",
            Message=message,
        )
        result["sns_message_id"] = response.get("MessageId")

    return {
        "statusCode": 200,
        "body": json.dumps(result),
    }

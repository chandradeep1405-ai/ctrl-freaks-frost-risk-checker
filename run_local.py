import json
import os
import boto3
from moto import mock_aws
from lambda_function import lambda_handler

TEST_SCENARIOS = [
    {"label": "Clear night", "temperature_c": 8.0, "dew_point_c": 3.0},
    {"label": "Chilly, dry air", "temperature_c": 3.5, "dew_point_c": 1.0},
    {"label": "Near-freezing, humid", "temperature_c": 1.2, "dew_point_c": 0.4},
    {"label": "Hard freeze", "temperature_c": -1.5, "dew_point_c": -2.0},
]

@mock_aws
def main():
    region = "us-east-1"
    sns = boto3.client("sns", region_name=region)
    events = boto3.client("events", region_name=region)

    # 1. Create SNS topic
    topic_arn = sns.create_topic(Name="frost-alerts-topic")["TopicArn"]
    os.environ["SNS_TOPIC_ARN"] = topic_arn
    print(f"[SNS] Created topic: {topic_arn}")

    # 2. Create EventBridge scheduled rule
    rule_arn = events.put_rule(
        Name="frost-risk-schedule",
        ScheduleExpression="rate(1 hour)",
        State="ENABLED",
        Description="Triggers frost-risk-checker Lambda every hour",
    )["RuleArn"]
    print(f"[EventBridge] Created rule: {rule_arn}\n")

    # 3. Run all 4 scenarios through Lambda
    for scenario in TEST_SCENARIOS:
        label = scenario["label"]
        event = {
            "temperature_c": scenario["temperature_c"],
            "dew_point_c": scenario["dew_point_c"],
        }
        response = lambda_handler(event, None)
        body = json.loads(response["body"])
        status = f"ALERT SENT (SNS ID: {body['sns_message_id']})" if body["alert_needed"] else "No alert"
        print(f"[{label}] Temp={body['temperature_c']} C, Dew={body['dew_point_c']} C -> Risk: {body['risk_level']} | {status}")

if __name__ == "__main__":
    main()

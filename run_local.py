import json
import os
import boto3
from moto import mock_aws
from lambda_function import lambda_handler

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
    rule_name = "frost-risk-schedule"
    rule_arn = events.put_rule(
        Name=rule_name,
        ScheduleExpression="rate(1 hour)",
        State="ENABLED",
        Description="Triggers frost-risk-checker Lambda every hour",
    )["RuleArn"]
    print(f"[EventBridge] Created rule: {rule_arn}")

    # 3. Test payload (simulating a cold night)
    sample_event = {"temperature_c": 1.2, "dew_point_c": 0.4}
    print(f"\n[EventBridge -> Lambda] Sending event: {sample_event}")

    response = lambda_handler(sample_event, None)
    print("\n[Lambda Response]")
    print(json.dumps(json.loads(response["body"]), indent=2))

if __name__ == "__main__":
    main()

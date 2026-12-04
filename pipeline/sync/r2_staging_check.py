import os
import sys
import boto3
from botocore.exceptions import ClientError, BotoCoreError


def main() -> int:
    endpoint = os.environ.get("R2_S3_ENDPOINT", "").strip()
    access_key = os.environ.get("R2_STAGING_ACCESS_KEY_ID", "").strip()
    secret_key = os.environ.get("R2_STAGING_SECRET_ACCESS_KEY", "").strip()
    bucket_name = os.environ.get("R2_STAGING_BUCKET", "hodfstaging").strip()

    missing = [
        name
        for name, val in [
            ("R2_S3_ENDPOINT", endpoint),
            ("R2_STAGING_ACCESS_KEY_ID", access_key),
            ("R2_STAGING_SECRET_ACCESS_KEY", secret_key),
        ]
        if not val
    ]
    if missing:
        print(f"Missing required environment variables: {', '.join(missing)}", file=sys.stderr)
        return 1

    client = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="auto",
    )

    try:
        client.head_bucket(Bucket=bucket_name)
        resp = client.list_objects_v2(Bucket=bucket_name, MaxKeys=10)
        count = resp.get("KeyCount", 0)
        print(f"Connected to R2 bucket '{bucket_name}' (sample object count: {count}).")
        return 0
    except (ClientError, BotoCoreError) as exc:
        print(f"Failed to access R2 bucket '{bucket_name}': {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

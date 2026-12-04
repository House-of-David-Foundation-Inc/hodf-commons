import os
import sys
import boto3
from botocore.exceptions import ClientError, BotoCoreError


def check_bucket(endpoint: str, access_key: str, secret_key: str, bucket_name: str) -> None:
    client = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="auto",
    )
    resp = client.list_objects_v2(Bucket=bucket_name, MaxKeys=10)
    count = resp.get("KeyCount", 0)
    print(f"Connected to R2 bucket '{bucket_name}' (sample object count: {count}).")


def main() -> int:
    endpoint = os.environ.get("R2_S3_ENDPOINT", "").strip()
    staging_key = os.environ.get("R2_STAGING_ACCESS_KEY_ID", "").strip()
    staging_secret = os.environ.get("R2_STAGING_SECRET_ACCESS_KEY", "").strip()
    staging_bucket = os.environ.get("R2_STAGING_BUCKET", "hodfstaging").strip()

    assets_key = os.environ.get("R2_ASSETS_ACCESS_KEY_ID", "").strip()
    assets_secret = os.environ.get("R2_ASSETS_SECRET_ACCESS_KEY", "").strip()
    assets_bucket = os.environ.get("R2_ASSETS_BUCKET", "hodfassets").strip()

    required = [
        ("R2_S3_ENDPOINT", endpoint),
        ("R2_STAGING_ACCESS_KEY_ID", staging_key),
        ("R2_STAGING_SECRET_ACCESS_KEY", staging_secret),
        ("R2_ASSETS_ACCESS_KEY_ID", assets_key),
        ("R2_ASSETS_SECRET_ACCESS_KEY", assets_secret),
    ]
    missing = [name for name, val in required if not val]
    if missing:
        print(f"Missing required environment variables: {', '.join(missing)}", file=sys.stderr)
        return 1

    try:
        check_bucket(endpoint, staging_key, staging_secret, staging_bucket)
        check_bucket(endpoint, assets_key, assets_secret, assets_bucket)
        return 0
    except (ClientError, BotoCoreError) as exc:
        print(f"R2 bucket connectivity check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

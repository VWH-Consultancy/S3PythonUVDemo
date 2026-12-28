import os

import boto3

BUCKET = "test-bucket"

# The defaults match the local storage in compose.yaml.
s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("S3_ENDPOINT_URL", "http://localhost:9000"),
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "minioadmin"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "minioadmin"),
    region_name="us-east-1",
)


def save(key: str, text: str) -> None:
    """Creates the object, or replaces it if the key already exists."""
    s3.put_object(Bucket=BUCKET, Key=key, Body=text.encode(), ContentType="text/plain; charset=utf-8")


def read(key: str) -> str:
    return s3.get_object(Bucket=BUCKET, Key=key)["Body"].read().decode()


def keys() -> list[str]:
    """Lists every key. S3 returns at most 1,000 at a time, so this asks for each page."""
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET)
    return [item["Key"] for page in pages for item in page.get("Contents", [])]


def delete(key: str) -> None:
    s3.delete_object(Bucket=BUCKET, Key=key)


def main() -> None:
    s3.create_bucket(Bucket=BUCKET)

    save("hello.txt", "Hello from Python")
    save("notes.txt", "uv installed everything for this")
    print("Created:", keys())
    print("Read hello.txt:", read("hello.txt"))

    save("hello.txt", "Hello again from Python")
    print("Updated hello.txt:", read("hello.txt"))

    delete("hello.txt")
    print("Deleted hello.txt:", keys())

    delete("notes.txt")
    print("Deleted notes.txt:", keys())


if __name__ == "__main__":
    main()

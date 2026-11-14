#!/usr/bin/env python3

"""
Python S3 CRUD Application using UV framework and boto3
"""

import boto3
import os
from botocore.exceptions import ClientError

# Initialize S3 client
def get_s3_client():
    """Initialize and return S3 client"""
    s3 = boto3.client(
        's3',
        endpoint_url=os.getenv('S3_ENDPOINT_URL', 'http://localhost:9000'),
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID', 'minioadmin'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY', 'minioadmin'),
        region_name='us-east-1'
    )
    return s3

def create_bucket(bucket_name):
    """Create an S3 bucket"""
    s3 = get_s3_client()
    try:
        s3.create_bucket(Bucket=bucket_name)
        print(f"Bucket {bucket_name} created successfully")
        return True
    except ClientError as e:
        print(f"Error creating bucket: {e}")
        return False

def upload_file(file_path, bucket_name, object_name=None):
    """Upload a file to an S3 bucket"""
    s3 = get_s3_client()
    
    if object_name is None:
        object_name = os.path.basename(file_path)
        
    try:
        s3.upload_file(file_path, bucket_name, object_name)
        print(f"File {file_path} uploaded to {bucket_name}/{object_name}")
        return True
    except ClientError as e:
        print(f"Error uploading file: {e}")
        return False

def list_objects(bucket_name):
    """List objects in an S3 bucket"""
    s3 = get_s3_client()
    
    try:
        response = s3.list_objects_v2(Bucket=bucket_name)
        if 'Contents' in response:
            print(f"Objects in {bucket_name}:")
            for obj in response['Contents']:
                print(f"  {obj['Key']}")
        else:
            print(f"No objects found in {bucket_name}")
        return True
    except ClientError as e:
        print(f"Error listing objects: {e}")
        return False

def download_file(bucket_name, object_name, file_path):
    """Download an object from S3 bucket"""
    s3 = get_s3_client()
    
    try:
        s3.download_file(bucket_name, object_name, file_path)
        print(f"Object {object_name} downloaded to {file_path}")
        return True
    except ClientError as e:
        print(f"Error downloading object: {e}")
        return False

def delete_object(bucket_name, object_name):
    """Delete an object from S3 bucket"""
    s3 = get_s3_client()
    
    try:
        s3.delete_object(Bucket=bucket_name, Key=object_name)
        print(f"Object {object_name} deleted from {bucket_name}")
        return True
    except ClientError as e:
        print(f"Error deleting object: {e}")
        return False

def main():
    """Main function demonstrating CRUD operations"""
    bucket_name = "test-bucket"
    
    # Create bucket
    create_bucket(bucket_name)
    
    # Upload a test file (create one first)
    with open('test.txt', 'w') as f:
        f.write("This is a test file for S3 operations")
    
    upload_file('test.txt', bucket_name)
    
    # List objects
    list_objects(bucket_name)
    
    # Download object
    download_file(bucket_name, 'test.txt', 'downloaded_test.txt')
    
    # Delete object
    delete_object(bucket_name, 'test.txt')

if __name__ == "__main__":
    main()
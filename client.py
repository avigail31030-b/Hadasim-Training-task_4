from minio import Minio
import io
import os
import uuid

client = Minio(
    "localhost:9000",
    access_key = "minioadmin",
    secret_key = "minioadmin",
    secure = False
)

bucket_name = "bucket-code"

def create_random_object(bucket_name: str) -> str:

    object_name = f"{uuid.uuid4()}.txt"
    data = os.urandom(100)

    client.put_object(
        bucket_name = bucket_name,
        object_name = object_name,
        data = io.BytesIO(data),
        length = len(data),
        content_type="application/octet-stream"
    )
    
    print(f"Created random object: {object_name}")
    return object_name

def list_objects(bucket_name: str) -> None:

    print("Objects in bucket:")

    objects = client.list_objects(bucket_name)

    for obj in objects:
        print("-", obj.object_name)

def read_object(bucket_name: str, object_name: str) -> None:

    response = client.get_object(bucket_name, object_name)
    data = response.read()
    response.close()
    response.release_conn()

    print(f"Read object: {object_name}")
    print("First 10 bytes:", data[:10])

def remove_object(bucket_name: str, object_name: str) -> None:

    client.remove_object(bucket_name, object_name)
    print(f"Remove object: {object_name}")

def update_object(bucket_name: str, object_name: str) -> None:

    update_data = os.urandom(10)

    client.put_object(
        bucket_name = bucket_name,
        object_name = object_name,
        data = io.BytesIO(update_data),
        length = len(update_data),
        content_type="application/octet-stream"
    )

    print(f"Update object: {object_name}")

if not client.bucket_exists(bucket_name):
    client.make_bucket(bucket_name)
    print("Bucket created: ", bucket_name)
else:
    print("Bucket already exists:", bucket_name)


object_name = create_random_object(bucket_name)
list_objects(bucket_name)
read_object(bucket_name, object_name)
update_object(bucket_name, object_name)
read_object(bucket_name, object_name)
remove_object(bucket_name, object_name)
list_objects(bucket_name)

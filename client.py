from minio import Minio
import io

client = Minio(
    "localhost:9000",
    access_key = "minioadmin",
    secret_key = "minioadmin",
    secure = False
)

def Object_content() -> None:
    response = client.get_object(bucket_name, object_name)
    content = response.read()

    print("Object content:")
    print(content.decode("utf-8"))

    response.close()
    response.release_conn()

def Objects_list():
    objects = client.list_objects(bucket_name)

    print("Objects list: ")

    for obg in objects:
        print("-", obg.object_name)

bucket_name = "code-bucket"

if not client.bucket_exists(bucket_name):
    client.make_bucket(bucket_name)
    print("Bucket created: ", bucket_name)
else:
    print("Bucket already exists:", bucket_name)

object_name = "hello.txt"
data = b"Hello from code"
data_stream = io.BytesIO(data)

client.put_object(
    bucket_name = bucket_name,
    object_name = object_name,
    data = data_stream,
    length = len(data),
    content_type = "text/plain"
)

Objects_list()

Object_content()

update_data = b"Update content from code"
update_stream = io.BytesIO(update_data)

client.put_object(
    bucket_name = bucket_name,
    object_name = object_name,
    data = update_stream,
    length = len(update_data),
    content_type="text/plain"
)

print("Object update: ", object_name)

Object_content()

client.remove_object(bucket_name, object_name)
print("\nObject deleted:", object_name)

Objects_list()

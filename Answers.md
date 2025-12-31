# Answers for object storage

## Types of data strage
File storage is suitable for scenarios where files need to be accessed frequently and modified. It provides a hierarchical structure of directories and files, but it is less scalable and less suitable for distributed cloud systems.

Block storage is suitable for scenarios that require high performance and low latency, and it is commonly used as the underlying storage for file systems and databases.

Object storage is suitable for storing very large amounts of data. It is less suitable for frequent modifications of the same object, and is typically used in write-once, read-many scenarios.

## What is S3?

S3 is an example of object storage, meaning that it stores data as objects. Each object contains a key (an identifier used to access the object), metadata (additional information that can vary between objects), and the data itself, which is stored as bytes. In S3, objects are stored inside buckets, and access permissions can be configured at the bucket level. MinIO is one of the implementations of the S3 object storage model.

## What is a bucket?

A bucket is located in S3 and is used to store multiple objects together. Access permissions can be applied to the bucket. S3 is composed of buckets that contain objects.

## Does the concept of folders exist in S3?

In S3, there is no concept of real folders. Objects represent folders through their names, but these are not actual directories. The structure in S3 is flat.

## Are there size limitations? How do they compare to a classic filesystem?

There are size limitations in object storage, but they are very high compared to the size limitations of traditional file systems, and it is designed to store large amounts of data.

## What implementations of S3 exist?

- MinIO
- Ceph
- Wasabi

## Versioning

n object storage, every update results in the deletion of the previous object and the upload of a new object. If versioning is enabled, updating a specific object preserves the previous version. We still see only a single object, but behind the scenes the older version is retained. If versioning is not enabled, updating an object deletes the previous object and replaces it with a new one without keeping any version history.
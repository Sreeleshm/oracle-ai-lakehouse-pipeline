import oci

config = oci.config.from_file()

client = oci.object_storage.ObjectStorageClient(config)

namespace = client.get_namespace().data


def object_exists(bucket_name, object_name):

    try:

        client.head_object(
            namespace_name=namespace,
            bucket_name=bucket_name,
            object_name=object_name
        )

        return True

    except oci.exceptions.ServiceError as e:

        if e.status == 404:
            return False

        raise


def upload_file(local_file,
                bucket_name,
                object_name):

    with open(local_file, "rb") as f:

        client.put_object(
            namespace_name=namespace,
            bucket_name=bucket_name,
            object_name=object_name,
            put_object_body=f
        )

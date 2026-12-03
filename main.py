from weaviate_client import WeaviateImgToVecClient


def main():
    with WeaviateImgToVecClient() as client:
        query_image_path = "./image-to-query.jpg"
        image_collection = client._get_collection()

        response = image_collection.query.near_image(
            near_image=client.encode_image(query_image_path),
            limit=3,
            return_properties=["filename"],
            return_metadata=["distance", "certainty"],
        )

        print("\nMost similar images:")
        for obj in response.objects:
            print(
                f"    -  {obj.properties['filename']} (distance: {obj.metadata.distance:.2f}) (certainty: {obj.metadata.certainty:.2f})"
            )

if __name__ == "__main__":
    main()

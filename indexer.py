from weaviate_client import WeaviateImgToVecClient


def main():
    with WeaviateImgToVecClient() as client:
        client.index_images()


if __name__ == "__main__":
    main()

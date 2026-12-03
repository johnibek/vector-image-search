import base64
import os

import weaviate
from weaviate.classes.config import Configure, DataType, Property
from weaviate.exceptions import WeaviateBaseError


class WeaviateImgToVecClient:
    def __init__(
        self, images_dir="./images-to-index", collection_name="Images"
    ) -> None:
        self.images_dir = images_dir
        self.collection_name = collection_name
        self.weaviate_client = weaviate.connect_to_local()
        self._setup_weaviate_collection()

    def _get_collection(self):
        return self.weaviate_client.collections.get(self.collection_name)
    
    def _setup_weaviate_collection(self):
        try:
            if self.weaviate_client.collections.exists(self.collection_name):
                return

            self.weaviate_client.collections.create(
                name="Images",
                properties=[
                    Property(name="filename", data_type=DataType.TEXT),
                    Property(name="image", data_type=DataType.BLOB),
                ],
                vector_config=Configure.Vectors.img2vec_neural(image_fields=["image"]),
            )
        except WeaviateBaseError as e:
            print(e)

    def encode_image(self, image_path):
        with open(image_path, "rb") as file:
            return base64.b64encode(file.read()).decode("utf-8")

    def index_images(self):
        collection = self._get_collection()

        for filename in os.listdir(self.images_dir):
            image_path = os.path.join(self.images_dir, filename)
            collection.data.insert(
                {"filename": filename, "image": self.encode_image(image_path=image_path)}
            )
            
        print(
            f"Indexed {collection.aggregate.over_all(total_count=True).total_count} images."
        )
        
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.weaviate_client.close()

from pymongo import MongoClient
from config import MONGODB_URI

client = MongoClient(MONGODB_URI)
database = client.get_database("fastapi_doc_analysis_dev")

contracts_collection = database.get_collection("contracts")
analysis_collection = database.get_collection("analysis")


def init_db():
    try:
        contracts_collection.create_index("filename", unique=True)
        analysis_collection.create_index("analysis_id", unique=True)
    except Exception as e:
        raise Exception("Unable to find the document due to the following error: ", e)

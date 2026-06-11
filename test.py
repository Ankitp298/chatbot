from app.database.metadata_cache import MetadataCache

metadata = MetadataCache.load_metadata()

print(metadata["relationships"])
from app.core.redis import redis_client


def clear_product_cache():

    redis_client.delete("products:list")

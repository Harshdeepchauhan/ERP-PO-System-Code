from motor.motor_asyncio import AsyncIOMotorClient

client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client.erp_logs

async def generate_description(product_name):
    description = f"{product_name} is a high-quality industrial-grade solution designed for performance and reliability. It delivers efficiency and cost-effectiveness for modern businesses."

    await db.ai_logs.insert_one({
        "product": product_name,
        "description": description
    })

    return description
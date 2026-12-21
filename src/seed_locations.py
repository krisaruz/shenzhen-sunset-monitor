"""Seed predefined Shenzhen shooting locations into the database.

Coordinates are GCJ-02 (consistent with the vector basemap and AMap navigation links).
"""
import asyncio
import json

from src.models.database import async_session, init_db
from src.models.sunset import SunsetRecord  # noqa: F401 - ensure table creation
from src.models.location import ShootingLocation, NotificationLog  # noqa: F401

LOCATIONS = [
    {
        "name": "西湾红树林公园",
        "lat": 22.5867,
        "lon": 113.8390,
        "facing_azimuth_min": 222,
        "facing_azimuth_max": 268,
        "description": "宝安西乡的海滨红树林湿地，沿栈道向西南望向珠江口，是深圳最经典的落日观赏点之一",
        "best_seasons": json.dumps(["all"]),
        "tags": json.dumps(["红树林", "海上落日", "栈道"]),
        "map_url": "https://uri.amap.com/marker?position=113.8390,22.5867&name=西湾红树林公园",
    },
    {
        "name": "深圳湾公园·日出剧场",
        "lat": 22.4994,
        "lon": 113.9529,
        "facing_azimuth_min": 232,
        "facing_azimuth_max": 280,
        "description": "深圳湾公园西段的海滨草坪剧场，正对深圳湾与后海天际线，视野开阔无遮挡",
        "best_seasons": json.dumps(["autumn", "winter", "spring"]),
        "tags": json.dumps(["海滨草坪", "城市天际线", "地铁直达"]),
        "map_url": "https://uri.amap.com/marker?position=113.9529,22.4994&name=深圳湾公园日出剧场",
    },
    {
        "name": "梧桐山",
        "lat": 22.5794,
        "lon": 114.2195,
        "facing_azimuth_min": 232,
        "facing_azimuth_max": 278,
        "description": "深圳第一高峰，登顶可俯瞰城市天际线与西部海岸，通透的秋冬落日层次极佳",
        "best_seasons": json.dumps(["autumn", "winter"]),
        "tags": json.dumps(["城市之巅", "俯瞰全景", "徒步"]),
        "map_url": "https://uri.amap.com/marker?position=114.2195,22.5794&name=梧桐山",
    },
    {
        "name": "西涌沙滩",
        "lat": 22.4734,
        "lon": 114.5356,
        "facing_azimuth_min": 190,
        "facing_azimuth_max": 255,
        "description": "大鹏半岛南端的月牙形沙滩，面向南海，秋冬落日贴近海平线，适合慢门海景",
        "best_seasons": json.dumps(["autumn", "winter"]),
        "tags": json.dumps(["沙滩", "南海", "星空"]),
        "map_url": "https://uri.amap.com/marker?position=114.5356,22.4734&name=西涌沙滩",
    },
    {
        "name": "深圳人才公园",
        "lat": 22.5106,
        "lon": 113.9491,
        "facing_azimuth_min": 230,
        "facing_azimuth_max": 292,
        "description": "南山后海中心区的滨海公园，湖面倒映春笋与深圳湾日落，机位与交通都很友好",
        "best_seasons": json.dumps(["all"]),
        "tags": json.dumps(["湖面倒影", "春笋大厦", "城市公园"]),
        "map_url": "https://uri.amap.com/marker?position=113.9491,22.5106&name=深圳人才公园",
    },
    {
        "name": "前海石公园",
        "lat": 22.5261,
        "lon": 113.8896,
        "facing_azimuth_min": 238,
        "facing_azimuth_max": 298,
        "description": "前海湾畔的开阔海岸，面向珠江口，晚霞时海面与跨海通道剪影层次丰富",
        "best_seasons": json.dumps(["all"]),
        "tags": json.dumps(["海岸礁石", "珠江口", "开阔海景"]),
        "map_url": "https://uri.amap.com/marker?position=113.8896,22.5261&name=前海石公园",
    },
    {
        "name": "欢乐港湾",
        "lat": 22.5433,
        "lon": 113.8859,
        "facing_azimuth_min": 258,
        "facing_azimuth_max": 308,
        "description": "宝安中心区海岸的滨海文化公园，湾区之光摩天轮与海上落日同框",
        "best_seasons": json.dumps(["all"]),
        "tags": json.dumps(["摩天轮", "城市地标", "海滨步道"]),
        "map_url": "https://uri.amap.com/marker?position=113.8859,22.5433&name=欢乐港湾",
    },
    {
        "name": "蛇口海上世界",
        "lat": 22.4833,
        "lon": 113.9168,
        "facing_azimuth_min": 260,
        "facing_azimuth_max": 310,
        "description": "蛇口滨海生活地标，明华轮与海滨长廊相映，向西可望深圳湾口落日",
        "best_seasons": json.dumps(["all"]),
        "tags": json.dumps(["明华轮", "海滨长廊", "异国风情"]),
        "map_url": "https://uri.amap.com/marker?position=113.9168,22.4833&name=蛇口海上世界",
    },
]


async def seed() -> None:
    await init_db()
    from sqlalchemy import select
    async with async_session() as session:
        for loc_data in LOCATIONS:
            stmt = select(ShootingLocation).where(ShootingLocation.name == loc_data["name"])
            result = await session.execute(stmt)
            existing = result.scalar_one_or_none()
            if existing is None:
                session.add(ShootingLocation(**loc_data))
        await session.commit()
    print(f"Seeded {len(LOCATIONS)} shooting locations.")


if __name__ == "__main__":
    asyncio.run(seed())

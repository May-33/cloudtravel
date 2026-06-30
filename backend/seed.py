"""
==================== 种子数据初始化脚本 ====================
将现有的景点和攻略数据写入数据库
运行方式: 在 app.py 启动时自动执行（仅当数据库为空时）
也可手动运行: python seed.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from db import execute_db, query_db
from auth import hash_password


def seed_data():
    """初始化种子数据"""

    # ==================== 1. 创建管理员用户 ====================
    admin_hash = hash_password('admin123')  # 管理员默认密码
    execute_db(
        '''INSERT OR IGNORE INTO users (username, email, password_hash, role, avatar)
           VALUES (?, ?, ?, ?, ?)''',
        ('admin', 'admin@cloudtravel.com', admin_hash, 'admin', 'images/avatars/photo-1568602471122-7832951cc4c5.jpg')
    )

    # 创建一个普通用户用于测试
    user_hash = hash_password('user123')
    execute_db(
        '''INSERT OR IGNORE INTO users (username, email, password_hash, role, avatar)
           VALUES (?, ?, ?, ?, ?)''',
        ('traveler', 'traveler@test.com', user_hash, 'user', 'images/avatars/photo-1472099645785-5658abf4ff4e.jpg')
    )

    # ==================== 2. 创建景点数据 ====================
    destinations = [
        {
            'name': '万里长城', 'location': '中国 · 北京', 'country': '中国',
            'description': '万里长城是中国古代最伟大的防御工程，世界文化遗产之一。始建于春秋战国时期，秦统一后连接修缮，此后各朝代不断修筑扩建。',
            'image': 'images/destinations/photo-1508804185872-d7badad00f7d.jpg',
            'gallery': [
                'images/destinations/photo-1508804185872-d7badad00f7d.jpg',
                'images/destinations/photo-1547981609-4b6bfe67ca0e.jpg',
                'images/destinations/photo-1580215935060-a5adc57c515a.jpg'
            ],
            'price': 40, 'rating': 4.9, 'reviews_count': 12340, 'badge': '世界遗产',
            'category': 'history', 'tags': ['历史', '文化遗产', '登山'],
            'open_time': '07:30 - 17:30', 'best_time': '4月-5月、9月-10月',
            'duration': '3-4小时', 'address': '北京市延庆区G6京藏高速58号出口',
            'tips': '建议早上去避开人流，穿着舒适的登山鞋，带足饮用水。秋季红叶满山，景色最美。',
            'highlights': ['八达岭长城：最著名的一段，设施完善', '慕田峪长城：游客较少，景色秀丽', '司马台长城：原始风貌，夜景绝美']
        },
        {
            'name': '富士山', 'location': '日本 · 静冈', 'country': '日本',
            'description': '富士山是日本最高峰，海拔3776米，是日本的象征和精神寄托。完美的圆锥形火山造型使其成为世界上最著名的山脉之一。',
            'image': 'images/destinations/photo-1490806843957-31f4c9a91c65.jpg',
            'gallery': [
                'images/destinations/photo-1490806843957-31f4c9a91c65.jpg',
                'images/destinations/photo-1576675466969-38eeae4b42f6.jpg',
                'images/destinations/photo-1528164344705-47542687000d.jpg'
            ],
            'price': 0, 'rating': 4.8, 'reviews_count': 9876, 'badge': '自然奇观',
            'category': 'nature', 'tags': ['自然', '登山', '摄影'],
            'open_time': '全天开放（登山季7月-9月）', 'best_time': '7月-9月（登山）、11月-2月（观景）',
            'duration': '1-2天', 'address': '日本静冈县富士宫市',
            'tips': '登山需提前预订山间小屋。河口湖是观赏富士山倒影的最佳位置。樱花季和红叶季景色最美。',
            'highlights': ['五合目：半山腰观景点，可近距离观赏', '河口湖：富士五湖中观赏富士山最佳', '忍野八海：清澈泉水与富士山相映']
        },
        {
            'name': '圣托里尼', 'location': '希腊 · 爱琴海', 'country': '希腊',
            'description': '圣托里尼是希腊最著名的岛屿之一，以其蓝白相间的建筑、壮丽的日落和火山景观闻名于世，是世界上最浪漫的度假胜地。',
            'image': 'images/destinations/photo-1570077188670-e3a8d69ac5ff.jpg',
            'gallery': [
                'images/destinations/photo-1570077188670-e3a8d69ac5ff.jpg',
                'images/destinations/photo-1613395877344-13d4c79e4284.jpg',
                'images/destinations/photo-1601581875309-fafbf2d3ed2a.jpg'
            ],
            'price': 0, 'rating': 4.9, 'reviews_count': 8765, 'badge': '浪漫海岛',
            'category': 'island', 'tags': ['海岛', '浪漫', '蜜月', '摄影'],
            'open_time': '全天开放', 'best_time': '5月-6月、9月-10月',
            'duration': '3-5天', 'address': '希腊爱琴海南部基克拉泽斯群岛',
            'tips': '伊亚小镇的日落不容错过，建议提前占位。租车环岛是最佳游览方式。品尝当地的白葡萄酒和海鲜。',
            'highlights': ['伊亚日落：世界十大最美日落之一', '红沙滩：独特的红色火山岩沙滩', '费拉小镇：悬崖上的白色迷宫']
        },
        {
            'name': '马尔代夫', 'location': '马尔代夫 · 印度洋', 'country': '马尔代夫',
            'description': '马尔代夫被誉为"上帝抛洒在印度洋的珍珠"，由1200多个珊瑚岛组成，以清澈的海水、白色沙滩和丰富的海洋生物闻名。',
            'image': 'images/destinations/photo-1514282401047-d79a71a590e8.jpg',
            'gallery': [
                'images/destinations/photo-1514282401047-d79a71a590e8.jpg',
                'images/destinations/photo-1540206351-d6465b3ac5c1.jpg',
                'images/destinations/photo-1573843981267-be1999ff37cd.jpg'
            ],
            'price': 2000, 'rating': 4.9, 'reviews_count': 10234, 'badge': '度假天堂',
            'category': 'island', 'tags': ['海岛', '度假', '潜水', '蜜月'],
            'open_time': '全天开放', 'best_time': '11月-次年4月',
            'duration': '5-7天', 'address': '印度洋南亚马尔代夫共和国',
            'tips': '选择一岛一酒店的度假村体验最佳。浮潜装备一般免费租借。注意防晒，保护环境不要触摸珊瑚。',
            'highlights': ['水上屋：直接下海的梦幻住宿', '潜水：与海龟和魔鬼鱼共游', '无人岛：专属的野餐和浮潜体验']
        },
        {
            'name': '大峡谷国家公园', 'location': '美国 · 亚利桑那', 'country': '美国',
            'description': '大峡谷国家公园位于美国亚利桑那州，科罗拉多河经过数百万年的冲刷，形成了地球上最壮观的峡谷景观之一。',
            'image': 'images/destinations/photo-1474044159687-1ee9fc3a96f7.jpg',
            'gallery': [
                'images/destinations/photo-1474044159687-1ee9fc3a96f7.jpg',
                'images/destinations/photo-1533094602577-198d3c8e3e9a.jpg',
                'images/destinations/photo-1524654458049-e36be0721fa2.jpg'
            ],
            'price': 35, 'rating': 4.8, 'reviews_count': 7654, 'badge': '国家公园',
            'category': 'nature', 'tags': ['自然', '国家公园', '徒步'],
            'open_time': '全天开放（24小时）', 'best_time': '3月-5月、9月-11月',
            'duration': '1-3天', 'address': '美国亚利桑那州大峡谷国家公园',
            'tips': '南缘开发完善，设施齐全；北缘人少景美，但冬季关闭。日出日落时分景色最壮观。建议预订园内住宿。',
            'highlights': ['马瑟观景点：最经典的峡谷全景', '玻璃栈道：空中俯瞰峡谷', '科罗拉多河漂流：刺激的峡谷探险']
        },
        {
            'name': '埃菲尔铁塔', 'location': '法国 · 巴黎', 'country': '法国',
            'description': '埃菲尔铁塔建于1889年，高324米，是巴黎的标志性建筑和世界上最著名的铁塔之一，每年吸引数百万游客。',
            'image': 'images/destinations/photo-1511739001486-6bfe10ce7859.jpg',
            'gallery': [
                'images/destinations/photo-1511739001486-6bfe10ce7859.jpg',
                'images/destinations/photo-1543349689-9a4d426bee8e.jpg',
                'images/destinations/photo-1502602898657-3e91760cbb34.jpg'
            ],
            'price': 26, 'rating': 4.7, 'reviews_count': 15678, 'badge': '城市地标',
            'category': 'city', 'tags': ['城市', '地标', '建筑', '浪漫'],
            'open_time': '09:00 - 23:45', 'best_time': '4月-6月、9月-11月',
            'duration': '2-3小时', 'address': '法国巴黎战神广场',
            'tips': '建议提前网上购票避免排队。夜景灯光秀每小时闪烁5分钟。二层餐厅的景观和美食都很棒。',
            'highlights': ['顶层观景台：360度俯瞰巴黎', '铁塔灯光秀：每小时整点闪烁', '塞纳河游船：从另一个角度欣赏']
        },
        {
            'name': '马丘比丘', 'location': '秘鲁 · 库斯科', 'country': '秘鲁',
            'description': '马丘比丘是印加帝国最著名的遗址，被称为"失落的印加城市"，位于海拔2430米的安第斯山脉山脊上。',
            'image': 'images/destinations/photo-1587595431973-160d0d94add1.jpg',
            'gallery': [
                'images/destinations/photo-1587595431973-160d0d94add1.jpg',
                'images/destinations/photo-1526392060635-9d6019884375.jpg',
                'images/destinations/photo-1580619305218-8423a7ef79b4.jpg'
            ],
            'price': 45, 'rating': 4.9, 'reviews_count': 6543, 'badge': '世界遗产',
            'category': 'history', 'tags': ['历史', '考古', '登山', '神秘'],
            'open_time': '06:00 - 17:30', 'best_time': '5月-9月（旱季）',
            'duration': '1天', 'address': '秘鲁库斯科省马丘比丘区',
            'tips': '需提前数月预订门票。库斯科到马丘比丘的火车风景优美。高原反应需提前适应。清晨云雾缭绕时最神秘。',
            'highlights': ['太阳神庙：印加建筑精华', '华纳比丘：俯瞰整个遗址', '印加古道：徒步朝圣之旅']
        },
        {
            'name': '威尼斯', 'location': '意大利 · 威尼斯', 'country': '意大利',
            'description': '威尼斯是世界上唯一没有汽车的城市，由118个小岛组成，以运河、贡多拉和精美的建筑闻名于世。',
            'image': 'images/destinations/photo-1514890547357-a9ee288728e0.jpg',
            'gallery': [
                'images/destinations/photo-1514890547357-a9ee288728e0.jpg',
                'images/destinations/photo-1520175480921-4edfa2983e0f.jpg',
                'images/destinations/photo-1544179087-9e9d22d0cf15.jpg'
            ],
            'price': 0, 'rating': 4.8, 'reviews_count': 11234, 'badge': '水城浪漫',
            'category': 'city', 'tags': ['城市', '水乡', '浪漫', '艺术'],
            'open_time': '全天开放', 'best_time': '4月-6月、9月-10月',
            'duration': '2-3天', 'address': '意大利东北部威尼斯泻湖',
            'tips': '购买威尼斯通行卡可无限次乘坐水上巴士。避开夏季高峰和涨水季节。清晨的圣马可广场最宁静。',
            'highlights': ['圣马可广场：欧洲最美丽的客厅', '大运河：乘坐水上巴士游览全城', '彩色岛：布拉诺岛的彩色房屋']
        },
        {
            'name': '极光之境', 'location': '冰岛 · 雷克雅未克', 'country': '冰岛',
            'description': '冰岛是观赏北极光的最佳目的地之一，同时拥有冰川、火山、温泉、瀑布等多样化的自然景观。',
            'image': 'images/destinations/photo-1531366936337-7c912a4589a7.jpg',
            'gallery': [
                'images/destinations/photo-1531366936337-7c912a4589a7.jpg',
                'images/destinations/photo-1520769945061-0a448c463865.jpg',
                'images/destinations/photo-1476610182048-b716b8518aae.jpg'
            ],
            'price': 0, 'rating': 4.9, 'reviews_count': 5678, 'badge': '极光圣地',
            'category': 'nature', 'tags': ['自然', '极光', '摄影', '探险'],
            'open_time': '全天开放', 'best_time': '9月-次年3月（极光季）',
            'duration': '7-10天', 'address': '冰岛全境',
            'tips': '环岛自驾是最佳游览方式。极光预测APP很实用。蓝湖温泉需提前预订。注意天气变化。',
            'highlights': ['黄金圈：经典一日游路线', '蓝湖温泉：地热温泉体验', '冰川徒步：瓦特纳冰川探险']
        }
    ]

    for dest in destinations:
        result = execute_db(
            '''INSERT INTO destinations 
               (name, location, country, description, image, price, rating, reviews_count, badge, category,
                open_time, best_time, duration, address, tips)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            (dest['name'], dest['location'], dest['country'], dest['description'],
             dest['image'], dest['price'], dest['rating'], dest['reviews_count'],
             dest['badge'], dest['category'], dest['open_time'], dest['best_time'],
             dest['duration'], dest['address'], dest['tips'])
        )
        dest_id = result['last_id']

        # 插入标签
        for tag in dest['tags']:
            execute_db('INSERT INTO destination_tags (destination_id, tag) VALUES (?, ?)', (dest_id, tag))

        # 插入图库
        for img in dest['gallery']:
            execute_db('INSERT INTO destination_images (destination_id, image_url) VALUES (?, ?)', (dest_id, img))

        # 插入亮点
        for hl in dest['highlights']:
            execute_db('INSERT INTO destination_highlights (destination_id, highlight) VALUES (?, ?)', (dest_id, hl))

    # ==================== 3. 创建攻略数据 ====================
    guides = [
        {
            'title': '日本京都赏枫完全指南：7天6晚深度游',
            'excerpt': '从清水寺到岚山，从伏见稻荷到金阁寺，带你领略京都最美的红叶季。附详细路线规划和交通指南。',
            'content': '<h2>京都红叶季概览</h2><p>京都是日本最具历史韵味的城市，而秋季的红叶更是将这座古都装点得如诗如画。每年的11月中旬至12月初是最佳赏枫时节。</p><h2>行程安排</h2><h3>Day 1: 抵达京都 - 鸭川漫步</h3><p>抵达关西机场，乘坐Haruka特急列车前往京都。入住京都站附近酒店，傍晚沿鸭川散步。</p><h3>Day 2: 清水寺 - 二年坂三年坂 - 八坂神社</h3><p>清晨前往清水寺，随后漫步二年坂三年坂，晚上去八坂神社看夜枫。</p><h3>Day 3: 岚山一日游</h3><p>乘坐嵯峨野小火车穿越红叶隧道，游览天龙寺、竹林小径。</p>',
            'cover_image': 'images/hero/photo-1493976040374-85c8e12f0c0e.jpg',
            'author_name': '旅行达人小林', 'author_avatar': 'images/avatars/photo-1494790108377-be9c29b29330.jpg',
            'views': 12560, 'likes': 892,
            'tags': ['日本', '赏枫', '深度游', '秋季']
        },
        {
            'title': '云南大理丽江：风花雪月的浪漫之旅',
            'excerpt': '苍山洱海、玉龙雪山、古城漫步，10天云南经典路线全攻略。包含交通、住宿、美食详细推荐。',
            'content': '<h2>云南概览</h2><p>云南是中国最多彩的省份，拥有雪山、湖泊、古城等多样化风光和25个少数民族文化。</p><h2>行程路线</h2><h3>Day 1-3: 大理</h3><p>环游洱海，登苍山，漫步大理古城。</p><h3>Day 4-7: 丽江</h3><p>游览丽江古城，登玉龙雪山，去泸沽湖。</p>',
            'cover_image': 'images/guides/photo-1527684651001-731c474bbb5a.jpg',
            'author_name': '背包客阿明', 'author_avatar': 'images/avatars/photo-1507003211169-0a1dd7228f2d.jpg',
            'views': 9870, 'likes': 756,
            'tags': ['云南', '古城', '自驾', '国内游']
        },
        {
            'title': '冰岛极光之旅：追逐欧若拉的梦幻冒险',
            'excerpt': '雷克雅未克出发，环岛自驾，在冰与火的国度邂逅北极光。附极光预测和摄影技巧。',
            'content': '<h2>为什么选择冰岛看极光</h2><p>冰岛是世界上唯一全境都可观赏极光的国家。</p><h2>环岛自驾路线</h2><h3>Day 1: 雷克雅未克 - 黄金圈</h3><p>游览黄金圈三大景点。</p><h3>Day 4: 杰古沙龙冰河湖</h3><p>冰岛最梦幻的地方，极光摄影的绝佳地点。</p>',
            'cover_image': 'images/destinations/photo-1531366936337-7c912a4589a7.jpg',
            'author_name': '极光猎人', 'author_avatar': 'images/avatars/photo-1500648767791-00dcc994a43e.jpg',
            'views': 15670, 'likes': 1234,
            'tags': ['冰岛', '极光', '自驾', '摄影']
        },
        {
            'title': '泰国清迈：慢生活的艺术',
            'excerpt': '古城漫步、寺庙参拜、夜市淘宝、大象保护营，在泰北玫瑰体验最地道的慢生活。',
            'content': '<h2>为什么选择清迈</h2><p>清迈拥有小城的悠闲气质，物价低廉，适合长期停留。</p><h2>推荐行程</h2><h3>Day 1: 古城寺庙巡礼</h3><p>从塔佩门开始游览古城内主要寺庙。</p>',
            'cover_image': 'images/guides/photo-1598935898639-53a3a944d84d.jpg',
            'author_name': '泰北小王', 'author_avatar': 'images/avatars/photo-1472099645785-5658abf4ff4e.jpg',
            'views': 8760, 'likes': 654,
            'tags': ['泰国', '慢生活', '寺庙', '夜市']
        },
        {
            'title': '新西兰南岛：中土世界的自驾冒险',
            'excerpt': '皇后镇跳伞、米尔福德峡湾、霍比特人村，14天穿越新西兰南岛的极致美景。',
            'content': '<h2>新西兰南岛概览</h2><p>新西兰南岛是自驾爱好者的天堂，《指环王》取景地。</p><h2>自驾路线</h2><h3>Day 1-3: 基督城 - 蒂卡波湖</h3><p>好牧羊人教堂与雪山湖泊。</p>',
            'cover_image': 'images/hero/photo-1469854523086-cc02fe5d8800.jpg',
            'author_name': 'Kiwi达人', 'author_avatar': 'images/avatars/photo-1568602471122-7832951cc4c5.jpg',
            'views': 11230, 'likes': 890,
            'tags': ['新西兰', '自驾', '冒险', '自然']
        },
        {
            'title': '摩洛哥：撒哈拉的星空与蓝色迷城',
            'excerpt': '卡萨布兰卡到撒哈拉，穿越五彩的摩洛哥，在舍夫沙万的蓝巷和撒哈拉的星空下迷失。',
            'content': '<h2>摩洛哥概览</h2><p>摩洛哥融合了阿拉伯、柏柏尔和法国文化。</p><h2>行程路线</h2><h3>Day 1-2: 卡萨布兰卡 - 马拉喀什</h3><p>参观哈桑二世清真寺。</p>',
            'cover_image': 'images/guides/photo-1539020140153-e479b8c22e70.jpg',
            'author_name': '沙漠行者', 'author_avatar': 'images/avatars/photo-1506794778202-cad84cf45f1d.jpg',
            'views': 6780, 'likes': 543,
            'tags': ['摩洛哥', '沙漠', '摄影', '文化']
        }
    ]

    for guide in guides:
        result = execute_db(
            '''INSERT INTO guides 
               (title, excerpt, content, cover_image, author_name, author_avatar, views, likes)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
            (guide['title'], guide['excerpt'], guide['content'],
             guide['cover_image'], guide['author_name'], guide['author_avatar'],
             guide['views'], guide['likes'])
        )
        guide_id = result['last_id']

        for tag in guide['tags']:
            execute_db('INSERT INTO guide_tags (guide_id, tag) VALUES (?, ?)', (guide_id, tag))

    # ==================== 4. 创建测试评论 ====================
    test_reviews = [
        (1, 2, 'traveler', '', 5, '长城太壮观了！八达岭段的风景绝美，建议秋天去。'),
        (1, 2, 'traveler', '', 4, '人比较多，建议早去。但景色确实震撼。'),
        (3, 2, 'traveler', '', 5, '圣托里尼的日落太浪漫了，伊亚小镇的风景让我感动。'),
        (5, 2, 'traveler', '', 4, '大峡谷非常壮观，日出时最美。'),
    ]

    for dest_id, user_id, username, avatar, rating, content in test_reviews:
        execute_db(
            '''INSERT INTO reviews (destination_id, user_id, username, avatar, rating, content)
               VALUES (?, ?, ?, ?, ?, ?)''',
            (dest_id, user_id, username, avatar, rating, content)
        )

    print('[SEED] 种子数据写入完成: 9景点 + 6攻略 + 2用户 + 4评论')


# 允许手动运行
if __name__ == '__main__':
    from db import init_db
    init_db()
    seed_data()

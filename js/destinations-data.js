/**
 * ==================== 景点数据 ====================
 * 数据结构说明：
 * @field {number} id          - 景点唯一标识
 * @field {string} name        - 景点名称
 * @field {string} location    - 景点位置（国家 · 城市）
 * @field {string} country     - 国家
 * @field {string} category    - 分类：nature/history/city/island/adventure
 * @field {Array}  tags        - 标签数组
 * @field {string} image       - 封面图路径
 * @field {Array}  gallery     - 图库（3张图片路径）
 * @field {number} rating      - 评分（1-5）
 * @field {number} reviews     - 评论数
 * @field {string} desc        - 简介
 * @field {number} price       - 门票价格（0为免费）
 * @field {string} badge       - 角标文字
 * @field {string} openTime    - 开放时间
 * @field {string} bestTime    - 最佳游览时间
 * @field {string} duration    - 建议游览时长
 * @field {string} address     - 详细地址
 * @field {string} tips        - 旅行贴士
 * @field {Array}  highlights  - 亮点推荐
 */

const destinationsData = [
  {
    id: 1,
    name: '万里长城',
    location: '中国 · 北京',
    country: '中国',
    category: 'history',
    tags: ['历史', '文化遗产', '登山'],
    image: 'images/destinations/photo-1508804185872-d7badad00f7d.jpg',
    gallery: [
      'images/destinations/photo-1508804185872-d7badad00f7d.jpg',
      'images/destinations/photo-1547981609-4b6bfe67ca0e.jpg',
      'images/destinations/photo-1580215935060-a5adc57c515a.jpg'
    ],
    rating: 4.9,
    reviews: 12340,
    desc: '万里长城是中国古代最伟大的防御工程，世界文化遗产之一。始建于春秋战国时期，秦统一后连接修缮，此后各朝代不断修筑扩建。',
    price: 40,
    badge: '世界遗产',
    openTime: '07:30 - 17:30',
    bestTime: '4月-5月、9月-10月',
    duration: '3-4小时',
    address: '北京市延庆区G6京藏高速58号出口',
    tips: '建议早上去避开人流，穿着舒适的登山鞋，带足饮用水。秋季红叶满山，景色最美。',
    highlights: [
      '八达岭长城：最著名的一段，设施完善',
      '慕田峪长城：游客较少，景色秀丽',
      '司马台长城：原始风貌，夜景绝美'
    ]
  },
  {
    id: 2,
    name: '富士山',
    location: '日本 · 静冈',
    country: '日本',
    category: 'nature',
    tags: ['自然', '登山', '摄影'],
    image: 'images/destinations/photo-1490806843957-31f4c9a91c65.jpg',
    gallery: [
      'images/destinations/photo-1490806843957-31f4c9a91c65.jpg',
      'images/destinations/photo-1576675466969-38eeae4b42f6.jpg',
      'images/destinations/photo-1528164344705-47542687000d.jpg'
    ],
    rating: 4.8,
    reviews: 9876,
    desc: '富士山是日本最高峰，海拔3776米，是日本的象征和精神寄托。完美的圆锥形火山造型使其成为世界上最著名的山脉之一。',
    price: 0,
    badge: '自然奇观',
    openTime: '全天开放（登山季7月-9月）',
    bestTime: '7月-9月（登山）、11月-2月（观景）',
    duration: '1-2天',
    address: '日本静冈县富士宫市',
    tips: '登山需提前预订山间小屋。河口湖是观赏富士山倒影的最佳位置。樱花季和红叶季景色最美。',
    highlights: [
      '五合目：半山腰观景点，可近距离观赏',
      '河口湖：富士五湖中观赏富士山最佳',
      '忍野八海：清澈泉水与富士山相映'
    ]
  },
  {
    id: 3,
    name: '圣托里尼',
    location: '希腊 · 爱琴海',
    country: '希腊',
    category: 'island',
    tags: ['海岛', '浪漫', '蜜月', '摄影'],
    image: 'images/destinations/photo-1570077188670-e3a8d69ac5ff.jpg',
    gallery: [
      'images/destinations/photo-1570077188670-e3a8d69ac5ff.jpg',
      'images/destinations/photo-1613395877344-13d4c79e4284.jpg',
      'images/destinations/photo-1601581875309-fafbf2d3ed2a.jpg'
    ],
    rating: 4.9,
    reviews: 8765,
    desc: '圣托里尼是希腊最著名的岛屿之一，以其蓝白相间的建筑、壮丽的日落和火山景观闻名于世，是世界上最浪漫的度假胜地。',
    price: 0,
    badge: '浪漫海岛',
    openTime: '全天开放',
    bestTime: '5月-6月、9月-10月',
    duration: '3-5天',
    address: '希腊爱琴海南部基克拉泽斯群岛',
    tips: '伊亚小镇的日落不容错过，建议提前占位。租车环岛是最佳游览方式。品尝当地的白葡萄酒和海鲜。',
    highlights: [
      '伊亚日落：世界十大最美日落之一',
      '红沙滩：独特的红色火山岩沙滩',
      '费拉小镇：悬崖上的白色迷宫'
    ]
  },
  {
    id: 4,
    name: '马尔代夫',
    location: '马尔代夫 · 印度洋',
    country: '马尔代夫',
    category: 'island',
    tags: ['海岛', '度假', '潜水', '蜜月'],
    image: 'images/destinations/photo-1514282401047-d79a71a590e8.jpg',
    gallery: [
      'images/destinations/photo-1514282401047-d79a71a590e8.jpg',
      'images/destinations/photo-1540206351-d6465b3ac5c1.jpg',
      'images/destinations/photo-1573843981267-be1999ff37cd.jpg'
    ],
    rating: 4.9,
    reviews: 10234,
    desc: '马尔代夫被誉为"上帝抛洒在印度洋的珍珠"，由1200多个珊瑚岛组成，以清澈的海水、白色沙滩和丰富的海洋生物闻名。',
    price: 2000,
    badge: '度假天堂',
    openTime: '全天开放',
    bestTime: '11月-次年4月',
    duration: '5-7天',
    address: '印度洋南亚马尔代夫共和国',
    tips: '选择一岛一酒店的度假村体验最佳。浮潜装备一般免费租借。注意防晒，保护环境不要触摸珊瑚。',
    highlights: [
      '水上屋：直接下海的梦幻住宿',
      '潜水：与海龟和魔鬼鱼共游',
      '无人岛：专属的野餐和浮潜体验'
    ]
  },
  {
    id: 5,
    name: '大峡谷国家公园',
    location: '美国 · 亚利桑那',
    country: '美国',
    category: 'nature',
    tags: ['自然', '国家公园', '徒步'],
    image: 'images/destinations/photo-1474044159687-1ee9fc3a96f7.jpg',
    gallery: [
      'images/destinations/photo-1474044159687-1ee9fc3a96f7.jpg',
      'images/destinations/photo-1533094602577-198d3c8e3e9a.jpg',
      'images/destinations/photo-1524654458049-e36be0721fa2.jpg'
    ],
    rating: 4.8,
    reviews: 7654,
    desc: '大峡谷国家公园位于美国亚利桑那州，科罗拉多河经过数百万年的冲刷，形成了地球上最壮观的峡谷景观之一。',
    price: 35,
    badge: '国家公园',
    openTime: '全天开放（24小时）',
    bestTime: '3月-5月、9月-11月',
    duration: '1-3天',
    address: '美国亚利桑那州大峡谷国家公园',
    tips: '南缘开发完善，设施齐全；北缘人少景美，但冬季关闭。日出日落时分景色最壮观。建议预订园内住宿。',
    highlights: [
      '马瑟观景点：最经典的峡谷全景',
      '玻璃栈道：空中俯瞰峡谷',
      '科罗拉多河漂流：刺激的峡谷探险'
    ]
  },
  {
    id: 6,
    name: '埃菲尔铁塔',
    location: '法国 · 巴黎',
    country: '法国',
    category: 'city',
    tags: ['城市', '地标', '建筑', '浪漫'],
    image: 'images/destinations/photo-1511739001486-6bfe10ce7859.jpg',
    gallery: [
      'images/destinations/photo-1511739001486-6bfe10ce7859.jpg',
      'images/destinations/photo-1543349689-9a4d426bee8e.jpg',
      'images/destinations/photo-1502602898657-3e91760cbb34.jpg'
    ],
    rating: 4.7,
    reviews: 15678,
    desc: '埃菲尔铁塔建于1889年，高324米，是巴黎的标志性建筑和世界上最著名的铁塔之一，每年吸引数百万游客。',
    price: 26,
    badge: '城市地标',
    openTime: '09:00 - 23:45',
    bestTime: '4月-6月、9月-11月',
    duration: '2-3小时',
    address: '法国巴黎战神广场',
    tips: '建议提前网上购票避免排队。夜景灯光秀每小时闪烁5分钟。二层餐厅的景观和美食都很棒。',
    highlights: [
      '顶层观景台：360度俯瞰巴黎',
      '铁塔灯光秀：每小时整点闪烁',
      '塞纳河游船：从另一个角度欣赏'
    ]
  },
  {
    id: 7,
    name: '马丘比丘',
    location: '秘鲁 · 库斯科',
    country: '秘鲁',
    category: 'history',
    tags: ['历史', '考古', '登山', '神秘'],
    image: 'images/destinations/photo-1587595431973-160d0d94add1.jpg',
    gallery: [
      'images/destinations/photo-1587595431973-160d0d94add1.jpg',
      'images/destinations/photo-1526392060635-9d6019884375.jpg',
      'images/destinations/photo-1580619305218-8423a7ef79b4.jpg'
    ],
    rating: 4.9,
    reviews: 6543,
    desc: '马丘比丘是印加帝国最著名的遗址，被称为"失落的印加城市"，位于海拔2430米的安第斯山脉山脊上。',
    price: 45,
    badge: '世界遗产',
    openTime: '06:00 - 17:30',
    bestTime: '5月-9月（旱季）',
    duration: '1天',
    address: '秘鲁库斯科省马丘比丘区',
    tips: '需提前数月预订门票。库斯科到马丘比丘的火车风景优美。高原反应需提前适应。清晨云雾缭绕时最神秘。',
    highlights: [
      '太阳神庙：印加建筑精华',
      '华纳比丘：俯瞰整个遗址',
      '印加古道：徒步朝圣之旅'
    ]
  },
  {
    id: 8,
    name: '威尼斯',
    location: '意大利 · 威尼斯',
    country: '意大利',
    category: 'city',
    tags: ['城市', '水乡', '浪漫', '艺术'],
    image: 'images/destinations/photo-1514890547357-a9ee288728e0.jpg',
    gallery: [
      'images/destinations/photo-1514890547357-a9ee288728e0.jpg',
      'images/destinations/photo-1520175480921-4edfa2983e0f.jpg',
      'images/destinations/photo-1544179087-9e9d22d0cf15.jpg'
    ],
    rating: 4.8,
    reviews: 11234,
    desc: '威尼斯是世界上唯一没有汽车的城市，由118个小岛组成，以运河、贡多拉和精美的建筑闻名于世。',
    price: 0,
    badge: '水城浪漫',
    openTime: '全天开放',
    bestTime: '4月-6月、9月-10月',
    duration: '2-3天',
    address: '意大利东北部威尼斯泻湖',
    tips: '购买威尼斯通行卡可无限次乘坐水上巴士。避开夏季高峰和涨水季节。清晨的圣马可广场最宁静。',
    highlights: [
      '圣马可广场：欧洲最美丽的客厅',
      '大运河：乘坐水上巴士游览全城',
      '彩色岛：布拉诺岛的彩色房屋'
    ]
  },
  {
    id: 9,
    name: '极光之境',
    location: '冰岛 · 雷克雅未克',
    country: '冰岛',
    category: 'nature',
    tags: ['自然', '极光', '摄影', '探险'],
    image: 'images/destinations/photo-1531366936337-7c912a4589a7.jpg',
    gallery: [
      'images/destinations/photo-1531366936337-7c912a4589a7.jpg',
      'images/destinations/photo-1520769945061-0a448c463865.jpg',
      'images/destinations/photo-1476610182048-b716b8518aae.jpg'
    ],
    rating: 4.9,
    reviews: 5678,
    desc: '冰岛是观赏北极光的最佳目的地之一，同时拥有冰川、火山、温泉、瀑布等多样化的自然景观。',
    price: 0,
    badge: '极光圣地',
    openTime: '全天开放',
    bestTime: '9月-次年3月（极光季）',
    duration: '7-10天',
    address: '冰岛全境',
    tips: '环岛自驾是最佳游览方式。极光预测APP很实用。蓝湖温泉需提前预订。注意天气变化。',
    highlights: [
      '黄金圈：经典一日游路线',
      '蓝湖温泉：地热温泉体验',
      '冰川徒步：瓦特纳冰川探险'
    ]
  }
];

// 获取所有景点
function getAllDestinations() {
  return destinationsData;
}

// 根据ID获取景点
function getDestinationById(id) {
  return destinationsData.find(dest => dest.id === parseInt(id));
}

// 获取相关景点（排除当前景点）
function getRelatedDestinations(currentId, limit = 3) {
  return destinationsData
    .filter(dest => dest.id !== parseInt(currentId))
    .slice(0, limit);
}

// 导出数据（供其他文件使用）
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { destinationsData, getAllDestinations, getDestinationById, getRelatedDestinations };
}

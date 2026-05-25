from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class Product:
    id: str
    name_en: str
    name_hi: str
    description_en: str
    description_hi: str
    category: str
    price: int
    currency: str
    image: str
    rating: float
    tags_en: tuple[str, ...]
    tags_hi: tuple[str, ...]
    aliases_en: tuple[str, ...]
    aliases_hi: tuple[str, ...]

    def to_public_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["display_name"] = self.name_en
        data["display_name_hi"] = self.name_hi
        return data


PRODUCT_CATALOG: tuple[Product, ...] = (
    Product(
        id="smartphone-neo-5g",
        name_en="Neo 5G Smartphone",
        name_hi="नियो 5G स्मार्टफोन",
        description_en="Fast 5G Android phone with AMOLED display, 128 GB storage and long battery life.",
        description_hi="AMOLED डिस्प्ले, 128 GB स्टोरेज और लंबी बैटरी वाला तेज 5G एंड्रॉयड फोन।",
        category="electronics",
        price=18999,
        currency="INR",
        image="📱",
        rating=4.5,
        tags_en=("mobile", "phone", "android", "5g", "camera", "battery"),
        tags_hi=("मोबाइल", "फोन", "एंड्रॉयड", "कैमरा", "बैटरी"),
        aliases_en=("smartphone", "mobile phone", "cell phone", "5g phone"),
        aliases_hi=("स्मार्टफोन", "मोबाइल फोन", "5g फोन", "मोबाइल"),
    ),
    Product(
        id="running-shoes-airstride",
        name_en="AirStride Running Shoes",
        name_hi="एयरस्ट्राइड रनिंग शूज़",
        description_en="Lightweight cushioned shoes for running, walking, gym workouts and daily sports.",
        description_hi="दौड़ने, चलने, जिम और रोज़ाना खेल के लिए हल्के कुशन वाले जूते।",
        category="footwear",
        price=2499,
        currency="INR",
        image="👟",
        rating=4.4,
        tags_en=("shoes", "running", "sports", "sneakers", "gym", "walking"),
        tags_hi=("जूते", "दौड़", "स्पोर्ट्स", "स्नीकर्स", "जिम", "चलना"),
        aliases_en=("running shoes", "sports shoes", "trainers", "sneakers"),
        aliases_hi=("रनिंग शूज", "स्पोर्ट्स शूज", "दौड़ने के जूते", "खेल के जूते"),
    ),
    Product(
        id="pressure-cooker-steelpro",
        name_en="SteelPro Pressure Cooker 5L",
        name_hi="स्टीलप्रो प्रेशर कुकर 5 लीटर",
        description_en="Stainless steel pressure cooker for rice, dal, sabzi and fast Indian cooking.",
        description_hi="चावल, दाल, सब्ज़ी और तेज भारतीय खाना बनाने के लिए स्टेनलेस स्टील प्रेशर कुकर।",
        category="kitchen",
        price=1799,
        currency="INR",
        image="🍲",
        rating=4.6,
        tags_en=("pressure cooker", "cooker", "kitchen", "steel", "rice", "dal"),
        tags_hi=("प्रेशर कुकर", "कुकर", "रसोई", "स्टील", "चावल", "दाल"),
        aliases_en=("pressure cooker", "rice cooker", "steel cooker", "cooking pot"),
        aliases_hi=("प्रेशर कुकर", "कुकर", "सीटी कुकर", "स्टील कुकर"),
    ),
    Product(
        id="wireless-headphones-sonic",
        name_en="Sonic Wireless Headphones",
        name_hi="सोनिक वायरलेस हेडफोन",
        description_en="Bluetooth over-ear headphones with active noise cancellation and 40-hour battery.",
        description_hi="एक्टिव नॉइज़ कैंसलेशन और 40 घंटे बैटरी वाले ब्लूटूथ ओवर-ईयर हेडफोन।",
        category="electronics",
        price=3299,
        currency="INR",
        image="🎧",
        rating=4.3,
        tags_en=("headphones", "bluetooth", "wireless", "music", "noise cancellation", "audio"),
        tags_hi=("हेडफोन", "ब्लूटूथ", "वायरलेस", "संगीत", "नॉइज़ कैंसलेशन", "ऑडियो"),
        aliases_en=("wireless headphones", "bluetooth headphones", "headset", "earphones"),
        aliases_hi=("वायरलेस हेडफोन", "ब्लूटूथ हेडफोन", "हेडसेट", "ईयरफोन"),
    ),
    Product(
        id="cotton-kurta-classic",
        name_en="Classic Cotton Kurta",
        name_hi="क्लासिक कॉटन कुर्ता",
        description_en="Breathable cotton kurta for men and women, suitable for office, casual and festive wear.",
        description_hi="ऑफिस, कैज़ुअल और त्योहारों के लिए आरामदायक सूती कुर्ता।",
        category="fashion",
        price=1299,
        currency="INR",
        image="👕",
        rating=4.2,
        tags_en=("kurta", "cotton", "ethnic", "clothing", "fashion", "casual"),
        tags_hi=("कुर्ता", "कॉटन", "सूती", "एथनिक", "कपड़े", "फैशन"),
        aliases_en=("cotton kurta", "ethnic kurta", "traditional shirt"),
        aliases_hi=("कॉटन कुर्ता", "सूती कुर्ता", "एथनिक कुर्ता"),
    ),
    Product(
        id="travel-backpack-35l",
        name_en="35L Travel Backpack",
        name_hi="35 लीटर ट्रैवल बैकपैक",
        description_en="Water-resistant laptop backpack with organizer pockets for college, office and travel.",
        description_hi="कॉलेज, ऑफिस और यात्रा के लिए लैपटॉप कम्पार्टमेंट और पॉकेट वाला वाटर-रेसिस्टेंट बैकपैक।",
        category="bags",
        price=2199,
        currency="INR",
        image="🎒",
        rating=4.4,
        tags_en=("backpack", "bag", "travel", "laptop", "college", "office"),
        tags_hi=("बैकपैक", "बैग", "यात्रा", "लैपटॉप", "कॉलेज", "ऑफिस"),
        aliases_en=("travel backpack", "laptop bag", "college bag", "rucksack"),
        aliases_hi=("ट्रैवल बैकपैक", "लैपटॉप बैग", "कॉलेज बैग", "पीठ बैग"),
    ),
    Product(
        id="sunscreen-spf50-glow",
        name_en="GlowGuard SPF 50 Sunscreen",
        name_hi="ग्लोगार्ड SPF 50 सनस्क्रीन",
        description_en="Non-sticky SPF 50 sunscreen gel for daily face protection from sun and tanning.",
        description_hi="धूप और टैनिंग से चेहरे की रोज़ सुरक्षा के लिए नॉन-स्टिकी SPF 50 सनस्क्रीन जेल।",
        category="beauty",
        price=599,
        currency="INR",
        image="🧴",
        rating=4.1,
        tags_en=("sunscreen", "spf", "skin care", "face", "sun protection", "gel"),
        tags_hi=("सनस्क्रीन", "एसपीएफ", "स्किन केयर", "चेहरा", "धूप", "जेल"),
        aliases_en=("spf 50 sunscreen", "sun cream", "face sunscreen"),
        aliases_hi=("सनस्क्रीन", "धूप से बचाव क्रीम", "चेहरे की सनस्क्रीन"),
    ),
    Product(
        id="ultrabook-laptop-pro14",
        name_en="ProBook 14 Ultrabook Laptop",
        name_hi="प्रोबुक 14 अल्ट्राबुक लैपटॉप",
        description_en="Thin 14-inch laptop with 16 GB RAM, SSD storage and all-day battery for work and study.",
        description_hi="काम और पढ़ाई के लिए 16 GB RAM, SSD स्टोरेज और पूरे दिन की बैटरी वाला पतला 14 इंच लैपटॉप।",
        category="electronics",
        price=58999,
        currency="INR",
        image="💻",
        rating=4.7,
        tags_en=("laptop", "computer", "ultrabook", "study", "office", "ram", "ssd"),
        tags_hi=("लैपटॉप", "कंप्यूटर", "अल्ट्राबुक", "पढ़ाई", "ऑफिस", "रैम", "एसएसडी"),
        aliases_en=("laptop", "notebook computer", "office laptop", "student laptop"),
        aliases_hi=("लैपटॉप", "नोटबुक कंप्यूटर", "ऑफिस लैपटॉप", "स्टूडेंट लैपटॉप"),
    ),
    Product(
        id="basmati-rice-premium",
        name_en="Premium Basmati Rice 5kg",
        name_hi="प्रीमियम बासमती चावल 5 किलो",
        description_en="Long-grain aromatic basmati rice for biryani, pulao and everyday meals.",
        description_hi="बिरयानी, पुलाव और रोज़ के खाने के लिए खुशबूदार लंबे दाने वाला बासमती चावल।",
        category="grocery",
        price=749,
        currency="INR",
        image="🍚",
        rating=4.5,
        tags_en=("rice", "basmati", "grocery", "biryani", "pulao", "food"),
        tags_hi=("चावल", "बासमती", "किराना", "बिरयानी", "पुलाव", "खाना"),
        aliases_en=("basmati rice", "long grain rice", "biryani rice"),
        aliases_hi=("बासमती चावल", "लंबे दाने चावल", "बिरयानी चावल"),
    ),
    Product(
        id="mixer-grinder-powerblend",
        name_en="PowerBlend Mixer Grinder",
        name_hi="पावरब्लेंड मिक्सर ग्राइंडर",
        description_en="750W mixer grinder with three jars for chutney, masala, smoothies and wet grinding.",
        description_hi="चटनी, मसाला, स्मूदी और वेट ग्राइंडिंग के लिए तीन जार वाला 750W मिक्सर ग्राइंडर।",
        category="kitchen",
        price=2899,
        currency="INR",
        image="🥣",
        rating=4.2,
        tags_en=("mixer", "grinder", "kitchen", "chutney", "masala", "juicer"),
        tags_hi=("मिक्सर", "ग्राइंडर", "रसोई", "चटनी", "मसाला", "जूसर"),
        aliases_en=("mixer grinder", "mixie", "blender", "juicer mixer"),
        aliases_hi=("मिक्सर ग्राइंडर", "मिक्सी", "ब्लेंडर", "जूसर मिक्सर"),
    ),
    Product(
        id="yoga-mat-comfort",
        name_en="Comfort Yoga Mat",
        name_hi="कम्फर्ट योगा मैट",
        description_en="Anti-slip exercise mat for yoga, stretching, meditation, pilates and home workouts.",
        description_hi="योग, स्ट्रेचिंग, ध्यान, पिलाटेस और घर के वर्कआउट के लिए एंटी-स्लिप एक्सरसाइज़ मैट।",
        category="fitness",
        price=899,
        currency="INR",
        image="🧘",
        rating=4.0,
        tags_en=("yoga", "mat", "fitness", "exercise", "workout", "meditation"),
        tags_hi=("योग", "मैट", "फिटनेस", "एक्सरसाइज़", "वर्कआउट", "ध्यान"),
        aliases_en=("yoga mat", "exercise mat", "fitness mat"),
        aliases_hi=("योगा मैट", "योग मैट", "एक्सरसाइज़ मैट"),
    ),
    Product(
        id="steel-water-bottle",
        name_en="Insulated Steel Water Bottle",
        name_hi="इंसुलेटेड स्टील पानी की बोतल",
        description_en="Leak-proof stainless steel bottle that keeps water cold or hot for school, gym and travel.",
        description_hi="स्कूल, जिम और यात्रा के लिए पानी को ठंडा या गर्म रखने वाली लीकेज-प्रूफ स्टेनलेस स्टील बोतल।",
        category="home",
        price=699,
        currency="INR",
        image="🍶",
        rating=4.3,
        tags_en=("water bottle", "steel", "insulated", "flask", "gym", "travel"),
        tags_hi=("पानी की बोतल", "स्टील", "इंसुलेटेड", "फ्लास्क", "जिम", "यात्रा"),
        aliases_en=("steel bottle", "water flask", "thermos bottle"),
        aliases_hi=("स्टील बोतल", "पानी की बोतल", "थर्मस बोतल"),
    ),
)


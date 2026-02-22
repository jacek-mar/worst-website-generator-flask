"""Fake ad pool. 20+ ads per design doc."""
from dataclasses import dataclass
import random


@dataclass
class Ad:
    headline: str
    body: str
    cta: str
    logo_text: str
    bg_color: str


ADS: list[Ad] = [
    Ad(
        headline="You Won't BELIEVE This Investment Opportunity",
        body="Doctors HATE him. Click to find out why.",
        cta="CLICK HERE (LIMITED TIME)",
        logo_text="💰 MoneyBags™",
        bg_color="#FF6600",
    ),
    Ad(
        headline="Is Your Computer Slow? It Probably Is.",
        body="Download our FREE software to find out. (Not free.)",
        cta="DOWNLOAD NOW",
        logo_text="⚡ FastFix Pro",
        bg_color="#0000FF",
    ),
    Ad(
        headline="LOSE WEIGHT WHILE YOU SLEEP",
        body="Scientists are baffled. Doctors are jealous.",
        cta="ORDER NOW",
        logo_text="💊 Miracle Diet",
        bg_color="#00FF00",
    ),
    Ad(
        headline="MAKE MONEY FROM HOME",
        body="Work 4 hours a week! (The other 40 are optional.)",
        cta="GET STARTED",
        logo_text="💵 CashFlow Pro",
        bg_color="#FF00FF",
    ),
    Ad(
        headline="YOUR IPHONE ISN'T ENOUGH",
        body="You need this accessory. You definitely need this.",
        cta="BUY NOW",
        logo_text="📱 Gadget X",
        bg_color="#FF0000",
    ),
    Ad(
        headline="FREE IPAD (NOT FREE)",
        body="Just pay shipping. And handling. And processing.",
        cta="CLAIM NOW",
        logo_text="🎁 Prize Alert",
        bg_color="#FFFF00",
    ),
    Ad(
        headline="MEET SINGLES IN YOUR AREA",
        body="They might be in your area. Probably not though.",
        cta="JOIN NOW",
        logo_text="💕 LoveDate",
        bg_color="#FF69B4",
    ),
    Ad(
        headline="YOUR COMPUTER HAS 247 VIRUSES",
        body="Click now to remove them! (Or don't, it's fine.)",
        cta="SCAN NOW",
        logo_text="🛡️ VirusGuard",
        bg_color="#00FFFF",
    ),
    Ad(
        headline="LIMITED TIME OFFER",
        body="This offer expires in... (checking)... a while.",
        cta="ACT NOW",
        logo_text="⏰ Urgent Sale",
        bg_color="#FF4500",
    ),
    Ad(
        headline="CELEBRITIES ARE THEMSELVES",
        body="See how they live their lives. Fascinating content.",
        cta="READ MORE",
        logo_text="⭐ StarNews",
        bg_color="#4169E1",
    ),
    Ad(
        headline="BUY THIS TOOTHPASTE",
        body="It cleans teeth. That's about it honestly.",
        cta="SHOP NOW",
        logo_text="🦷 SparkleSmile",
        bg_color="#FFFFFF",
    ),
    Ad(
        headline="YOUR PASSWORD EXPIRED",
        body="Please click this link to fix it immediately! (Or don't.)",
        cta="RESET NOW",
        logo_text="🔐 Security Alert",
        bg_color="#DC143C",
    ),
    Ad(
        headline="CONGRATULATIONS WINNER",
        body="You've been selected for something! Probably!",
        cta="CLAIM PRIZE",
        logo_text="🏆 Winner!",
        bg_color="#FFD700",
    ),
    Ad(
        headline="HEALTH WARNING",
        body="You won't believe what this common food does!",
        cta="SEE THE TRUTH",
        logo_text="🚨 Health Watch",
        bg_color="#32CD32",
    ),
    Ad(
        headline="NEW CRYPTO MAKE YOU RICH",
        body="Invest in our coin! We're definitely not a scam!",
        cta="INVEST NOW",
        logo_text="₿ CoinGenius",
        bg_color="#F0E68C",
    ),
    Ad(
        headline="CLICKBAIT HEADLINE",
        body="This will make you angry! Or maybe happy!",
        cta="CLICK HERE",
        logo_text="📰 ClickDaily",
        bg_color="#FF6347",
    ),
    Ad(
        headline="YOUR PACKAGE IS LOST",
        body="We can't find it. But click here to help us not find it more.",
        cta="TRACK ORDER",
        logo_text="📦 MissingPost",
        bg_color="#4682B4",
    ),
    Ad(
        headline="BILLION DOLLAR SECRET",
        body="Rich people don't want you to know this! (They don't know either.)",
        cta="LEARN MORE",
        logo_text="💎 WealthTip",
        bg_color="#9932CC",
    ),
    Ad(
        headline="SUPERCHARGE YOUR METABOLISM",
        body="Lose 47 pounds in 3 days! (In a parallel universe.)",
        cta="GET THE FACTS",
        logo_text="🔥 FatBurn Pro",
        bg_color="#FF1493",
    ),
    Ad(
        headline="HACK YOUR BRAIN",
        body="Become smarter instantly! (Disclaimer: not instant, not actually.)",
        cta="DOWNLOAD EBOOK",
        logo_text="🧠 BrainMax",
        bg_color="#00CED1",
    ),
]


def pick_ads(rng: random.Random, n: int) -> list[Ad]:
    """Pick n random ads from the pool."""
    return rng.sample(ADS, min(n, len(ADS)))

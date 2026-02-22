"""Category-specific ticker messages. Full content per design doc."""
from lib.chaos import CATEGORIES


TICKER_MESSAGES: dict[str, list[str]] = {
    "startup": [
        "🚀 SERIES A CLOSING SOON — LAST CHANCE",
        "✅ SOC2 COMPLIANT (PENDING AUDIT)",
        "⚡ 10X YOUR PRODUCTIVITY TODAY",
        "🔒 ENTERPRISE SECURITY (ASK US WHAT THAT MEANS)",
        "💎 RATED #1 BY OUR OWN SURVEY",
        "📈 GROWTH HACKING IN PROGRESS",
        "🎯 AI-POWERED (WE'RE NOT SURE WHAT IT MEANS EITHER)",
    ],
    "portfolio": [
        "🎨 AVAILABLE FOR HIRE (VERY URGENT)",
        "⭐ RATED 5 STARS BY MY MOM",
        "💼 10+ YEARS EXPERIENCE (STARTED AT AGE 12)",
        "🏆 AWARD-WINNING (SELF-AWARDED)",
        "✨ CREATIVE SOLUTIONS (TRIAL AND LOTS OF ERROR)",
        "🎯 DELIVERED ON TIME (MOSTLY)",
    ],
    "product": [
        "🛍️ FREE SHIPPING ON ORDERS OVER $999",
        "⏰ SALE ENDS IN: [COUNTING DOWN FOREVER]",
        "💥 LIMITED STOCK! (WE HAVE THOUSANDS)",
        "🔥 HOT TREND ALERT",
        "⭐ 4.9 STARS (FROM OUR MOM'S ACCOUNT)",
        "🚚 FAST SHIPPING (UNLESS IT ISN'T)",
    ],
    "finance": [
        "📈 TO THE MOON 🚀🚀🚀",
        "⚠️ NOT FINANCIAL ADVICE (THIS IS FINANCIAL ADVICE)",
        "💰 1000% GAINS LAST WEEK (PAST PERFORMANCE ETC.)",
        "🏦 BANK-GRADE SECURITY (OUR BANK IS PRETTY GOOD)",
        "📊 EXPERT ANALYSIS (WE HAVE A SPREADSHEET)",
        "💎 DIAMOND HANDS ONLY",
    ],
    "local": [
        "📍 SERVING [CITY] AND SURROUNDING AREAS",
        "⭐⭐⭐⭐⭐ BEST IN [CITY] (SELF-NOMINATED)",
        "📞 CALL NOW: [NUMBER REMOVED BY LEGAL)",
        "🏠 YOUR NEIGHBORHOOD EXPERTS",
        "🛠️ 25 YEARS EXPERIENCE",
        "✅ LICENSED AND INSURED (WE THINK)",
    ],
    "event": [
        "🎉 ONLY [N] TICKETS LEFT (REFRESH TO SEE NEW NUMBER)",
        "⏰ DOORS OPEN 6:00PM SHARP (OR AROUND THEN)",
        "🎤 FEATURING SPECIAL GUESTS (TBA, PROBABLY)",
        "📅 SAVE THE DATE (OR DON'T)",
        "🎟️ GET YOUR TICKETS NOW (OR LATER)",
        "✨ THE EVENT OF THE YEAR (ACCORDING TO US)",
    ],
    "campaign": [
        "🗳️ VOTE FOR CHANGE (SPECIFIC CHANGES TBD)",
        "💪 TOGETHER WE CAN DO [THE THING]",
        "🌟 A NEW DIRECTION (SAME AS OLD DIRECTION, BUT NEW)",
        "📣 JOIN THE MOVEMENT (MOVEMENT NOT INCLUDED)",
        "🗓️ ELECTION DAY IS COMING (FOR SURE THIS TIME)",
        "📢 YOUR VOICE MATTERS (TO US, AT LEAST)",
    ],
}

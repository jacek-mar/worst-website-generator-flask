"""Finance content pool - full content for category 'finance'."""
from lib.page_types.content_pools import (
    ContentPool,
    HeroPool,
    FeaturesPool,
    TestimonialsPool,
    AboutPool,
    StatsPool,
    FaqPool,
    FormPool,
    FooterPool,
    NavPool,
    TrustBarPool,
    CtaBannerPool,
)

FINANCE_POOL = ContentPool(
    hero=HeroPool(
        headlines=[
            "Your Bank Doesn't Want You To Know This",
            "MAKE MONEY FAST!!! (LEGALLY... PROBABLY)",
            "The Secret Wall Street Doesn't Want You To Know",
            "Financial Freedom In [X] Easy Steps!",
            "CRYPTO OR DIE TRYING",
            "Invest Now! (Not Financial Advice. This Is Financial Advice.)",
            "Stop Working! Start Investing!",
            "YOUR MONEY IS DISAPPEARING!!! (But Here's How To Stop It)",
            "Trust Me, I'm On The Internet",
            "1000% RETURNS!!! (Past Performance Guarantees Nothing)",
        ],
        subheadlines=[
            "This is definitely not a scam. We have a website.",
            "Join thousands of people who lost money before you!",
            "Past performance predicts future losses!",
            "Zero risk! (If you define risk as 'likely to fail')",
            "We're regulated! (By something, probably)",
            "Your financial future starts here! (Or ends, depending)",
            "Don't miss out! Everyone else is losing money too!",
            "We use blockchain! (That's a word that means money, right?)",
            "Act now! (Before we get shut down)",
            "Not financial advice. This is definitely financial advice. Consult no one.",
        ],
        cta_primary=[
            "CONNECT WALLET",
            "APE IN NOW",
            "INVEST NOW",
            "START TRADING",
            "GET RICH QUICK",
            "JOIN THE HYPE",
            "DEPOSIT FUNDS",
        ],
        cta_secondary=[
            "Read Whitepaper (47 pages, mostly memes)",
            "Join Discord (We're Mostly Memes)",
            "See Our Roadmap (It Changes Daily)",
            "View Tokenomics (Numbers Go Up)",
            "Learn More (Before It's Too Late)",
        ],
        badge_texts=[
            "🚀 TO THE MOON",
            "💎 HODL",
            "📈 GAINS",
            "🔒 SECURE (allegedly)",
            "⚠️ NOT FINANCIAL ADVICE",
            "🌕 LUNAR",
            "🔥 ON FIRE",
            "💰 RICH",
        ],
    ),
    features=FeaturesPool(
        section_titles=[
            "Why Choose Us",
            "Our Advantages",
            "What We Offer",
            "Why We're Different",
        ],
        card_headlines=[
            "Blockchain Powered",
            "AI-Driven Trading",
            "Instant Transactions",
            "Global Access",
            "Zero Fees (Not Really)",
            "Bank-Grade Security",
            "High Yields",
            "Passive Income",
        ],
        card_bodies=[
            "We use blockchain! That makes everything legitimate!",
            "Our AI trades while you sleep! Intoxicated!",
            "Transactions are instant! Unless they're not!",
            "Anyone can join! Even people with money!",
            "We charge fees! But we call them something else!",
            "We use encryption! Like everyone else!",
            "Returns are high! So are the risks!",
            "Make money doing nothing! Except losing it!",
        ],
        card_icons_labels=[
            "⛓️ Chain",
            "🤖 AI",
            "⚡ Fast",
            "🌍 Global",
            "💸 Fees",
            "🔐 Secure",
            "📈 Yield",
            "💤 Passive",
        ],
    ),
    testimonials=TestimonialsPool(
        section_titles=[
            "Success Stories",
            "What Investors Say",
            "Reviews From People",
        ],
        quotes=[
            "I invested everything and things happened.",
            "My portfolio went up! Then down! Then up! Then down!",
            "I made money! Then I lost it! Then I made it back!",
            "Best decision ever! Or worst! Hard to tell!",
            "This changed my life! For better or worse!",
            "I'm a millionaire! On paper!",
            "My financial advisor said this was crazy. I did it anyway. Pure chaos!",
            "I've never been so excited to lose money!",
        ],
        names=[
            "Crypto Bro 47",
            "Diamond Hands",
            "Moon Walker",
            "DeFi Degenerate",
            "Token Maximalist",
            "Whale Watcher",
            "Rug Pull Survivor",
        ],
        titles=[
            "Investor",
            "Trader",
            "Holder",
            "Speculator",
            "Gambler",
            "Dreamer",
            "HODLer",
        ],
        companies=[
            "My Parents' Basement",
            "Discord Server",
            "Telegram Group",
            "Reddit Thread",
            "Various",
            "Crypto Community",
            "Online",
        ],
        star_captions=[
            "⭐⭐⭐⭐⭐ (Still Have Some Money Left)",
            "★★★★★ (Would Lose Again)",
            "⭐⭐⭐⭐ (Worth Every Penny)",
            "★★★★★ (YOLO)",
            "⭐⭐⭐⭐⭐ (Diamonds)",
            "5/5 Stars (Apes Together Strong)",
        ],
    ),
    about=AboutPool(
        section_titles=[
            "Our Story",
            "Who We Are",
            "The Mission",
        ],
        paragraphs=[
            "We started this company because traditional finance is boring. "
            "Why earn 3% when you can earn 300% or lose everything? "
            "We're disrupting finance by making it more chaotic.",
            "Our team consists of experts in blockchain, trading, and losing money. "
            "What we lack in credentials we make up for in confidence. "
            "We've never been regulated but we hope to be someday.",
            "Our mission is to democratize financial chaos. "
            "Everyone deserves the chance to lose their money, not just the wealthy. "
            "Join us in making finance fun again!",
        ],
    ),
    stats=StatsPool(
        labels=[
            "Total Value Locked",
            "Active Investors",
            "Tokens Distributed",
            "Discord Members",
            "APY (Actual)",
            "Regulatory Compliance",
        ],
        values=[
            "$47M (estimated)",
            "10,000+ (maybe)",
            "1B (supply created)",
            "50,000+ (mostly bots)",
            "∞% (until it isn't)",
            "TBD",
        ],
        captions=[
            "*in USD, maybe",
            "*give or take",
            "*we minted them ourselves",
            "*including me and my cat",
            "*until it crashes",
            "*working on it",
        ],
    ),
    faq=FaqPool(
        section_titles=[
            "Questions (You're Thinking It)",
            "FAQ (For Anxious Investors)",
        ],
        questions=[
            "Is this regulated?",
            "What if I lose money?",
            "How do I know this isn't a scam?",
            "What's the token for?",
            "When moon?",
            "Can I trust you?",
            "What's the catch?",
        ],
        answers=[
            "Not yet! We're working on it! Or not!",
            "That's the fun part! You might!",
            "You don't! That's the adventure!",
            "It's utility! Utility! We keep saying it!",
            "Soon! Maybe! Possibly never!",
            "Absolutely not! That's what makes it exciting!",
            "There's no catch! Just loss!",
        ],
    ),
    form=FormPool(
        section_titles=[
            "Start Investing",
            "Create Account",
            "Join The Revolution",
        ],
        field_labels=[
            "Email Address",
            "Phone Number",
            "Social Security Number",
            "Bank Account",
            "Life Savings",
            "How Much You Can Afford To Lose",
        ],
        placeholders=[
            "where@do.com",
            "+1 (555) 000-0000",
            "XXX-XX-XXXX (optional... not really)",
            "account number, routing number, balance",
            "everything you've got",
            "be honest (we won't judge)",
        ],
        submit_texts=[
            "START INVESTING",
            "DEPOSIT FUNDS",
            "LOSE MONEY",
        ],
        success_messages=[
            "Welcome! Expect your money to disappear soon!",
            "Account created! Now we wait!",
            "You're in! Let the chaos begin!",
        ],
        error_messages=[
            "Error! Your money is safe! For now!",
            "Something went wrong! Try again!",
        ],
    ),
    footer=FooterPool(
        taglines=[
            "Making finance chaotic since [YEAR].",
            "Invest at your own risk! (Seriously, don't.)",
            "© [YEAR] [COMPANY]. Not responsible for anything.",
            "We're not a financial advisor. Or a financial anything.",
        ],
        copyright_suffixes=[
            "Past performance does not predict future failure.",
            "Your money is gone. Just kidding. Maybe.",
            "This is satire. Please don't sue us.",
        ],
        legal_micro_text=[
            "NOT FINANCIAL ADVICE. THIS IS DEFINITELY NOT FINANCIAL ADVICE. "
            "This is financial advice. Consult a professional. Not us. "
            "We are not registered. We are not regulated. We are not responsible. "
            "By investing, you agree to lose money. And potentially your house. "
            "Crypto is volatile. So are we. Past returns don't guarantee future losses. "
            "Your capital is at risk. Very high risk. Possibly total loss. "
            "This website is for entertainment purposes only. The jokes are real though. "
            "If you invest after reading this, that's on you. Good luck.",
        ],
    ),
    nav=NavPool(
        link_labels=[
            "Products",
            "Learn",
            "Roadmap",
            "Discord",
            "Connect Wallet",
        ],
    ),
    trust_bar=TrustBarPool(
        section_titles=[
            "Security",
            "Partnerships",
            "Awards",
        ],
        logo_names=[
            "SSL (It Has A Lock)",
            "Blockchain (It's Listed Somewhere)",
            "Not A Scam (We Swear)",
            "Trust Me Bro",
            "Audited By Us",
            "Insurance (Pending)",
        ],
    ),
    cta_banner=CtaBannerPool(
        headlines=[
            "Last Chance To Join!",
            "Don't Miss The Rocket!",
            "Early Investors Only!",
            "The Window Is Closing! (It Opens Again)",
        ],
        subtext=[
            "Join before we rug pull! (Just kidding... maybe)",
            "APY will drop! Eventually! Get in now!",
            "Everyone else is investing! Don't be left behind!",
        ],
        cta_texts=[
            "CONNECT WALLET",
            "INVEST NOW",
            "APE IN",
        ],
    ),
)

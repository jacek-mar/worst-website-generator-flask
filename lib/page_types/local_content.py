"""Local content pool - full content for category 'local'."""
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

LOCAL_POOL = ContentPool(
    hero=HeroPool(
        headlines=[
            "Serving [CITY] Since [YEAR] (Or Thereabouts)",
            "The Best [THING] In [TOWN]! (We're Pretty Sure)",
            "Family Owned And Operated (Since We Couldn't Find Jobs)",
            "Come See Us! (We're Usually Here)",
            "Local Business. Local Pride. Local Customers.",
            "The [TOWN] Choice Since [YEAR]!",
            "Your Neighbors Trust Us! (3 Of Them)",
            "Best In [CITY]! (We Self-Nominated)",
            "Quality [THING] You Can Trust (And Afford)",
            "Welcome To [BUSINESS]! (We've Been Waiting For You)",
        ],
        subheadlines=[
            "Stop in and say hi! (Please. It's been slow.)",
            "Locally owned! Not a chain! (We've been asked.)",
            "Serving the community for years! Or months! Time flies!",
            "Family owned and operated since before you were born!",
            "We're not saying we're the best. But we have a website now.",
            "The only game in town! (There are others but shh)",
            "Come see us! Parking available! (Limited spots)",
            "Supporting local jobs! (Just ours, so far)",
            "Authentic [CUISINE/SERVICE]! (Made by real humans)",
            "Friendly staff! (Most days. Ask about Tuesdays.)",
        ],
        cta_primary=[
            "Call Us! (We're Usually Here)",
            "Stop By! (Call First)",
            "Visit Us!",
            "Schedule Appointment",
            "Book Now",
            "Order Now",
            "Come On In!",
        ],
        cta_secondary=[
            "View Menu",
            "See Services",
            "Our Location",
            "Hours",
            "Reviews",
            "About Us",
        ],
        badge_texts=[
            "📍 LOCALLY OWNED",
            "⭐⭐⭐⭐⭐ BEST IN TOWN",
            "🏆 AWARD WINNING (We Have A Plaque)",
            "👨‍👩‍👧‍👦 FAMILY OWNED",
            "🅿️ PARKING AVAILABLE",
            "🕐 OPEN NOW",
            "✅ SINCE [YEAR]",
            "💯 LOCALLY MADE",
        ],
    ),
    features=FeaturesPool(
        section_titles=[
            "Why Choose Us",
            "What We Offer",
            "Our Services",
            "The Benefits",
        ],
        card_headlines=[
            "Locally Owned",
            "Quality Service",
            "Fair Prices",
            "Friendly Staff",
            "Fast Service",
            "Clean Facility",
            "Community Support",
            "Satisfaction Guaranteed",
        ],
        card_bodies=[
            "We're from here! We've been here! We stay here!",
            "We try really hard! That's got to count for something!",
            "We don't overcharge! (Much)! Come see for yourself!",
            "We're nice! (To your face, at least)! Ask about our personalities!",
            "We'll get you in and out! (Probably)!",
            "We clean sometimes! (Regularly, even)!",
            "We support local! (Myself, mostly)!",
            "If you're not happy, tell us! (We'll try to fix it)!",
        ],
        card_icons_labels=[
            "🏠 Local",
            "✨ Quality",
            "💰 Fair",
            "😊 Friendly",
            "⚡ Fast",
            "🧹 Clean",
            "🤝 Community",
            "👍 Guaranteed",
        ],
    ),
    testimonials=TestimonialsPool(
        section_titles=[
            "What Locals Are Saying",
            "Customer Reviews",
            "Don't Take Our Word For It",
        ],
        quotes=[
            "A Local Customer (they came in once)",
            "My neighbor goes there. They said it was fine.",
            "I've been meaning to write a review. But I haven't. But I will.",
            "It's okay. Not great. But okay.",
            "The owners are nice. That's worth something.",
            "Better than driving to the next town!",
            "I've been coming here for years. Habit, mostly.",
            "Decent. Not bad. Would I recommend? Maybe.",
        ],
        names=[
            "A Local Customer",
            "My Neighbor",
            "Regular Joe",
            "Satisfied Patron",
            "Local Resident",
            "Community Member",
            "Longtime Customer",
            "Friend Of The Owner",
        ],
        titles=[
            "Local",
            "Neighbor",
            "Resident",
            "Patron",
            "Customer",
            "Friend",
            "Regular",
            "Local Person",
        ],
        companies=[
            "The Neighborhood",
            "This Town",
            "Nearby",
            "The Area",
            "Local",
            "Community",
            "Around Here",
            "Down The Street",
        ],
        star_captions=[
            "⭐⭐⭐⭐⭐ (Very Good Probably)",
            "★★★★★ (Would Go Again)",
            "⭐⭐⭐⭐ (Not Bad)",
            "★★★★★ (Solid Choice)",
            "⭐⭐⭐⭐ (Worth The Drive)",
            "5/5 Stars (In My Opinion)",
        ],
    ),
    about=AboutPool(
        section_titles=[
            "Our Story",
            "Who We Are",
            "The Family Business",
        ],
        paragraphs=[
            "We started this business because we needed jobs. "
            "Or because we had a passion. One of those. "
            "We've been serving the community for years! Or months! "
            "Time flies when you're barely getting by!",
            "Our family has been in [TOWN] for generations! "
            "We know everyone! And everyone knows us! "
            "That's either a good thing or a bad thing!",
            "We opened our doors and hoped people would come. "
            "Some did! Others left! That's the business! "
            "Thanks for supporting local! We appreciate you! Even if you don't come in!",
        ],
    ),
    stats=StatsPool(
        labels=[
            "Years In Business",
            "Happy Customers",
            "Coffee Served",
            "Parking Spots",
            "Stars On Google",
            "Staff Members",
        ],
        values=[
            "23",
            "A Few",
            "47,000+",
            "12",
            "4.2",
            "4",
        ],
        captions=[
            "*give or take",
            "*including repeats",
            "*we stopped counting",
            "*2 are for employees",
            "*we asked 4 people",
            "*including the cat",
        ],
    ),
    faq=FaqPool(
        section_titles=[
            "Questions People Ask",
            "FAQ",
        ],
        questions=[
            "Are you open today?",
            "Do you take reservations?",
            "Is there parking?",
            "Are you a chain?",
            "Do you deliver?",
            "What are your hours?",
            "Can I bring my dog?",
        ],
        answers=[
            "Probably! Call before you come! Just to be sure!",
            "We do! But we don't always honor them!",
            "Yes! There's a parking lot! It's small but it's something!",
            "No! We're definitely not! (We've been asked, it's suspicious)!",
            "We might! Within reason! Call and ask!",
            "Open during open hours! Closed during closed hours!",
            "Probably not! Ask inside! We're friendly!",
        ],
    ),
    form=FormPool(
        section_titles=[
            "Contact Us",
            "Get In Touch",
            "Send Us A Message",
        ],
        field_labels=[
            "Your Name",
            "Phone Number",
            "Email Address",
            "What You Need",
            "How You Heard About Us",
        ],
        placeholders=[
            "Who are you?",
            "We might call back!",
            "email@somewhere.com",
            "Tell us what you want!",
            "Google / Friend / We exist",
        ],
        submit_texts=[
            "Send Message",
            "Contact Us",
            "Reach Out",
        ],
        success_messages=[
            "Message sent! We'll respond when we can! (Probably)!",
            "Thanks! We'll be in touch! (Maybe)!",
            "Got it! We'll get back to you! (Eventually)!",
        ],
        error_messages=[
            "Oops! Something went wrong! Try again!",
            "Error! We'll fix it! (Eventually)!",
        ],
    ),
    footer=FooterPool(
        taglines=[
            "Serving [TOWN] since [YEAR]!",
            "Local business! Local pride!",
            "© [YEAR] [COMPANY]. Come visit us!",
            "We're not going anywhere! (We hope)!",
        ],
        copyright_suffixes=[
            "Support local! We need it!",
            "Thanks for your business! We really mean it!",
            "See you soon! (We mean it this time)!",
        ],
        legal_micro_text=[
            "We try our best! That's all we can promise! "
            "If something goes wrong, tell us! We'll apologize! "
            "Your data is stored locally! On our computer! "
            "We won't sell your info! We don't know how! "
            "By contacting us, you agree to receive a response! Eventually! "
            "Prices subject to change! Without notice! We're bad at communication! "
            "Thanks for supporting local business! It means a lot! Really!",
        ],
    ),
    nav=NavPool(
        link_labels=[
            "Home",
            "Menu/Services",
            "About",
            "Contact",
            "Reviews",
            "Hours",
        ],
    ),
    trust_bar=TrustBarPool(
        section_titles=[
            "As Seen In",
            "Awards",
            "Community",
        ],
        logo_names=[
            "Local Newspaper (Once)",
            "Town Newsletter",
            "Best Of [CITY] (We Won Something)",
            "Better Business Bureau (We Exist)",
            "Facebook (Follow Us)",
            "Google Reviews (4 Stars)",
        ],
    ),
    cta_banner=CtaBannerPool(
        headlines=[
            "Come See Us Today!",
            "Support Local!",
            "We Need Your Business!",
            "Your Neighbors Are Already Here!",
        ],
        subtext=[
            "Stop in and say hi! We'll be here! (Most days)!",
            "We're waiting for you! (Literally, it's been slow)!",
            "Join your neighbors! (The few that come in)!",
        ],
        cta_texts=[
            "Visit Us",
            "Call Now",
            "Stop By",
        ],
    ),
)

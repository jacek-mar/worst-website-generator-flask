"""Product content pool - full content for category 'product'."""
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

PRODUCT_POOL = ContentPool(
    hero=HeroPool(
        headlines=[
            "The Last [PRODUCT] You'll Ever Buy (Until You Need A New One)",
            "YOU CAN'T AFFORD NOT TO BUY THIS",
            "Revolutionary. Game-Changing. Overpriced. All Three!",
            "1000+ Sold! (In One Month. To Our Relatives.)",
            "Don't Leave Without Buying Something!",
            "BUY NOW! (Or Don't. We Can't Make You.)",
            "Premium Quality. Impulse Pricing.",
            "As Seen On: Our Own Website",
            "The [PRODUCT] You've Been Waiting For. Or Avoiding.",
            "One Time Offer! (Just Kidding, We Always Offer It)",
        ],
        subheadlines=[
            "Limited stock! (We have 4,000). Order now before we restock!",
            "Free shipping on orders over $999. Yes, that's specific.",
            "Satisfaction guaranteed! (Within 14 days. With receipt.)",
            "Buy one, get one free! (Second one is 90% off.)",
            "Handmade with love. And cheap materials.",
            "The best thing since the last best thing.",
            "Act now! (Or later. Whatever.)",
            "Discount applied at checkout. (If you use code SAVE10.)",
            "CUSTOMER FAVORITE (According to us)",
            "4.7 stars! (Out of 5. From 12 people.)",
        ],
        cta_primary=[
            "Add To Cart",
            "Buy Now (We Ship Eventually)",
            "ORDER NOW",
            "GET IT WHILE IT LASTS",
            "Add To Bag",
            "Secure Checkout",
            "Complete Purchase",
        ],
        cta_secondary=[
            "Learn More",
            "View Details",
            "See Specs",
            "Read Reviews",
            "Size Guide",
            "Material Info",
            "Shipping Info",
        ],
        badge_texts=[
            "🔥 HOT",
            "⚡ SALE",
            "⭐ BESTSELLER",
            "🆕 NEW",
            "💎 PREMIUM",
            "🎁 FREE GIFT",
            "🚚 FREE SHIP",
            "⏰ LOW STOCK",
        ],
    ),
    features=FeaturesPool(
        section_titles=[
            "Why Choose Our [PRODUCT]?",
            "What Makes Us Different",
            "Features That Matter",
            "The Details (Nobody Reads These)",
        ],
        card_headlines=[
            "Premium Quality",
            "Fast Shipping",
            "Easy Returns",
            "Durable Design",
            "Eco-Friendly",
            "Handcrafted",
            "Warranty Included",
            "24/7 Support",
        ],
        card_bodies=[
            "It's really well made. We think so. Our moms agree.",
            "We ship fast. How fast? Faster than walking. That's something.",
            "Don't like it? Return it! (Within 30 days. With restocking fee.)",
            "Built to last. Maybe. Depending on usage. And luck.",
            "We care about the planet. A little. More than profit. Almost.",
            "Someone made this with their hands. That's worth something. Right?",
            "If it breaks, we'll fix it. Or replace it. Or ignore you.",
            "Someone will answer your email. Eventually. Within days.",
        ],
        card_icons_labels=[
            "✨ Quality",
            "📦 Ship",
            "↩️ Return",
            "💪 Durability",
            "🌱 Eco",
            "👨‍🎨 Craft",
            "🛡️ Warranty",
            "💬 Support",
        ],
    ),
    testimonials=TestimonialsPool(
        section_titles=[
            "What Customers Are Saying",
            "Reviews (Some Are Real)",
            "Social Proof (Manufactured)",
        ],
        quotes=[
            "Arrived in only 3 packages. Would buy again if needed.",
            "It's okay. My mom said it was 'cute' which is what she says to everything.",
            "Shipping took forever but product is fine.",
            "I don't know what I expected. It's a thing. That does stuff.",
            "5 stars for arriving in one piece.",
            "Not what I wanted but too lazy to return. 4 stars!",
            "My friend said it was cool so I bought one. 10/10 would peer pressure again.",
            "It does the thing. I'm satisfied. For now.",
        ],
        names=[
            "Amazon Reviewer 47",
            "Verified Buyer",
            "Happy Customer",
            "Satisfied Shopper",
            "Online Reviewer",
            "Product Tester",
            "Random Person",
        ],
        titles=[
            "Customer",
            "Buyer",
            "Shopper",
            "Client",
            "Purchaser",
            "Patron",
            "Repeat Customer",
        ],
        companies=[
            "Amazon",
            "Etsy Shop",
            "My House",
            "Online Marketplace",
            "Various",
            "N/A",
            "Not A Company",
        ],
        star_captions=[
            "⭐⭐⭐⭐⭐ (Arrived In One Piece)",
            "★★★★☆ (Would Buy Again)",
            "⭐⭐⭐⭐⭐ (My Mom Agrees)",
            "★★★★★ (Better Than Expected)",
            "⭐⭐⭐⭐ (It's Fine)",
            "5/5 Stars (I'm Easy To Please)",
        ],
    ),
    about=AboutPool(
        section_titles=[
            "Our Story",
            "About The Product",
            "Why We Make This",
        ],
        paragraphs=[
            "We started making [PRODUCT] because we saw a gap in the market. "
            "The gap was: not enough [PRODUCT]s. We fixed that. You're welcome.",
            "Our [PRODUCT] is made with the finest materials we could afford. "
            "It's not the best, but it's definitely a [PRODUCT]. Success!",
            "We've been in business for years. Or months. Time flies when you're dropshipping. "
            "Each sale brings us joy. And also money. Mostly money.",
        ],
    ),
    stats=StatsPool(
        labels=[
            "Products Sold",
            "Happy Customers",
            "Returns Processed",
            "Reviews Posted",
            "Years In Business",
            "Shipping Time",
        ],
        values=[
            "10,000+",
            "9,847 (maybe)",
            "423",
            "47 (mostly us)",
            "3 (in internet years)",
            "2-6 weeks",
        ],
        captions=[
            "*give or take a few thousand",
            "*optimistic estimate",
            "*we don't talk about these",
            "*some are from family",
            "*feels like longer",
            "*depending on moon phase",
        ],
    ),
    faq=FaqPool(
        section_titles=[
            "Questions (You Have Some)",
            "FAQ (Frequently Avoided Questions)",
        ],
        questions=[
            "What's included?",
            "How do I track my order?",
            "What's your return policy?",
            "Is this waterproof?",
            "Will it fit?",
            "Do you ship internationally?",
            "Is it handmade?",
        ],
        answers=[
            "The [PRODUCT]. That's it. Plus packaging. And maybe instructions.",
            "You don't. The suspense is part of the experience.",
            "30 days. Original packaging. Restocking fee. Good luck.",
            "Water-resistant at best. Don't drop it in a pool.",
            "Maybe. Check size guide. Then guess. That's what we do.",
            "Yes! But shipping costs more. Way more. Actually, maybe not.",
            "Hand-adjacent. Machine-assisted. Same thing, right?",
        ],
    ),
    form=FormPool(
        section_titles=[
            "Contact Us",
            "Get In Touch",
            "Questions?",
        ],
        field_labels=[
            "Your Name",
            "Email Address",
            "Order Number",
            "Your Question",
        ],
        placeholders=[
            "Who are you?",
            "Where do we email you?",
            "Optional. We probably won't find it anyway.",
            "What's on your mind?",
        ],
        submit_texts=[
            "Send Message",
            "Submit Question",
            "Contact Us",
        ],
        success_messages=[
            "Message sent! We'll respond in 3-5 business days. Maybe.",
            "Thanks! We'll get back to you. Eventually.",
        ],
        error_messages=[
            "Oops. Error. Try again. Or don't. Your loss.",
            "Something went wrong. We're not sure what.",
        ],
    ),
    footer=FooterPool(
        taglines=[
            "Making products since [YEAR].",
            "Quality not guaranteed. Satisfaction unlikely.",
            "© [YEAR] [COMPANY]. All sales final.",
            "Buy things. It's fun.",
        ],
        copyright_suffixes=[
            "No refunds. No returns. No mercy.",
            "We ship when we ship. Don't ask.",
            "Questions? We'll ignore them.",
        ],
        legal_micro_text=[
            "By buying this product, you agree to everything. "
            "No warranties expressed or implied. "
            "If it breaks, it's your fault. "
            "We are not responsible for anything. Ever. "
            "This product may cause happiness. Or not. "
            "Your data is collected, stored, and potentially sold. "
            "Congratulations on your purchase. Good luck.",
        ],
    ),
    nav=NavPool(
        link_labels=[
            "Shop",
            "Sale",
            "About",
            "Contact",
            "Cart (0)",
        ],
    ),
    trust_bar=TrustBarPool(
        section_titles=[
            "Trusted By",
            "As Seen In",
            "Security Badges",
        ],
        logo_names=[
            "Our Website",
            "Social Media (Follow Us)",
            "Better Business Bureau (Pending)",
            "SSL Secured (Somehow)",
            "Made Up Award",
            "Local News (They Needed Content)",
        ],
    ),
    cta_banner=CtaBannerPool(
        headlines=[
            "Special Offer Just For You!",
            "Don't Miss Out!",
            "Sale Ends Never! (But It Sounds Good)",
            "Limited Time Deal!",
        ],
        subtext=[
            "Order now and receive absolutely nothing extra!",
            "Free shipping on your next order. If you spend $999 more.",
            "Act like you care and checkout now!",
        ],
        cta_texts=[
            "Shop Now",
            "Buy Now",
            "Add To Cart",
        ],
    ),
)

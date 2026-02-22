"""Campaign content pool - full content for category 'campaign'."""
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

CAMPAIGN_POOL = ContentPool(
    hero=HeroPool(
        headlines=[
            "VOTE FOR THE FUTURE! (FUTURE SUBJECT TO CHANGE)",
            "IT'S TIME FOR [CHANGE]!",
            "TOGETHER WE CAN [VERB]!",
            "A NEW DIRECTION! (SAME AS OLD DIRECTION, BUT NEW)",
            "VOTE [CANDIDATE]! (IT'S NOT A SCAM!)",
            "THE CHOICE IS CLEAR! (CHOOSE US!)",
            "OUR CAMPAIGN: [SLOGAN]!",
            "THIS IS THE MOMENT! (FOR VOTING THING)",
            "JOIN THE MOVEMENT! (WE NEED MEMBERS!)",
            "CHANGE STARTS HERE! (OR SOMEWHERE ELSE?)",
        ],
        subheadlines=[
            "We have a plan! It's being developed! Check back later!",
            "Vote for progress! What kind? We're open to interpretation!",
            "Our opponent is the other guy! That's basically all you need to know!",
            "We promise things will change! Just not specifically what!",
            "This is important! We need your support! Any support!",
            "Join us! Or don't! But definitely vote! (For us)!",
            "The future is at stake! We're not sure which one! But stakes!",
            "We have ideas! Some of them are new! Others are old ideas repackaged!",
            "Trust us! We're on the internet! That makes us legitimate!",
            "This election matters! (Every election says that)!",
        ],
        cta_primary=[
            "VOTE NOW",
            "JOIN THE MOVEMENT",
            "SIGN THE PETITION",
            "GET INVOLVED",
            "SUPPORT US",
            "VOLUNTEER",
            "DONATE",
        ],
        cta_secondary=[
            "OUR PLATFORM",
            "MEET THE CANDIDATE",
            "EVENTS",
            "VOLUNTEER",
            "DONATE",
            "OUR STORY",
        ],
        badge_texts=[
            "🗳️ VOTE",
            "📢 JOIN US",
            "💪 TOGETHER",
            "⭐ ENDORSED",
            "🏆 APPROVED",
            "🔥 ON FIRE",
            "🚀 LAUNCHING",
            "💯 100%",
        ],
    ),
    features=FeaturesPool(
        section_titles=[
            "OUR PLATFORM",
            "WHAT WE BELIEVE",
            "KEY PRIORITIES",
            "THE ISSUES",
        ],
        card_headlines=[
            "Jobs",
            "Healthcare",
            "Education",
            "Economy",
            "Environment",
            "Security",
            "Unity",
            "Change",
        ],
        card_bodies=[
            "We'll create jobs! How? By saying we'll create jobs!",
            "Healthcare for everyone! Or some people! At least one person!",
            "Better education! More funding! Less testing! More learning! Probably!",
            "Economic growth! Financial stability! Prosperity! Possibly!",
            "We care about the planet! We recycle! Sometimes!",
            "We'll keep you safe! From things! Possibly other people!",
            "Unity! Togetherness! Common ground! Unless you disagree!",
            "Change! New ideas! Different approach! Not the old way!",
        ],
        card_icons_labels=[
            "💼 Jobs",
            "🏥 Health",
            "📚 Education",
            "💰 Economy",
            "🌍 Environment",
            "🔒 Security",
            "🤝 Unity",
            "🔄 Change",
        ],
    ),
    testimonials=TestimonialsPool(
        section_titles=[
            "WHO SUPPORTS US",
            "ENDORSEMENTS",
            "WHAT PEOPLE ARE SAYING",
        ],
        quotes=[
            "I support this and have for some time.",
            "This is the best campaign I've seen in years.",
            "Finally, a candidate who speaks to my concerns.",
            "I don't fully understand the platform but I like the energy.",
            "My neighbor said they might vote for this person.",
            "They're not the worst option. That's saying something.",
            "I've seen the signs around town. The colors match.",
            "At least they're trying. That's more than some do.",
        ],
        names=[
            "Concerned Citizen",
            "Local Voter",
            "Community Member",
            "Undecided Voter",
            "Average Person",
            "Supporter 47",
            "Faithful Follower",
            "Swing Voter",
        ],
        titles=[
            "Citizen",
            "Voter",
            "Resident",
            "Supporter",
            "Patriot",
            "Advocate",
            "Member",
            "Participant",
        ],
        companies=[
            "The Community",
            "This District",
            "The Public",
            "Local Area",
            "The People",
            "General Public",
            "Various",
            "The Masses",
        ],
        star_captions=[
            "⭐⭐⭐⭐⭐ (Fully Endorsed)",
            "★★★★★ (Would Vote Again)",
            "⭐⭐⭐⭐ (Decent Choice)",
            "★★★★★ (Best Option)",
            "⭐⭐⭐⭐ (The Lesser Evil)",
            "5/5 Stars (Vote)",
        ],
    ),
    about=AboutPool(
        section_titles=[
            "OUR STORY",
            "WHY WE'RE RUNNING",
            "THE MISSION",
        ],
        paragraphs=[
            "We decided to run because... someone had to! "
            "The other options didn't appeal to us! So we stepped up! "
            "Now here we are! Asking for your vote! Isn't democracy great!",
            "We've always wanted to make a difference! And now we can! "
            "By holding office! And making decisions! That affect things! "
            "It's going to be great! Probably! We're cautiously optimistic!",
            "Our mission is to serve! The people! Everyone! "
            "We'll listen to concerns! And address issues! When they come up! "
            "Vote for us! It's your civic duty! Also we'd really appreciate it!",
        ],
    ),
    stats=StatsPool(
        labels=[
            "Days Until Election",
            "Polls Showing",
            "Donors",
            "Volunteers",
            "Signs Planted",
            "Coffee Consumed",
        ],
        values=[
            "[X] Days",
            "+47%",
            "1,000+",
            "500+",
            "10,000+",
            "∞",
        ],
        captions=[
            "*give or take",
            "*margin of error",
            "*give or take",
            "*give or take",
            "*not all ours",
            "*estimated",
        ],
    ),
    faq=FaqPool(
        section_titles=[
            "QUESTIONS",
            "FAQ",
        ],
        questions=[
            "What's your position on [ISSUE]?",
            "How will you pay for [POLICY]?",
            "What experience do you have?",
            "Why should I vote for you?",
            "What's your plan for [PROBLEM]?",
            "Are you better than the other candidate?",
            "Will you actually do what you say?",
        ],
        answers=[
            "Great question! We have thoughts on that! More details coming soon!",
            "We'll find the money! Through responsible budgeting! And creativity!",
            "I've lived a life! And learned things! That qualifies me!",
            "Because we're asking! And the other person is asking too!",
            "We have a comprehensive plan! That addresses that! Eventually!",
            "That's for you to decide! But yes! Obviously!",
            "We'll try our best! That's all we can promise!",
        ],
    ),
    form=FormPool(
        section_titles=[
            "GET INVOLVED",
            "JOIN THE CAMPAIGN",
            "SIGN UP",
        ],
        field_labels=[
            "Your Name",
            "Email Address",
            "Phone Number",
            "How Would You Like To Help",
            "Any Skills To Offer",
        ],
        placeholders=[
            "Who are you?",
            "Where do we email you?",
            "Can we call? (Probably not)",
            "Volunteer / Donate / Spread Word",
            "Anything useful! Or not!",
        ],
        submit_texts=[
            "JOIN US",
            "VOLUNTEER",
            "SIGN UP",
        ],
        success_messages=[
            "You're in! Welcome to the team! (We need people)!",
            "Thanks for signing up! We'll be in touch! (Maybe)!",
            "You're part of the movement now! (Whether you like it or not)!",
        ],
        error_messages=[
            "Oops! Something went wrong! Try again!",
            "Error! We couldn't process that! Try again!",
        ],
    ),
    footer=FooterPool(
        taglines=[
            "Vote [CANDIDATE]!",
            "A vote for us is a vote for... things!",
            "© [YEAR] [CAMPAIGN]! Paid for by us!",
            "The future is at stake! Or something like that!",
        ],
        copyright_suffixes=[
            "Paid for by The Committee For This Thing!",
            "Treasurer: A Person!",
            "Not responsible for broken promises!",
            "We tried our best!",
        ],
        legal_micro_text=[
            "Paid for by [COMMITTEE NAME]! "
            "Treasurer: [PERSON NAME]! "
            "This message was authorized by the campaign! "
            "Not responsible for broken promises! We're doing our best! "
            "Your vote is important! Please exercise your right to vote! "
            "We won't sell your data! We don't know how! "
            "Contact us if you want to help! Or if you have questions! "
            "Remember to vote! Especially for us! That's the main thing! "
            "Democracy! It's a process! We're part of it! For now!",
        ],
    ),
    nav=NavPool(
        link_labels=[
            "Home",
            "Platform",
            "Meet The Candidate",
            "Events",
            "Volunteer",
            "Donate",
        ],
    ),
    trust_bar=TrustBarPool(
        section_titles=[
            "ENDORSED BY",
            "PARTNERS",
            "SUPPORTED BY",
        ],
        logo_names=[
            "Local Newspaper (Maybe)",
            "Union Local 47",
            "Business Association",
            "Civic League",
            "Community Group",
            "Friendly Neighbor",
        ],
    ),
    cta_banner=CtaBannerPool(
        headlines=[
            "VOTE [CANDIDATE]!",
            "THE CHOICE IS CLEAR!",
            "JOIN THE MOVEMENT!",
            "CHANGE IS COMING!",
        ],
        subtext=[
            "Your vote matters! Especially ours! Vote [CANDIDATE]!",
            "Don't wait! Vote now! Or on election day! Whenever works!",
            "Together we can make a difference! Probably!",
        ],
        cta_texts=[
            "VOTE NOW",
            "JOIN US",
            "GET INVOLVED",
        ],
    ),
)

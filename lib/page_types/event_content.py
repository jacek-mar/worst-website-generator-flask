"""Event content pool - full content for category 'event'."""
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

EVENT_POOL = ContentPool(
    hero=HeroPool(
        headlines=[
            "THE EVENT OF [YEAR]! PROBABLY!",
            "DON'T MISS THE BIGGEST [EVENT] OF [YEAR]!",
            "YOU WON'T WANT TO MISS THIS! (YOU MIGHT!)",
            "AN EXPERIENCE YOU'LL NEVER FORGET! (FOR BETTER OR WORSE!)",
            "THE [EVENT] YOU'VE BEEN WAITING FOR!",
            "MARK YOUR CALENDARS! (IF YOU HAVE ONE!)",
            "ONE NIGHT ONLY! (OR TWO! DEPENDS!)",
            "GET READY FOR [EVENT]!",
            "THIS IS THE EVENT! (IT'S IN THE NAME!)",
            "DON'T MISS OUT! (ON WHAT, EXACTLY?)",
        ],
        subheadlines=[
            "Only [X] tickets left! (We keep adding more)!",
            "Doors open at [TIME]! (Or around then)!",
            "Featuring special guests! (TBA, probably)!",
            "The event of the year! (At least until next year)!",
            "Expect the unexpected! (We certainly are)!",
            "This will be legendary! (For better or worse)!",
            "Don't tell anyone! (But tell everyone)!",
            "You need to be there! (But we can't make you)!",
            "This is going to be big! (We think so)!",
            "Be part of history! (Or just a party)!",
        ],
        cta_primary=[
            "GET TICKETS!",
            "REGISTER NOW!",
            "SECURE YOUR SPOT!",
            "BOOK NOW!",
            "RSVP!",
            "JOIN US!",
            "DON'T MISS IT!",
        ],
        cta_secondary=[
            "VIEW SCHEDULE",
            "SEE LINEUP",
            "LEARN MORE",
            "OUR STORY",
            "SPONSORS",
            "FAQ",
        ],
        badge_texts=[
            "🎉 LIVE",
            "🔥 HOT TICKETS",
            "⏰ SELLING FAST",
            "⭐ FEATURED",
            "🎤 SPECIAL GUEST",
            "📅 SAVE THE DATE",
            "🎫 LIMITED",
            "🚀 DON'T MISS",
        ],
    ),
    features=FeaturesPool(
        section_titles=[
            "WHAT TO EXPECT",
            "WHY ATTEND",
            "EVENT HIGHLIGHTS",
            "WHAT'S IN STORE",
        ],
        card_headlines=[
            "Live Music",
            "Great Food",
            "Open Bar",
            "Networking",
            "Entertainment",
            "Special Guests",
            "Photo Ops",
            "Memories",
        ],
        card_bodies=[
            "Playing songs! Hopefully good ones!",
            "Eat until you regret it! Or just until you're full!",
            "Drink things! (Please drink responsibly)!",
            "Meet people! Or avoid them! Your choice!",
            "Watch things happen! Most of it planned!",
            "Famous-ish people! They might show up!",
            "Take pictures! For the memories! Or Instagram!",
            "Have a time! Whether you remember it or not!",
        ],
        card_icons_labels=[
            "🎵 Music",
            "🍔 Food",
            "🍹 Drinks",
            "🤝 Meet",
            "🎭 Show",
            "⭐ Guests",
            "📸 Photos",
            "💭 Memories",
        ],
    ),
    testimonials=TestimonialsPool(
        section_titles=[
            "WHAT PAST ATTENDEES SAY",
            "REVIEWS FROM LAST YEAR",
            "PEOPLE WHO CAME",
        ],
        quotes=[
            "I attended last year's event and time passed.",
            "It was an event. There was event-ing. I'm pretty sure.",
            "Would I go again? Maybe. Probably not. Hard to say.",
            "The food was... there. And it was food. That's something.",
            "I met some people. Made some memories. Can't remember them though.",
            "The venue was big. Lots of people. Movement detected.",
            "Event happened. I was there. 10/10 would experience again.",
            "Not my first choice. But it wasn't terrible. That's a win.",
        ],
        names=[
            "Event Attendee 47",
            "Party Person",
            "Festival Goer",
            "Local Resident",
            "First Timer",
            "Regular Attendee",
            "Satisfied Guest",
            "Experience Seeker",
        ],
        titles=[
            "Guest",
            "Attendee",
            "Party Goer",
            "Event Lover",
            "Night Owl",
            "Socialite",
            "Guest",
            "Visitor",
        ],
        companies=[
            "The Crowd",
            "The Masses",
            "The Public",
            "General Public",
            "Various",
            "Attendance List",
            "Guest List",
            "The Masses",
        ],
        star_captions=[
            "⭐⭐⭐⭐⭐ (Time Passed)",
            "★★★★★ (It Happened)",
            "⭐⭐⭐⭐ (Not Bad)",
            "★★★★★ (Would Event Again)",
            "⭐⭐⭐⭐ (Eventful)",
            "5/5 Stars (There Was An Event)",
        ],
    ),
    about=AboutPool(
        section_titles=[
            "OUR STORY",
            "HOW IT STARTED",
            "WHAT THIS IS",
        ],
        paragraphs=[
            "We wanted to throw an event! So we did! "
            "It was supposed to be one time! But people came! "
            "So now we do it again! And again! It's a whole thing!",
            "It started with a idea! And some planning! And alcohol! "
            "The first event was chaos! But fun chaos! "
            "We've been doing it ever since! Year after year!",
            "This is [EVENT]! It's exactly what it sounds like! "
            "There's music! And people! And more music! "
            "What more do you need to know! Come and see!",
        ],
    ),
    stats=StatsPool(
        labels=[
            "Years Running",
            "Attendees",
            "Tickets Sold",
            "Hours Of Music",
            "Calories Consumed",
            "Memories Made",
        ],
        values=[
            "7",
            "10,000+",
            "50,000+",
            "∞",
            "Countless",
            "Priceless",
        ],
        captions=[
            "*give or take",
            "*give or take more",
            "*including repeats",
            "*continuous",
            "*we don't want to know",
            "*not all good",
        ],
    ),
    faq=FaqPool(
        section_titles=[
            "QUESTIONS YOU MIGHT HAVE",
            "FAQ",
        ],
        questions=[
            "Will there be food?",
            "Is there parking?",
            "What should I wear?",
            "Can I get a refund?",
            "Is this appropriate for kids?",
            "What time should I arrive?",
            "Will there be an afterparty?",
        ],
        answers=[
            "Food is a possibility we are exploring! Ask your stomach!",
            "There is parking somewhere! Maybe! Good luck!",
            "Clothes! Wear clothes! That's the requirement!",
            "Refunds? What's that? Once you buy, you buy!",
            "Kids? At an event? That's a question for parents!",
            "On time! Or early! Or late! Just show up eventually!",
            "Afterparty? There might be! Ask around!",
        ],
    ),
    form=FormPool(
        section_titles=[
            "GET TICKETS",
            "REGISTER NOW",
            "SECURE YOUR SPOT",
        ],
        field_labels=[
            "Your Name",
            "Email Address",
            "Phone Number",
            "How Many Tickets",
            "Any Special Requests",
        ],
        placeholders=[
            "Who are you?",
            "Where do we send tickets?",
            "Can we call you?",
            "1, 2, or 47?",
            "Tell us anything! (Probably won't help)",
        ],
        submit_texts=[
            "GET TICKETS",
            "REGISTER",
            "SECURE MY SPOT",
        ],
        success_messages=[
            "You're in! See you there! (We think)!",
            "Tickets secured! Don't lose them! (Or do, it's fine)!",
            "Registration complete! See you at the event!",
        ],
        error_messages=[
            "Oops! Something went wrong! Try again!",
            "Error! We couldn't process that! Try again!",
        ],
    ),
    footer=FooterPool(
        taglines=[
            "See you at the event!",
            "Don't miss it! Or do! Your loss!",
            "© [YEAR] [EVENT]! Made with chaos!",
            "This is going to be big!",
        ],
        copyright_suffixes=[
            "No refunds! No take-backs!",
            "Event happens rain or shine! Or virtually!",
            "You break it, you bought it!",
        ],
        legal_micro_text=[
            "By attending, you agree to have fun! Or at least try! "
            "We won't be responsible for anything! Good times or bad! "
            "Photos will be taken! You might be in them! Embrace it! "
            "Security will be there! To keep things safe! "
            "Don't do anything stupid! Or do! It's your choice! "
            "This is an event! Things will happen! That's the point! "
            "Come ready to have a time! That's what it's all about!",
        ],
    ),
    nav=NavPool(
        link_labels=[
            "Home",
            "Tickets",
            "Schedule",
            "FAQ",
            "Contact",
        ],
    ),
    trust_bar=TrustBarPool(
        section_titles=[
            "SPONSORED BY",
            "SUPPORTED BY",
            "PARTNERS",
        ],
        logo_names=[
            "Local Business 1",
            "Local Business 2",
            "Beverage Company",
            "Some Brand",
            "Friend's Dad's Company",
            "Sponsor Placeholder",
        ],
    ),
    cta_banner=CtaBannerPool(
        headlines=[
            "GET YOUR TICKETS NOW!",
            "DON'T MISS OUT!",
            "SECURE YOUR SPOT BEFORE IT'S GONE!",
            "THIS IS GOING TO BE LEGENDARY!",
        ],
        subtext=[
            "Tickets are selling! Or not! But get them anyway!",
            "The event is happening! Whether you're there or not!",
            "Don't be the one who didn't go! That would be sad!",
        ],
        cta_texts=[
            "GET TICKETS",
            "REGISTER NOW",
            "JOIN US",
        ],
    ),
)

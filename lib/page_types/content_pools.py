"""
Content pool dataclasses and stub pool for S1-B.
Full content added in S2.
"""
from dataclasses import dataclass


@dataclass
class HeroPool:
    headlines: list[str]
    subheadlines: list[str]
    cta_primary: list[str]
    cta_secondary: list[str]
    badge_texts: list[str]


@dataclass
class FeaturesPool:
    section_titles: list[str]
    card_headlines: list[str]
    card_bodies: list[str]
    card_icons_labels: list[str]


@dataclass
class TestimonialsPool:
    section_titles: list[str]
    quotes: list[str]
    names: list[str]
    titles: list[str]
    companies: list[str]
    star_captions: list[str]


@dataclass
class AboutPool:
    section_titles: list[str]
    paragraphs: list[str]


@dataclass
class StatsPool:
    labels: list[str]
    values: list[str]
    captions: list[str]


@dataclass
class FaqPool:
    section_titles: list[str]
    questions: list[str]
    answers: list[str]


@dataclass
class FormPool:
    section_titles: list[str]
    field_labels: list[str]
    placeholders: list[str]
    submit_texts: list[str]
    success_messages: list[str]
    error_messages: list[str]


@dataclass
class FooterPool:
    taglines: list[str]
    copyright_suffixes: list[str]
    legal_micro_text: list[str]


@dataclass
class NavPool:
    link_labels: list[str]


@dataclass
class TrustBarPool:
    section_titles: list[str]
    logo_names: list[str]


@dataclass
class CtaBannerPool:
    headlines: list[str]
    subtext: list[str]
    cta_texts: list[str]


@dataclass
class ContentPool:
    hero: HeroPool
    features: FeaturesPool
    testimonials: TestimonialsPool
    about: AboutPool
    stats: StatsPool
    faq: FaqPool
    form: FormPool
    footer: FooterPool
    nav: NavPool
    trust_bar: TrustBarPool
    cta_banner: CtaBannerPool


# Minimal stub pool for S1-B (replaced in S2)
STUB_POOL = ContentPool(
    hero=HeroPool(
        headlines=["WELCOME TO THE WORST WEBSITE"],
        subheadlines=["It just works. Allegedly."],
        cta_primary=["Click Here"],
        cta_secondary=["Or Don't"],
        badge_texts=["🚀 LIVE"],
    ),
    features=FeaturesPool(
        section_titles=["Features"],
        card_headlines=["Feature One", "Feature Two", "Feature Three"],
        card_bodies=["It does something.", "It does another thing.", "We're not sure."],
        card_icons_labels=["🚀 Speed"],
    ),
    testimonials=TestimonialsPool(
        section_titles=["Testimonials"],
        quotes=["Great!", "Wow!", "Amazing!"],
        names=["A Person", "Another Person"],
        titles=["Customer"],
        companies=["A Company"],
        star_captions=["⭐⭐⭐⭐⭐"],
    ),
    about=AboutPool(section_titles=["About"], paragraphs=["We exist."]),
    stats=StatsPool(labels=["Users"], values=["100+"], captions=["*approximately"]),
    faq=FaqPool(
        section_titles=["FAQ"],
        questions=["What is this?"],
        answers=["Good question."],
    ),
    form=FormPool(
        section_titles=["Contact Us"],
        field_labels=["Your Name", "Your Email", "Your Message"],
        placeholders=["Name", "email@example.com", "Say something"],
        submit_texts=["Submit"],
        success_messages=["Thanks!"],
        error_messages=["Error."],
    ),
    footer=FooterPool(
        taglines=["© 2026 Worst Website Generator"],
        copyright_suffixes=["All rights reserved."],
        legal_micro_text=["Terms apply."],
    ),
    nav=NavPool(link_labels=["Home", "About", "Contact"]),
    trust_bar=TrustBarPool(section_titles=["Trusted By"], logo_names=["Everyone"]),
    cta_banner=CtaBannerPool(
        headlines=["Get Started Today"],
        subtext=["Join us."],
        cta_texts=["Sign Up"],
    ),
)

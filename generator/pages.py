# Copy for the section pages (/about/, /work/, /services/, /process/, /faq/) and the homepage previews.
# Only facts already on the site or confirmed by the owner. Prices only as set in PRICES (Dec 11 2026 spec). No Top Rated claim, no dashes.

DESIGNATION = "Video Editor and Motion Graphics Designer"

WHY = [
    ("Edits built for retention", "Strong hooks, tight pacing and clean sound, so viewers stay till the end."),
    ("Editing and motion graphics in one", "One person handles the cut and the animation, so your videos keep one consistent style."),
    ("A clear, fast process", "A plan before we start, timestamped review notes and agreed revision rounds."),
    ("Trusted by real clients", "100% Job Success on Upwork and a 5.0 client rating, with work for apps, SaaS brands and companies worldwide."),
]

# (name, two letter badge, badge hue). Badges are simple text marks in the site's own style, not brand logos.
TOOLS_EDIT = [("After Effects", "Ae", 262), ("Premiere Pro", "Pr", 280), ("DaVinci Resolve", "Dv", 200), ("Photoshop", "Ps", 210), ("Illustrator", "Ai", 36), ("CapCut", "Cc", 190)]

TOOLS_AI = [
    ("Higgsfield", "Hf", 150, "AI video and image generation for concept shots, product scenes and ad variations."),
    ("Google Flow", "Gf", 225, "Google's AI filmmaking tool, built on Veo, for cinematic generated clips and B roll."),
    ("ElevenLabs", "El", 300, "AI voiceovers and multilingual voices for explainers, ads and localisation."),
    ("Kling AI", "Kl", 330, "Image to video and text to video for motion shots that are hard to film."),
]

STEPS = [
    ("In", "Brief", "Goal, platform, references, footage."),
    ("Cut", "First edit", "Hook and pacing first. Then motion, captions, sound."),
    ("Notes", "Review", "Timestamped notes. I refine until it feels right."),
    ("Out", "Deliver", "Exports sized for every platform. Ready to post."),
]

PROCESS_INFO = [
    ("What I need from you", ["The goal of the video and where it will be posted", "The length, plus one or two reference videos you like", "Raw footage or assets in a shared folder (Google Drive, Dropbox or WeTransfer)", "Your fonts, colours and logo, if you have them"]),
    ("Reviews and revisions", ["You get a first edit with the hook and pacing in place", "You send timestamped notes, so every change is clear", "We agree the number of revision rounds before we start", "I refine the edit until it feels right"]),
    ("Delivery", ["Clean exports sized for each platform you post on", "Vertical, square and horizontal versions where you need them", "Captions burned in or as a separate file", "Files shared in the same folder as your footage"]),
    ("Working across time zones", ["I'm in Rajkot, India (UTC+5:30)", "Clients in the US, UK and Europe often get overnight progress", "Updates on WhatsApp, email or the platform you hired me on", "Reviews planned around your working hours"]),
]

FAQ_ALL = [
    ("What kind of videos do you edit?", "[Short-form Reels, TikToks and YouTube Shorts](services/short-form-video-editing/), YouTube and long-form videos, [motion graphics](services/motion-graphics/), [SaaS and app explainers](services/saas-video-editing/), [UGC and paid social ads](services/ugc-ad-creative-editing/), [corporate and event videos](services/corporate-video-editing/), and [AI video](services/ai-video/)."),
    ("Do you work with clients outside India?", "Yes. I am based in Rajkot, India (UTC+5:30) and work remotely with brands, startups, agencies and creators worldwide. I plan reviews around your time zone."),
    ("How do I work with you?", "Send a message through the [contact form on the hire page](hire-video-editor/), WhatsApp or email with your video idea, platform and deadline. You can also hire me through Upwork or Fiverr if you prefer platform payment protection."),
    ("What do you need from me to start?", "A short brief: the goal, the platform, the length, a few reference videos, and your raw footage or assets."),
    ("How do I send footage?", "Share a Google Drive, Dropbox or WeTransfer link. Organised folders make the edit faster."),
    ("How fast can you deliver?", "Simple short-form edits are often delivered in one to two days. Longer YouTube edits and custom motion graphics take longer. You get a clear timeline before we start."),
    ("How much does a video cost?", "Short form edits start from $20 and SaaS videos run from $100 to $1000. See the full [pricing](about/#pricing) for every service. Final price depends on the video length, style and revisions. Monthly batches keep your style consistent and your schedule predictable."),
    ("Can I work with you on ongoing monthly editing?", "Yes. Many clients send footage every week and get a steady flow of edited videos in one consistent style."),
    ("How many revisions do I get?", "We agree the number of revision rounds before starting. You send timestamped notes for each round, so every change is clear."),
    ("Do you add captions?", "Yes. Animated captions are included in [short-form edits](services/short-form-video-editing/), styled to match your brand and kept inside each platform's safe zone."),
    ("Can you turn a long video or podcast into short clips?", "Yes. I find the strongest moments, reframe them vertically, add a new hook and captions, and export each one as its own short. See [short-form video editing](services/short-form-video-editing/)."),
    ("Which tools do you use?", "After Effects, Premiere Pro, DaVinci Resolve, Photoshop, Illustrator and CapCut for editing and design, plus AI tools such as Higgsfield, Google Flow, ElevenLabs and Kling AI when a project needs generated shots or voiceover. More on [AI video](services/ai-video/)."),
]

CLIENT_WORK = [
    ("Hingly", "App promo ads", "Promo videos for a reading app for news and book summaries in Hinglish: a 1:1 presenter ad, a 9:16 daily habit hook and a 16:9 Play Store preview.",
     [("Case study on Behance", "https://www.behance.net/gallery/259224347/Hingly-UGC-and-App-Promo-Ad-Creatives"), ("Watch the 9:16 ad", "https://www.youtube.com/shorts/KsOgqJzylMQ")]),
    ("Brainrot App", "UGC demo video", "A 59 second vertical demo: a presenter talking to camera, word by word captions and animated app inserts.",
     [("Watch the demo", "https://www.youtube.com/shorts/vjyM86us8qY")]),
    ("DataX Connect", "Motion graphics, via Believe Edits", "Motion graphics reels for DataX Connect's Instagram and a recap of their DCAC event, built on the client's own fonts and colours.",
     [("Watch the reel", "https://www.youtube.com/shorts/jMC8F0A9l10"), ("Watch the DCAC recap", "https://www.youtube.com/shorts/h-Q3JeqKXQY")]),
]

# ---------- Dec 11 2026 spec: prices, packages and client countries ----------
# Only these numbers may appear on the site. Keys match SERVICES[*]["key"]; "long" has no service page.
FLEX = "Final price depends on the video length, style and revisions. The upper end is not fixed, tell me your budget and we will discuss what works."
PRICES = [
    ("short", "Short form", "from $20"),
    ("long", "Long form", "from $60 per 2 minutes"),
    ("saas", "SaaS", "$100 to $1000"),
    ("motion", "Motion graphics", "from $50"),
    ("ai", "AI video", "from $30"),
    ("ugc", "UGC and ad creative", "from $50"),
    ("corporate", "Corporate videos", "from $100"),
]
PRICE = {k: v for k, _, v in PRICES}
# (slug, name, price, line, bullets, contact form option, most popular)
PACKAGES = [
    ("short-form", "Short Form Pack", "from $20", "Reels, Shorts and TikTok edits.",
     ["Hook in the first 3 seconds", "Captions and sound design", "Ready to post on every platform"], "Short-form video editing", False),
    ("saas-demo", "SaaS Demo Pack", "$100 to $1000", "Product demos, explainers and onboarding videos.",
     ["Script and pacing built for conversions", "Clean product visuals and motion", "Onboarding and feature videos"], "SaaS or product video", True),
    ("long-form", "Long Form Pack", "from $60 per 2 minutes", "YouTube videos, podcasts and interviews.",
     ["Retention editing that holds viewers", "B-roll, captions and sound", "Chapters included"], "YouTube or long-form editing", False),
    ("motion-graphics", "Motion Graphics Pack", "from $50", "Logo animation, kinetic typography and titles.",
     ["Logo animation and intros", "Kinetic typography and titles", "Custom animation for your brand"], "Motion graphics", False),
    ("ugc-ads", "UGC and Ad Pack", "from $50", "Ad creatives and UGC videos for paid campaigns.",
     ["Hook variations for testing", "Scroll stopping first 3 seconds", "Multiple ad variants from one idea"], "UGC or ad creatives", False),
    ("corporate", "Corporate Pack", "from $100", "Brand videos, internal videos and event recaps.",
     ["Brand films and company stories", "Internal and training videos", "Event recaps and highlights"], "Corporate or event video", False),
    ("ai-video", "AI Video Pack", "from $30", "AI assisted video and avatar videos.",
     ["AI avatar and spokesperson videos", "AI B-roll and visuals", "Human editing finish on every video"], "AI video", False),
]
LANGUAGES = "English, Hindi, Gujarati, German, French, Italian, Danish, Dutch, Luxembourgish, Korean, Swedish, Māori, Mandarin, Malay, Tamil, Norwegian, Finnish, Spanish, Portuguese, Japanese, Arabic"
COUNTRIES = [
    ("in", "India", "Hindi, English, Gujarati"), ("us", "United States", "English"), ("ch", "Switzerland", "German, French, Italian"),
    ("gb", "United Kingdom", "English"), ("au", "Australia", "English"), ("ca", "Canada", "English, French"),
    ("de", "Germany", "German"), ("dk", "Denmark", "Danish"), ("nl", "Netherlands", "Dutch"),
    ("lu", "Luxembourg", "Luxembourgish, French, German"), ("fr", "France", "French"), ("at", "Austria", "German"),
    ("kr", "South Korea", "Korean"), ("be", "Belgium", "Dutch, French, German"), ("sg", "Singapore", "English, Mandarin, Malay, Tamil"),
    ("se", "Sweden", "Swedish"), ("nz", "New Zealand", "English, Māori"), ("ie", "Ireland", "English"),
    ("no", "Norway", "Norwegian"), ("fi", "Finland", "Finnish"), ("es", "Spain", "Spanish"),
    ("it", "Italy", "Italian"), ("pt", "Portugal", "Portuguese"), ("jp", "Japan", "Japanese"),
    ("ae", "United Arab Emirates", "Arabic, English"),
]
assert len(COUNTRIES) == 25

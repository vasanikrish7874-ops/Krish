/* Site content in one place.
   Videos come from the YouTube channel playlists. To add one: { id: "YouTube video ID", t: "Title", type: "category key", v: true if vertical/Short }.
   "featured" lists the IDs shown first on the homepage, in order. */

window.KV = {
  channel: "https://www.youtube.com/@RandomEdits7k",
  playlists: "https://www.youtube.com/@RandomEdits7k/playlists",
  showreel: "mFJXAx0ZV_w",
  showreelLength: 86,
  drive: "https://drive.google.com/drive/folders/18C-raRfWS1MRroLgGJE3vk1vB7G6b79E",
  behance: "https://www.behance.net/krishvasani",

  categories: [
    { key: "saas",   label: "SaaS",            kind: "SaaS animation" },
    { key: "motion", label: "Motion graphics", kind: "Motion graphics" },
    { key: "short",  label: "Short-form",      kind: "Short-form edit" },
    { key: "long",   label: "Long-form",       kind: "Long-form edit" },
    { key: "ai",     label: "AI video",        kind: "AI video" },
    { key: "ugc",    label: "UGC & ads",       kind: "UGC ad" },
    { key: "event",  label: "Events",          kind: "Event promo" },
    { key: "game",   label: "Game & app",      kind: "Game promo" }
  ],

  work: [
    { id: "gM4jm7wjk6w", t: "Murf AI",                type: "saas", v: true, d: 64 },
    { id: "zGXA3r8mebU", t: "Firecrawl",              type: "saas", d: 57 },
    { id: "MPAUnbHmwBs", t: "Versely",                type: "saas", d: 62 },
    { id: "7wg7HHc4j-U", t: "Claude x Versely",       type: "saas", d: 67 },
    { id: "WDwawSFiSEs", t: "NetWise B2B SaaS",       type: "saas", d: 80 },
    { id: "qNAvaR3TfD0", t: "Flair",                  type: "saas", d: 140 },
    { id: "8NLzSu7_u9o", t: "Website SaaS Promo",     type: "saas", d: 23 },

    { id: "VENN5hayK30", t: "ClaimlyFit",             type: "motion", v: true, d: 32 },
    { id: "1Fa6Z4UdKnY", t: "Recall Vault",           type: "motion", v: true, d: 58 },
    { id: "jMC8F0A9l10", t: "DataX Connect",          type: "motion", v: true, d: 67 },
    { id: "-vgnl0VSm3U", t: "Otium Creative",         type: "motion", v: true, d: 59 },
    { id: "GcXjFENzFg4", t: "Math Opti",              type: "motion", v: true, d: 28 },
    { id: "cGw8MRb3utE", t: "SWT",                    type: "motion", v: true, d: 75 },
    { id: "q2zOOIrnypw", t: "Audio Octave",           type: "motion", v: true, d: 53 },
    { id: "l95XVI9pnr0", t: "Protocol",               type: "motion", v: true, d: 45 },
    { id: "y_GGMI1shbY", t: "Dark Matter",            type: "motion", v: true, d: 25 },
    { id: "CjAjboP2d20", t: "Alex",                   type: "motion", v: true, d: 32 },
    { id: "JvvZyD_vuh8", t: "CC Ranchi",              type: "motion", v: true, d: 24 },
    { id: "qOtDzy5sNrM", t: "Bi Chuskigola",          type: "motion", v: true, d: 21 },
    { id: "sd3V00279LY", t: "Birthday Motion",        type: "motion", v: true, d: 12 },
    { id: "gldhRR2e4Qk", t: "Motion Reel One",        type: "motion", v: true, d: 76 },
    { id: "vQ7ucvALW9k", t: "Motion Reel Two",        type: "motion", v: true, d: 62 },

    { id: "KsOgqJzylMQ", t: "Hingly Ad",              type: "short", v: true, d: 21 },
    { id: "VcgoVqOiAhE", t: "Claude Skills",          type: "short", v: true, d: 69 },
    { id: "h-Q3JeqKXQY", t: "DCAC Event Recap",       type: "short", v: true, d: 110 },
    { id: "FNDJohsJHEM", t: "Everbound Explorers",    type: "short", v: true, d: 72 },
    { id: "67o4GCmePEc", t: "Real Estate Edit",       type: "short", v: true, d: 59 },
    { id: "DXBX5Q1U8mw", t: "Match Cut Logo",         type: "short", v: true, d: 5 },
    { id: "C-DeHwy5SWo", t: "Speed Ramp Office",      type: "short", v: true, d: 36 },
    { id: "Y7qDaqgmCtI", t: "Event Edit",             type: "short", v: true, d: 48 },
    { id: "tEAfx7hA8hw", t: "CC Podcast",             type: "short", v: true, d: 45 },
    { id: "6GhsOmSS4s4", t: "Video Call with God",    type: "short", v: true, d: 82 },

    { id: "WG-vIK6nXkM", t: "Acquisition",            type: "long", d: 100 },
    { id: "-rTX0gkGr3g", t: "SBR Branding",           type: "long", d: 380 },
    { id: "ZKsVT84fhug", t: "CC Ranchi, 2 Years",     type: "long", d: 312 },
    { id: "5CH-XyDLA1k", t: "Industry",               type: "long", d: 95 },
    { id: "4gy8ZZxXXGk", t: "The Way People Treat You", type: "long", d: 264 },

    { id: "qPqxmzAE9n8", t: "Captain Tractors",       type: "ai", v: true, d: 39 },
    { id: "-Zuux4Q7f8Q", t: "ClaimlyFit AI",          type: "ai", v: true, d: 27 },
    { id: "TVtA8Fysm1Y", t: "Hinge Product AI",       type: "ai", v: true, d: 23 },

    { id: "wkWi8H48CsA", t: "Reps AI",                type: "ugc", v: true, d: 19 },
    { id: "vjyM86us8qY", t: "Brainrot App",           type: "ugc", v: true, d: 59 },

    { id: "i0Cohli25IM", t: "WelTrade Gala",          type: "event", d: 63 },
    { id: "6vf6uFTgCmQ", t: "Weltrade at PRO FX",     type: "event", d: 61 },
    { id: "VOHDvXO1cGg", t: "Cash Flow Loop Opener",  type: "event", d: 26 },

    { id: "s6RzyQ-Y3hU", t: "Aether Archive",         type: "game", v: true, d: 52 }
  ],

  featured: ["zGXA3r8mebU", "gM4jm7wjk6w", "MPAUnbHmwBs", "VENN5hayK30", "KsOgqJzylMQ", "WDwawSFiSEs", "1Fa6Z4UdKnY", "qPqxmzAE9n8", "6vf6uFTgCmQ", "wkWi8H48CsA", "WG-vIK6nXkM", "h-Q3JeqKXQY"],

  /* Real reviews only, copied from public profiles. */
  reviews: [
    { quote: "Working with this freelancer was an outstanding experience from start to finish. He created 5 high-quality promotional videos for my app, Hingly, and every single one exceeded my expectations.",
      name: "Hmnews A.", role: "App founder, Hingly", source: "Upwork", job: "UGC content for social media", featured: true },
    { quote: "Very Cooperatve and easily understands the requirements.",
      name: "devdeep0111", role: "Client, India", source: "Fiverr", job: "Social media videos" },
    { name: "Mobile game studio", source: "Upwork", job: "Ad creatives for a mobile game" },
    { name: "Brainrot App", source: "Upwork", job: "Short-form content editor" }
  ],

  posts: [
    {
      slug: "video-hook-first-3-seconds", tag: "Short-form",
      title: "How to hook viewers in the first 3 seconds",
      excerpt: "The opening decides if anyone sees the rest. Here is how I build it."
    },
    {
      slug: "animated-caption-timing", tag: "Short-form",
      title: "Animated captions: style and timing that feel natural",
      excerpt: "Captions should move with the voice, not race ahead of it."
    },
    {
      slug: "pacing-retention-cuts", tag: "Short-form",
      title: "Pacing cuts that keep people watching",
      excerpt: "Retention is a rhythm. Every cut either earns attention or spends it."
    },
    {
      slug: "saas-explainer-video-guide", tag: "SaaS",
      title: "SaaS explainer videos: a complete guide",
      excerpt: "A good explainer makes your product obvious in under two minutes."
    },
    {
      slug: "short-form-vs-long-form-editing", tag: "Short-form",
      title: "Short-form vs long-form editing",
      excerpt: "Same footage, different rules. What changes between a Reel and a YouTube video."
    },
    {
      slug: "how-to-brief-a-video-editor", tag: "Hiring",
      title: "How to brief a video editor",
      excerpt: "A good brief saves days. This is what I ask every client for."
    }
  ]
};

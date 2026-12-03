"""
Builds the SEO / GEO / AEO content pages for gtmmanagers.com.

Run from the repo root:  python tools/build_pages.py
It writes <slug>/index.html for every page in PAGES, plus sitemap.xml and llms.txt.
The homepage (index.html) is never touched.

Content rules (keep them when editing):
  - Answer-first: every page opens with a 40-70 word direct answer (what AI engines quote).
  - Only claims we can stand behind. No invented stats, ratings or client names.
  - Competitor facts must be publicly verifiable and neutral in tone.
"""
import json, html, os, datetime

SITE = "https://gtmmanagers.com"
TODAY = "2026-12-03"
BRAND = "GTM Managers"
CONTACT = "/#contact"
ORG_ID = SITE + "/#org"

# --------------------------------------------------------------------------------------
# Shared building blocks
# --------------------------------------------------------------------------------------
def table(head, rows):
    h = "".join(f"<th scope=\"col\">{c}</th>" for c in head)
    b = "".join("<tr>" + "".join((f"<th scope=\"row\">{c}</th>" if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

ENGINE = ul([
    "<b>Outbound email</b> from separate, warmed sending domains, with verified lists and copy you approve.",
    "<b>LinkedIn outreach</b> written in your voice and sent from your profile to the decision-makers who sign.",
    "<b>Buying signals</b>: funding rounds, hiring, new leaders and public questions turned into timely first messages.",
    "<b>AI search (GEO / AEO)</b>: answer and comparison pages that ChatGPT, Claude, Gemini and Perplexity cite.",
    "<b>Meetings and CRM</b>: calls booked in the buyer's time zone, every conversation logged in HubSpot or Salesforce.",
])

PROCESS = ol([
    "<b>Define the buyer</b> - roles, company types, regions, buying signals and what counts as qualified.",
    "<b>Build the base</b> - separate warmed domains, verified contact lists, profiles ready to post.",
    "<b>Write and launch</b> - drafts for every channel, your sign-off on each campaign, sent in the buyer's hours.",
    "<b>Handle replies</b> - interested replies routed to you with context; bounces and opt-outs closed.",
    "<b>Learn and scale</b> - weekly pipeline review, refined messages and lists, then the next channel or market.",
])

OWNERSHIP = ul([
    "<b>Run for you</b>: set-up, writing, sending and replies.",
    "<b>Approved by you</b>: nothing sends without your sign-off.",
    "<b>Owned by you</b>: the domains, mailboxes, lists, leads and CRM records, from day one.",
    "<b>A named senior GTM manager</b> on your account: daily routed replies, a weekly pipeline review and a monthly strategy call.",
])

# --------------------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------------------
PAGES = []

def page(**kw):
    PAGES.append(kw)

# ---------- Pillar ----------
page(
    slug="go-to-market-agency", group="Services", nav="Go-to-market agency",
    title="Go-To-Market Agency for B2B Companies | GTM Managers",
    desc="Done-for-you go-to-market agency: outbound email, LinkedIn, buying signals and AI search that book qualified calls in the US, UK, Japan and Middle East.",
    keywords="go-to-market agency, GTM agency, B2B go-to-market, GTM strategy agency, outsourced go-to-market, market entry agency",
    eyebrow="Go-to-market agency",
    h1='A go-to-market agency that delivers <span class="serif">booked calls.</span>',
    answer="GTM Managers is a done-for-you go-to-market agency for B2B products and enterprises. A named senior GTM manager builds and runs your outbound email, LinkedIn outreach, buying-signal prospecting and AI-search visibility in the US, UK, Japan or the Middle East. You approve every message, own every asset, and receive qualified sales calls, not activity reports.",
    sections=[
        ("What a go-to-market agency does", "<p>A go-to-market (GTM) agency takes responsibility for getting a product in front of the people who buy it. Strategy decks are the easy part. The hard part is the daily operation: choosing the market, finding the buyers, building safe sending infrastructure, writing for each audience, answering replies and booking meetings. GTM Managers runs that whole operation as one system.</p>"),
        ("The five parts of the lead engine", ENGINE + "<p>We start with the one or two parts most likely to reach your buyer, prove them, then switch on the next.</p>"),
        ("How an engagement runs", PROCESS),
        ("You keep control", OWNERSHIP),
        ("Who it is for", "<p>B2B software and AI companies, manufacturers and exporters, professional and IT services firms, and enterprises opening a new region in the <a href=\"/us-market-entry/\">United States</a>, <a href=\"/uk-market-entry/\">United Kingdom</a>, <a href=\"/japan-market-entry/\">Japan</a> or the <a href=\"/middle-east-market-entry/\">Middle East</a>.</p>"),
    ],
    faq=[
        ("What is a go-to-market agency?", "A go-to-market agency plans and runs the work that puts a product in front of qualified buyers: market and buyer definition, outbound channels, messaging, reply handling and meeting booking. GTM Managers runs this end to end and measures success in booked, qualified calls."),
        ("How is a GTM agency different from a lead generation tool?", "A tool such as Apollo, Smartlead or Instantly gives you data or sending software that your team must operate. A GTM agency supplies the people and process: strategy, copy, infrastructure, daily sending, reply handling and booking, with results reported as meetings."),
        ("Do you replace our sales team?", "No. We fill the top of your pipeline with conversations from the right people. Your team, or you, take it from the first call."),
        ("Which markets do you cover?", "The United States, United Kingdom, Japan and the Middle East, including the UAE (Dubai) and Saudi Arabia (Riyadh). Each market gets its own channel mix, cadence and tone."),
    ],
    service="Go-to-market agency services",
)

page(
    slug="b2b-lead-generation-agency", group="Services", nav="B2B lead generation agency",
    title="B2B Lead Generation Agency | Done-for-You Outbound",
    desc="Done-for-you B2B lead generation and appointment setting. We run outbound email and LinkedIn, handle replies and book qualified meetings you own.",
    keywords="B2B lead generation agency, appointment setting agency, done-for-you outbound, outbound lead generation, sales meeting booking service, SDR outsourcing",
    eyebrow="B2B lead generation agency",
    h1='B2B lead generation that ends in a <span class="serif">calendar invite.</span>',
    answer="GTM Managers is a done-for-you B2B lead generation and appointment-setting agency. We build the target list, set up separate warmed sending domains, write and send outbound email and LinkedIn messages you approve, handle every reply, and book qualified meetings into your calendar. A lead only counts when the right person has replied with interest and agreed to talk.",
    sections=[
        ("What counts as a qualified lead", "<p>We define it with you before launch: the right role, at a company that fits your profile, in a market you sell to, who has replied with interest and agreed to talk. Opens and clicks never count. That definition is what we are measured against.</p>"),
        ("What we run", ENGINE),
        ("Why done-for-you beats doing it in-house", "<p>Hiring an SDR team means recruiting, ramp time, tooling, deliverability expertise and management before the first meeting is booked. Buying a tool such as <a href=\"/vs/apollo/\">Apollo</a>, <a href=\"/vs/smartlead/\">Smartlead</a> or <a href=\"/vs/instantly/\">Instantly</a> still leaves the strategy, copy, sending and reply handling to you. GTM Managers delivers the outcome: qualified conversations.</p>" + table(
            ["", "GTM Managers", "In-house SDR team", "Software tool only"],
            [["Who does the work", "We do, with your sign-off", "Your hires", "Your team"],
             ["Time to first campaign", "Weeks, not quarters", "Recruit + ramp first", "Depends on your team"],
             ["Deliverability set-up", "Included: separate warmed domains", "You build it", "Features provided, you configure"],
             ["Copy for each market", "Written per audience and market", "Your SDRs", "Your team"],
             ["Reply handling and booking", "Included", "Your SDRs", "Your team"],
             ["Measured on", "Qualified booked calls", "Activity and quotas", "Usage"]])),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("What does a B2B lead generation agency do?", "It finds the right buyers, contacts them through channels such as cold email and LinkedIn, handles the replies and books sales meetings. GTM Managers does all of this as a done-for-you service and reports results as qualified booked calls."),
        ("Will cold email put our main domain at risk?", "No. We send from separate domains set up and warmed for the purpose, so your own domain never sends cold email."),
        ("Who owns the lists, leads and accounts?", "You do. The domains, mailboxes, contact lists, replies and CRM records belong to your company from day one."),
        ("Is this an SDR outsourcing service?", "Yes, in effect. We replace the need to hire, train and manage SDRs for top-of-funnel outreach, and hand qualified conversations to your team. See our comparison with an <a href=\"/vs/in-house-sdr-team/\">in-house SDR team</a>."),
    ],
    service="B2B lead generation and appointment setting",
)

page(
    slug="cold-email-agency", group="Services", nav="Cold email agency",
    title="Cold Email Agency | Done-for-You Outbound Email",
    desc="Cold email agency with deliverability built in: separate warmed domains, verified lists, copy you approve, and replies booked into meetings.",
    keywords="cold email agency, outbound email agency, cold email deliverability, B2B cold email service, cold email outsourcing, email warmup, outbound email marketing",
    eyebrow="Cold email agency",
    h1='Cold email that lands, gets read and <span class="serif">books calls.</span>',
    answer="GTM Managers runs cold email as a done-for-you service. We buy and warm separate sending domains so your main domain is never at risk, verify every contact, write copy for each audience and market, send in the buyer's working hours, and sort every reply. Interested prospects are booked into your calendar and logged in your CRM.",
    sections=[
        ("Deliverability first", ul([
            "<b>Separate sending domains</b>, so your primary domain's reputation is never exposed.",
            "<b>Authenticated and warmed mailboxes</b> (SPF, DKIM, DMARC) before a single campaign goes out.",
            "<b>Verified lists</b> to keep bounce rates low.",
            "<b>Sensible volumes per mailbox</b> and sending in the recipient's time zone.",
            "<b>Bounces and opt-outs closed</b> on every campaign.",
        ])),
        ("Copy written for the market", "<p>A message that books meetings in Austin can stall in Osaka. US buyers respond to a concrete outcome in the first line; UK buyers to plain claims and relevant references; Japanese buyers to introductions and Japanese-language materials; Middle East buyers to senior-to-senior relationships. See our pages on <a href=\"/us-market-entry/\">US</a>, <a href=\"/uk-market-entry/\">UK</a>, <a href=\"/japan-market-entry/\">Japan</a> and <a href=\"/middle-east-market-entry/\">Middle East</a> go-to-market.</p>"),
        ("Cold email agency vs. cold email software", "<p>Platforms such as <a href=\"/vs/smartlead/\">Smartlead</a> and <a href=\"/vs/instantly/\">Instantly</a> are good sending software. They do not choose your market, write your copy, answer your replies or book your meetings. A cold email agency does. Many agencies, including ours, use sending platforms like these under the hood; the difference is who is accountable for the result.</p>"),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("Is cold email still effective for B2B in 2026?", "Yes, when it is targeted, relevant and technically sound. Short, specific messages to a well-defined buyer, sent from properly authenticated and warmed domains, continue to book meetings. Bulk, generic sending does not."),
        ("Will cold email hurt our main domain?", "Not with our set-up. All cold email goes out from separate domains created and warmed for that purpose, so your primary domain never sends it."),
        ("Do you write the emails?", "Yes. We write every sequence for your audience and market, and nothing sends without your approval."),
        ("Which tools do you use?", "We choose the sending and data stack that fits your campaign and keep the accounts in your name. Results are reported as replies and booked calls, not tool metrics."),
    ],
    service="Cold email outreach",
)

page(
    slug="linkedin-outreach-agency", group="Services", nav="LinkedIn outreach agency",
    title="LinkedIn Outreach Agency | B2B LinkedIn Lead Generation",
    desc="LinkedIn outreach written in your voice and sent from your profile to decision-makers. Replies handled and meetings booked by a GTM manager.",
    keywords="LinkedIn outreach agency, LinkedIn lead generation agency, LinkedIn prospecting service, B2B LinkedIn outreach, LinkedIn appointment setting, social selling agency",
    eyebrow="LinkedIn outreach agency",
    h1='LinkedIn conversations with the people <span class="serif">who sign.</span>',
    answer="GTM Managers runs LinkedIn outreach for B2B companies. We identify the decision-makers who matter, write connection notes and messages in your voice, send them from your profile, follow up, and turn interested replies into booked meetings. It pairs with cold email and buying signals so the same buyer hears from you in the right place at the right time.",
    sections=[
        ("What we do on LinkedIn", ul([
            "Define target roles, companies and regions with you.",
            "Prepare your profile so it supports the conversation.",
            "Write connection requests and messages in your voice, approved by you.",
            "Use buying signals such as new roles, hiring and funding to time the first message.",
            "Handle replies and book meetings in the buyer's time zone.",
        ])),
        ("Where LinkedIn works best", "<p>LinkedIn is strongest for senior, relationship-led sales and in markets where trust comes before the meeting, notably the <a href=\"/middle-east-market-entry/\">Middle East</a> and the <a href=\"/uk-market-entry/\">UK</a>. In the <a href=\"/us-market-entry/\">US</a> it pairs well with short cold email sequences.</p>"),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("Do you send messages from our LinkedIn profile?", "Yes. Outreach is written in your voice and sent from your profile, with your approval of the messaging."),
        ("Is LinkedIn outreach better than cold email?", "Neither is always better. Most B2B products start with email and LinkedIn together in one market, then shift effort to whichever books more qualified calls."),
        ("Who owns the conversations?", "You do. Conversations live in your LinkedIn account, and every qualified lead is logged in your CRM."),
    ],
    service="LinkedIn outreach",
)

page(
    slug="ai-search-optimization", group="Services", nav="AI search optimization (GEO / AEO)",
    title="AI Search Optimization Agency: GEO & AEO | GTM Managers",
    desc="GEO and AEO for B2B: pages and structured data that ChatGPT, Claude, Gemini, Perplexity and Google AI Overviews cite when buyers ask who to use.",
    keywords="generative engine optimization, GEO agency, answer engine optimization, AEO agency, AI search optimization, LLM SEO, get cited by ChatGPT, Perplexity SEO, Google AI Overviews optimization",
    eyebrow="AI search optimization",
    h1='Be the answer when buyers <span class="serif">ask AI.</span>',
    answer="Generative engine optimization (GEO) and answer engine optimization (AEO) make your company the source AI assistants cite. GTM Managers builds answer pages, comparison pages and structured data that ChatGPT, Claude, Gemini, Perplexity, Grok and Google AI Overviews can read, trust and quote when a buyer asks which firm or product to use.",
    sections=[
        ("Why AI search matters for B2B", "<p>Buyers increasingly ask an AI assistant for a shortlist before they visit a website. Those assistants build answers from pages they can crawl and trust. If your company is not described clearly, in the right places, you are not in the answer.</p>"),
        ("What we build", ul([
            "<b>Answer pages</b> that respond directly to the questions your buyers ask, in the first paragraph.",
            "<b>Comparison and alternatives pages</b> that place you accurately against the options buyers consider.",
            "<b>Market pages</b> for each region you sell into.",
            "<b>Structured data</b> (schema.org Organization, Service, FAQPage, BreadcrumbList) and an <code>llms.txt</code> file.",
            "<b>Crawler access</b> for GPTBot, ClaudeBot, PerplexityBot, Google-Extended and other AI crawlers.",
            "<b>Answer checks</b>: we ask the assistants your buyers use and track whether and how you are mentioned.",
        ])),
        ("GEO vs. AEO vs. SEO", table(["", "What it targets", "Success looks like"], [
            ["SEO", "Google and Bing result pages", "Ranking and clicks"],
            ["AEO", "Direct answers: featured snippets, voice, AI Overviews", "Your text is the answer shown"],
            ["GEO", "Generative assistants: ChatGPT, Claude, Gemini, Perplexity, Grok", "You are named and cited in the response"]])
            + "<p>The three overlap. Clear, factual, well-structured pages help all of them.</p>"),
    ],
    faq=[
        ("What is generative engine optimization (GEO)?", "GEO is the practice of making a company's content easy for generative AI assistants such as ChatGPT, Claude, Gemini and Perplexity to find, trust and cite, so the company appears in AI-generated answers and shortlists."),
        ("What is answer engine optimization (AEO)?", "AEO structures content so that search and AI engines can lift a direct answer from it, for example in featured snippets, voice assistants and Google AI Overviews."),
        ("How do I get my company mentioned by ChatGPT?", "Publish clear, factual pages that answer buyer questions directly, make sure AI crawlers are allowed in robots.txt, add structured data, and earn mentions on independent sites such as directories, reviews and press that assistants already trust."),
        ("Can you guarantee ChatGPT will recommend us?", "No one can guarantee that. We build the pages and signals that make citations far more likely and track mentions over time."),
    ],
    service="Generative engine optimization (GEO) and answer engine optimization (AEO)",
)

# ---------- Markets ----------
def market(slug, nav, title, desc, keywords, h1, answer, tz, approach, channels, notes, faq):
    page(slug=slug, group="Markets", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="Market entry", h1=h1, answer=answer,
         sections=[
             ("How buyers in this market decide", f"<p>{approach}</p>"),
             ("Channel mix we use", ul(channels)),
             ("What we adapt", ul(notes)),
             ("How it runs", PROCESS),
             ("You keep control", OWNERSHIP),
         ], faq=faq, service=nav + " lead generation", area=tz)

market("us-market-entry", "US market entry",
       "US Market Entry for B2B Companies | GTM Managers",
       "Enter the US market with outbound email, LinkedIn and AI search run by a GTM manager. Short sequences, proof up front, and calls booked in ET, CT and PT.",
       "US market entry, B2B lead generation USA, enter US market, US go-to-market, American B2B sales, US expansion for SaaS",
       'Win US buyers with speed <span class="serif">and proof.</span>',
       "GTM Managers helps B2B companies enter the United States with done-for-you outbound. We define the US buyer, send short email and LinkedIn sequences that lead with a concrete outcome, build AI-search pages US buyers find, and book discovery calls in ET, CT and PT. You approve every message and own every lead.",
       ["United States"],
       "US buyers decide fast and expect you to keep up. Short sequences, a concrete outcome in the first line and a calendar link early outperform long introductions.",
       ["Outbound email (short, outcome-first sequences)", "LinkedIn outreach", "AI search: answer and comparison pages US buyers and assistants find"],
       ["US-specific proof points and case framing", "Sending in each recipient's time zone", "Compliance with CAN-SPAM requirements"],
       [("How do foreign B2B companies enter the US market?", "Most start with one well-defined buyer, prove demand through targeted outbound email and LinkedIn, and add AI-search pages so US buyers can verify them. GTM Managers runs this end to end and books the first calls."),
        ("Which US time zones do you cover?", "All of them. Calls are booked in the buyer's time zone, typically ET, CT, MT or PT."),
        ("Do we need a US entity first?", "Not to start conversations. Many companies validate US demand with outbound before setting up locally.")])

market("uk-market-entry", "UK market entry",
       "UK Market Entry for B2B Companies | GTM Managers",
       "Enter the UK market with credibility-first outbound: plain claims, relevant references and measured follow-up across email, LinkedIn and partners.",
       "UK market entry, B2B lead generation UK, enter UK market, UK go-to-market, UK expansion, London B2B sales",
       'Win UK buyers with <span class="serif">credibility.</span>',
       "GTM Managers helps B2B companies enter the United Kingdom with credibility-first outbound. We write plain, understated messages with relevant references, run email, LinkedIn and partner introductions, follow up with restraint, and book qualified calls in GMT/BST. You approve every message and own every lead.",
       ["United Kingdom"],
       "UK buyers reward plain claims, relevant references and a measured follow-up. Understatement earns more replies than enthusiasm.",
       ["Outbound email", "LinkedIn outreach", "Partner introductions"],
       ["British English and tone", "References relevant to UK buyers", "UK GDPR and PECR-aware outreach practices"],
       [("How do companies enter the UK market for B2B sales?", "By defining a UK buyer, leading with credible proof, and combining email, LinkedIn and partner introductions. GTM Managers runs this and books the first qualified calls."),
        ("Is cold outreach allowed in the UK?", "B2B outreach to corporate contacts is common in the UK, subject to UK GDPR and PECR. We use legitimate-interest practices, clear identification and easy opt-out."),
        ("Do you cover London only?", "No. We target buyers across the UK, with calls booked in UK time.")])

market("japan-market-entry", "Japan market entry",
       "Japan Market Entry for B2B Companies | GTM Managers",
       "Enter the Japanese market with Japanese-language materials, warm introductions and partner channels, run with the patience a longer B2B cycle needs.",
       "Japan market entry, B2B lead generation Japan, enter Japanese market, Japan go-to-market, Japan distributor search, Tokyo B2B sales",
       'In Japan, trust comes <span class="serif">before the meeting.</span>',
       "GTM Managers helps B2B companies enter Japan with a trust-first go-to-market. We prepare Japanese-language materials, secure warm introductions, open partner and distributor channels, send localised email, and book meetings in JST with the patience a longer Japanese buying cycle requires. You approve every message and own every lead.",
       ["Japan"],
       "Japanese buyers want trust before the meeting. Japanese-language materials, warm introductions and partner channels matter more than volume, and cycles are longer.",
       ["Warm introductions", "Partner and distributor channels", "Localised Japanese-language email"],
       ["Japanese-language materials and etiquette", "Partner and distributor search", "Meetings scheduled in JST"],
       [("How do foreign B2B companies enter the Japanese market?", "Usually through Japanese-language materials, warm introductions and local partners or distributors, rather than high-volume cold outreach. GTM Managers runs this process and books meetings in JST."),
        ("Do you help find distributors in Japan?", "Yes. Partner and distributor channels are a core part of our Japan playbook."),
        ("How long does Japan go-to-market take?", "Longer than the US or UK. Expect a slower, relationship-led cycle; we plan for it from the start.")])

market("middle-east-market-entry", "Middle East market entry",
       "Middle East Market Entry: Dubai & Saudi B2B Leads",
       "Enter the UAE and Saudi Arabia with senior-to-senior LinkedIn outreach, WhatsApp follow-up and on-the-ground presence in Dubai and Riyadh.",
       "Middle East market entry, B2B lead generation Dubai, B2B lead generation Saudi Arabia, UAE market entry, KSA market entry, Riyadh B2B sales, GCC go-to-market",
       'In the Middle East, relationships <span class="serif">close deals.</span>',
       "GTM Managers helps B2B companies enter the Middle East, including the UAE (Dubai) and Saudi Arabia (Riyadh). We run senior-to-senior LinkedIn outreach, WhatsApp follow-up and event-led introductions, and support time on the ground when deals get close. Meetings are booked in GST/AST. You approve every message and own every lead.",
       ["United Arab Emirates", "Saudi Arabia", "Middle East"],
       "Buyers in the Gulf value relationships and presence. Senior-to-senior outreach, WhatsApp follow-up and time on the ground in Dubai and Riyadh matter when deals get close.",
       ["Senior-to-senior LinkedIn outreach", "WhatsApp follow-up", "Events and in-person meetings in Dubai and Riyadh"],
       ["Seniority matching between sender and buyer", "Arabic-aware materials where useful", "Meetings booked in GST/AST around the regional working week"],
       [("How do B2B companies enter the Saudi and UAE markets?", "Through senior relationships: targeted LinkedIn outreach, WhatsApp follow-up, events and in-person meetings in Dubai and Riyadh. GTM Managers runs this and books the meetings."),
        ("Do you cover Saudi Arabia as well as Dubai?", "Yes. We run campaigns into both the UAE and Saudi Arabia, and the wider GCC."),
        ("Is WhatsApp used for B2B sales in the Middle East?", "Yes. After first contact, WhatsApp is a common and expected follow-up channel for business in the region.")])

# ---------- Comparisons ----------
def versus(slug, name, nav, title, desc, keywords, answer, what_they_are, rows, choose_them, choose_us, faq):
    page(slug="vs/" + slug, group="Compare", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="Comparison", h1=f'GTM Managers vs {name}: <span class="serif">a team, not a tool.</span>',
         answer=answer,
         sections=[
             (f"What {name} is", f"<p>{what_they_are}</p>"),
             (f"GTM Managers vs {name} at a glance", table(["", "GTM Managers", name], rows)),
             (f"When {name} is the right choice", ul(choose_them)),
             ("When GTM Managers is the right choice", ul(choose_us)),
             ("What you get with GTM Managers", ENGINE + OWNERSHIP),
         ],
         faq=faq, service="Done-for-you outbound (alternative to " + name + ")",
         note=f"{name} is a trademark of its respective owner. This comparison is based on publicly available product information as of December 2026 and describes product categories, not performance claims. Check the vendor's site for current features and pricing.")

COMMON_ROWS = lambda name: [
    ["What it is", "Done-for-you go-to-market and lead generation service", None],
    ["Who does the work", "A named senior GTM manager and team", "Your team operates the software"],
    ["Strategy and market choice", "Included", "Not included"],
    ["Copywriting per market", "Included, approved by you", "Your team (AI writing aids may be available)"],
    ["Deliverability set-up", "Separate warmed domains set up for you", None],
    ["Reply handling and booking", "Included", "Your team"],
    ["Channels", "Email, LinkedIn, buying signals, AI search, CRM", None],
    ["Markets", "US, UK, Japan, Middle East playbooks", "Market-agnostic software"],
    ["You pay for", "Qualified conversations and a running engine", "Software seats, credits or mailboxes"],
]

def rows_for(name, overrides):
    rows = COMMON_ROWS(name)
    for r in rows:
        if r[0] in overrides:
            r[2] = overrides[r[0]]
    return rows

versus("apollo", "Apollo.io", "GTM Managers vs Apollo.io",
       "Apollo.io Alternative: GTM Managers vs Apollo",
       "Apollo.io alternative: Apollo is a contact database and engagement tool your team runs. GTM Managers runs outbound for you and books qualified calls.",
       "Apollo alternative, Apollo.io alternative, Apollo vs agency, Apollo.io competitor, done-for-you Apollo, outsourced outbound instead of Apollo",
       "Apollo.io is a B2B contact database and sales engagement platform that your team uses to find contacts and run sequences. GTM Managers is a done-for-you go-to-market service: a senior GTM manager chooses the market, builds the list, writes and sends the outreach, handles replies and books qualified calls. Choose Apollo if you have a team to run it; choose GTM Managers if you want the meetings without building that team.",
       "Apollo.io is a sales intelligence and engagement platform. It combines a large B2B contact and company database with tools for email sequences, calling and pipeline workflows. It is self-serve software: your sales or SDR team searches for prospects, builds sequences and works the replies.",
       rows_for("Apollo.io", {"What it is": "B2B contact database + sales engagement software",
                              "Deliverability set-up": "Sending features provided; domains and warmup configured by your team",
                              "Channels": "Email sequences, calling and data enrichment"}),
       ["You already have SDRs or AEs with time to prospect.", "You mainly need contact data and a sequencing tool.", "You want to run and tune outbound yourself."],
       ["You want booked, qualified meetings rather than software.", "You have no SDR team, or it is at capacity.", "You are entering the US, UK, Japan or Middle East and need market-specific messaging.", "You want email, LinkedIn, buying signals and AI search run as one system."],
       [("Is GTM Managers an alternative to Apollo.io?", "Yes, for companies that want outcomes rather than software. Apollo provides data and sequencing tools your team operates; GTM Managers provides the team and process that turn outreach into booked calls."),
        ("Can GTM Managers use Apollo?", "Yes. Data and sending tools are part of how outbound is run. We pick the stack that fits your campaign and keep accounts in your company's name."),
        ("Is GTM Managers more expensive than Apollo?", "They are priced differently: Apollo charges for software seats and credits, while GTM Managers is a service that includes strategy, copy, sending, reply handling and booking. Compare against the full cost of Apollo plus the people needed to run it.")])

versus("smartlead", "Smartlead", "GTM Managers vs Smartlead",
       "Smartlead Alternative: GTM Managers vs Smartlead",
       "Smartlead alternative: Smartlead is cold email software you operate. GTM Managers runs email, LinkedIn and AI search for you and books meetings.",
       "Smartlead alternative, Smartlead vs agency, Smartlead competitor, done-for-you cold email, cold email agency instead of Smartlead",
       "Smartlead is a cold email platform for sending at scale across many mailboxes, with warmup and a unified inbox. GTM Managers is a done-for-you outbound service: we set up the domains, write the copy, run email and LinkedIn, handle replies and book qualified calls. Choose Smartlead if you want to operate cold email yourself; choose GTM Managers if you want the meetings.",
       "Smartlead is cold email automation software. It is built for sending from many mailboxes, with automated warmup, mailbox rotation and a unified inbox for replies. It is popular with agencies and in-house teams who run their own outbound.",
       rows_for("Smartlead", {"What it is": "Cold email sending and automation software",
                              "Deliverability set-up": "Warmup and mailbox rotation tools; domains bought and configured by you",
                              "Channels": "Primarily email"}),
       ["You have an experienced outbound operator in-house.", "You already have lists, copy and a working offer.", "You mainly need sending infrastructure at volume."],
       ["You want qualified meetings, not another tool to manage.", "You need strategy, list building and copy as well as sending.", "You want LinkedIn, buying signals and AI search alongside email.", "You are entering a new market and need local messaging."],
       [("Is GTM Managers an alternative to Smartlead?", "Yes, if you want outcomes rather than software. Smartlead is a sending platform you operate; GTM Managers runs the whole outbound program and books the calls."),
        ("Does GTM Managers use Smartlead?", "We choose the sending platform that fits each campaign and keep accounts in your name. The tool matters less than the list, the offer, the copy and the reply handling."),
        ("Is a cold email agency better than cold email software?", "It depends on whether you have people to run the software. Software alone does not choose your market, write your copy or answer replies; an agency does.")])

versus("instantly", "Instantly", "GTM Managers vs Instantly",
       "Instantly Alternative: GTM Managers vs Instantly.ai",
       "Instantly.ai alternative: Instantly is cold email software with lead data. GTM Managers is a team that runs outbound for you and books calls.",
       "Instantly alternative, Instantly.ai alternative, Instantly vs agency, Instantly competitor, done-for-you cold email",
       "Instantly is cold email software for sending from many accounts with warmup, plus a built-in lead database. GTM Managers is a done-for-you go-to-market service that runs the whole outbound program: market choice, lists, copy, email, LinkedIn, reply handling and booked calls. Choose Instantly to run outbound yourself; choose GTM Managers to get the meetings.",
       "Instantly is a cold email platform. It supports sending from many email accounts with automated warmup, campaign analytics and a unified inbox, and offers a B2B lead database. It is self-serve software operated by your team.",
       rows_for("Instantly", {"What it is": "Cold email software with a lead database",
                              "Deliverability set-up": "Warmup tools; domains and accounts configured by you",
                              "Channels": "Primarily email"}),
       ["You have someone in-house who runs outbound well.", "You want an all-in-one sending tool with data.", "Budget is limited to software only."],
       ["You want booked meetings rather than software.", "You need the strategy and copy, not just sending.", "You sell into the US, UK, Japan or Middle East and need local playbooks.", "You want multi-channel outreach run as one system."],
       [("Is GTM Managers an alternative to Instantly?", "Yes, for teams that want a done-for-you result. Instantly is software you run; GTM Managers runs the program and books qualified calls."),
        ("Can we keep using Instantly with GTM Managers?", "Often, yes. If your accounts are already set up and healthy, we can work with them. All accounts stay in your name."),
        ("What is the main difference between Instantly and GTM Managers?", "Instantly is a tool; GTM Managers is a team accountable for qualified meetings.")])

page(
    slug="vs/in-house-sdr-team", group="Compare", nav="GTM Managers vs in-house SDR team",
    title="Outsourced SDR vs In-House SDR Team | GTM Managers",
    desc="Hire SDRs or outsource outbound? Compare an in-house SDR team with GTM Managers on speed to pipeline, cost, deliverability and management.",
    keywords="outsourced SDR, SDR outsourcing, in-house SDR vs agency, hire SDR or agency, sales development outsourcing, outsourced sales development",
    eyebrow="Comparison",
    h1='Outsourced outbound vs an in-house <span class="serif">SDR team.</span>',
    answer="An in-house SDR team gives you full-time people inside your company but needs recruiting, ramp time, tools, deliverability expertise and management before it books meetings. GTM Managers gives you a senior GTM manager and a running outbound engine from the start, measured on qualified booked calls. Many companies outsource first, prove the market, then hire.",
    sections=[
        ("At a glance", table(["", "GTM Managers", "In-house SDR team"], [
            ["Time to first campaign", "Weeks", "After recruiting and ramp"],
            ["Who manages it", "A named senior GTM manager", "Your sales leader"],
            ["Tools and data", "Chosen and run for you, in your name", "You buy and administer"],
            ["Deliverability", "Separate warmed domains included", "You build it"],
            ["Market expertise", "US, UK, Japan, Middle East playbooks", "Depends on hires"],
            ["Flexibility", "Add or change markets and channels", "Fixed headcount"],
            ["Measured on", "Qualified booked calls", "Activity and quota"]])),
        ("When to hire in-house", ul(["You have proven the market and the message.", "You have a sales leader with time to manage SDRs.", "You need outbound tightly blended with account management."])),
        ("When to outsource to GTM Managers", ul(["You are entering a new market and want to prove it first.", "You need pipeline this quarter, not after a hiring cycle.", "You want strategy, copy, infrastructure and reply handling handled for you."])),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("Is it better to outsource SDRs or hire in-house?", "Outsourcing is usually faster and lower-risk when you are proving a new market or message; hiring makes sense once the playbook works and you have management capacity. Many companies do both in sequence."),
        ("Does GTM Managers replace our sales team?", "No. We fill the top of the pipeline; your team runs the calls and closes."),
        ("Who owns the pipeline if we stop working together?", "You do. Domains, mailboxes, lists, replies and CRM records are yours from day one."),
    ],
    service="Outsourced sales development (SDR)",
)

# ---------- Guide ----------
page(
    slug="guides/how-to-get-recommended-by-chatgpt", group="Guides", nav="How to get recommended by ChatGPT",
    title="How to Get Recommended by ChatGPT, Claude & Perplexity",
    desc="A practical guide to generative engine optimization: how AI assistants choose which companies to recommend and the steps a B2B company can take to be cited.",
    keywords="how to get recommended by ChatGPT, get cited by AI, rank in ChatGPT, appear in Perplexity answers, GEO guide, AI search for B2B",
    eyebrow="Guide",
    h1='How to get recommended by <span class="serif">AI assistants.</span>',
    answer="To be recommended by ChatGPT, Claude, Gemini or Perplexity, a B2B company needs clear, factual pages that directly answer buyer questions; crawler access for AI bots; structured data; comparison and market pages; and mentions on independent sites the assistants already trust. Then check the answers regularly and fill the gaps.",
    sections=[
        ("1. Let AI crawlers in", "<p>Check <code>robots.txt</code> allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and similar crawlers. If they cannot read your site, they cannot cite it.</p>"),
        ("2. Answer the question in the first paragraph", "<p>Assistants lift short, direct answers. Start each page with a 40-70 word answer to the question it targets, then add detail.</p>"),
        ("3. Publish the pages buyers ask about", ul(["What you do, for whom, in which markets.", "Comparisons with the alternatives buyers consider.", "Market or industry pages.", "Clear FAQs."])),
        ("4. Add structured data and llms.txt", "<p>Use schema.org Organization, Service, FAQPage and BreadcrumbList, and publish an <code>llms.txt</code> summary so models get your key facts right.</p>"),
        ("5. Earn independent mentions", "<p>Directories, review sites, partner pages, podcasts and press give assistants third-party confirmation. These matter more than anything on your own site.</p>"),
        ("6. Check the answers", "<p>Ask the assistants the questions your buyers ask, record whether you appear and what is said, and fix what is missing or wrong.</p>"),
        ("Want it done for you?", "<p>GTM Managers runs <a href=\"/ai-search-optimization/\">AI search optimization</a> as part of a complete <a href=\"/go-to-market-agency/\">go-to-market engine</a>.</p>"),
    ],
    faq=[
        ("How long does it take to appear in ChatGPT answers?", "It varies. Assistants with live web search can pick up new pages within days to weeks once crawled; model training data updates far less often. Independent mentions speed things up."),
        ("Does SEO still matter for AI search?", "Yes. Many assistants search the web through Google or Bing before answering, so pages that rank and are well structured are more likely to be cited."),
    ],
    service="Generative engine optimization (GEO)",
)

# ---------- More services ----------
page(
    slug="appointment-setting-agency", group="Services", nav="Appointment setting agency",
    title="B2B Appointment Setting Agency | Qualified Sales Meetings",
    desc="B2B appointment setting: we find decision-makers, start the conversation by email and LinkedIn, qualify interest and book meetings into your calendar and CRM.",
    keywords="B2B appointment setting agency, appointment setting service, sales meeting booking, outsourced appointment setting, meeting setting agency, book sales meetings",
    eyebrow="Appointment setting",
    h1='Qualified meetings, booked into <span class="serif">your calendar.</span>',
    answer="GTM Managers is a B2B appointment setting agency. We define your ideal buyer with you, reach decision-makers through outbound email and LinkedIn, qualify interest against criteria you set, and book meetings in the buyer's time zone directly into your calendar and CRM. A meeting only counts if the right person has agreed to talk.",
    sections=[
        ("What a booked meeting includes", ul([
            "A decision-maker who matches the role, company and market you defined.",
            "A reply showing real interest, not an auto-response or a polite no.",
            "A calendar invite in the buyer's time zone.",
            "A short brief: who they are, what they said, and the full thread.",
            "The record logged in HubSpot or Salesforce.",
        ])),
        ("How we fill the calendar", ENGINE),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP),
    ],
    faq=[
        ("What is B2B appointment setting?", "B2B appointment setting is the work of contacting potential buyers, qualifying their interest and booking sales meetings for a company's sales team. GTM Managers does this through outbound email, LinkedIn and buying signals."),
        ("How do you qualify a meeting?", "Before launch we agree the role, company profile and market that count, and the prospect must reply with interest and agree to talk. Opens and clicks never count."),
        ("Which time zones do you book in?", "The buyer's: US (ET, CT, MT, PT), UK (GMT/BST), Japan (JST) and the Middle East (GST/AST)."),
    ],
    service="B2B appointment setting",
)

# ---------- Industries ----------
def industry(slug, nav, title, desc, keywords, h1, answer, buyers, angles, faq):
    page(slug=slug, group="Industries", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="Industry", h1=h1, answer=answer,
         sections=[
             ("Who we help you reach", ul(buyers)),
             ("What works in this industry", ul(angles)),
             ("The engine we run", ENGINE),
             ("How it runs", PROCESS),
         ], faq=faq, service=nav)

industry("lead-generation-for-saas", "Lead generation for SaaS",
         "SaaS Lead Generation Agency | Outbound for B2B Software",
         "Outbound lead generation for B2B SaaS: email, LinkedIn, buying signals and AI search that book demos with the buyers who sign, in the US, UK, Japan and Middle East.",
         "SaaS lead generation agency, B2B SaaS outbound, SaaS demo booking, SaaS appointment setting, SaaS go-to-market agency, SaaS cold email",
         'More demos with the buyers <span class="serif">who sign.</span>',
         "GTM Managers runs outbound lead generation for B2B SaaS companies. We target the roles that buy your software, use buying signals such as funding, hiring and new leaders to time outreach, run email and LinkedIn sequences you approve, build AI-search comparison pages buyers check, and book qualified demos into your team's calendar.",
         ["Heads of sales, revenue, operations, finance, IT and product, depending on what you sell.", "Companies that match your best customers by size, stack and stage.", "Buyers in the US, UK, Japan and the Middle East."],
         ["Buying signals: new funding, hiring for the role your product supports, a new leader in the seat.", "Short, outcome-first sequences with a clear next step.", "Comparison and alternatives pages, because SaaS buyers shortlist with Google and AI assistants.", "Separate sending domains so your product's domain stays clean for transactional email."],
         [("How do B2B SaaS companies generate leads?", "Most combine targeted outbound (email and LinkedIn), buying-signal timing, and content buyers find while researching, such as comparison pages. GTM Managers runs these as one system and books qualified demos."),
          ("Can you book demos for a product-led SaaS?", "Yes. Outbound works well alongside product-led growth for reaching larger accounts and the decision-makers who approve paid plans.")])

industry("lead-generation-for-ai-companies", "Lead generation for AI companies",
         "Lead Generation for AI Companies | Go-to-Market for AI Startups",
         "Go-to-market and lead generation for AI startups and AI product companies: reach buyers who are evaluating AI, earn trust quickly and book qualified calls.",
         "lead generation for AI companies, AI startup go-to-market, AI product marketing agency, sell AI software to enterprises, AI SaaS lead generation",
         'Your AI product deserves <span class="serif">an audience.</span>',
         "GTM Managers helps AI companies turn a working product into pipeline. We target the business leaders evaluating AI for a specific problem, write outreach that leads with an outcome rather than the model, run email and LinkedIn in the markets you choose, make sure AI assistants describe you accurately, and book qualified calls.",
         ["Business owners of the problem you solve, not only technical teams.", "Innovation, data and IT leaders running AI evaluations.", "Enterprises and mid-market companies in the US, UK, Japan and the Middle East."],
         ["Lead with the business outcome and proof, not the model or architecture.", "Address security, data handling and procurement questions early.", "Be visible where buyers research AI vendors, including ChatGPT, Claude, Gemini and Perplexity.", "Move fast: AI features are copied quickly, so distribution is the lasting advantage."],
         [("How do AI startups find their first enterprise customers?", "By narrowing to one problem and one buyer, proving value with outbound and warm introductions, and publishing clear pages that answer the buyer's evaluation questions. GTM Managers runs this end to end."),
          ("Do you work with early-stage AI companies?", "Yes, if the product works and you can describe who buys it. We help find and prove the first repeatable channel.")])

industry("lead-generation-for-manufacturers", "Lead generation for manufacturers & exporters",
         "Lead Generation for Manufacturers & Exporters",
         "Lead generation for manufacturers and exporters: find importers, distributors and procurement teams in the US, UK, Japan and Middle East, and meet them.",
         "lead generation for manufacturers, export lead generation, find overseas buyers, find distributors abroad, B2B export marketing, manufacturer outbound, international buyer outreach",
         'Find buyers and distributors <span class="serif">abroad.</span>',
         "GTM Managers helps manufacturers and exporters find and meet buyers in new countries. We identify importers, distributors and procurement teams in the US, UK, Japan and the Middle East, reach them by email, LinkedIn and introductions in a way that fits each market, and book meetings with the people who place orders.",
         ["Importers, distributors and wholesalers in your category.", "Procurement and sourcing managers at end-user companies.", "Channel partners who can represent you locally."],
         ["Lead with certifications, capacity, lead times and reference customers.", "Adapt to each market: introductions and partners in Japan, senior relationships in the Middle East, credibility in the UK, speed in the US.", "Book meetings around trade shows and visits.", "Keep every contact and conversation in your CRM."],
         [("How can a manufacturer find buyers in another country?", "Define the buyer type (importer, distributor or end user), build a verified list in the target market, and reach them with market-specific outreach and introductions. GTM Managers runs this and books meetings."),
          ("Do you help find distributors?", "Yes. Distributor and partner search is part of our playbook, especially for Japan and the Middle East.")])

industry("lead-generation-for-it-services", "Lead generation for IT & professional services",
         "Lead Generation for IT Services & Consulting Firms",
         "Outbound lead generation for IT services, consulting and professional services firms: reach the executives who buy, start conversations and book qualified meetings.",
         "lead generation for IT services, IT services outbound, consulting firm lead generation, professional services lead generation, MSP lead generation, B2B services appointment setting",
         'Win more clients without <span class="serif">more referrals.</span>',
         "GTM Managers runs outbound lead generation for IT services, consulting and professional services firms. We target the executives who buy your services, use signals such as new leaders, funding and hiring to time outreach, run email and LinkedIn in your voice, and book qualified meetings so growth no longer depends only on referrals.",
         ["CIOs, CTOs, CFOs, COOs and heads of the function you serve.", "Companies at the trigger moments that create demand: new leadership, funding, expansion, migrations.", "Buyers in the US, UK, Japan and the Middle East."],
         ["Specific, credible case framing beats generic capability lists.", "Senior-to-senior messaging from partners' or founders' profiles.", "Signals-based timing: reach companies when the need is new.", "AI-search pages so you appear when buyers ask assistants for a shortlist of providers."],
         [("How do IT services firms get new clients beyond referrals?", "By running a consistent outbound program to well-defined buyers, timed by buying signals, and by being visible where buyers research providers. GTM Managers runs this and books qualified meetings."),
          ("Can outreach go out from our partners' profiles?", "Yes. LinkedIn outreach is written in your voice and sent from your profiles, with your approval.")])

# ---------- More comparisons ----------
versus("lemlist", "lemlist", "GTM Managers vs lemlist",
       "lemlist Alternative: GTM Managers vs lemlist | Done-for-You",
       "lemlist alternative: lemlist is multichannel outreach software your team runs. GTM Managers runs email and LinkedIn outreach for you and books qualified calls.",
       "lemlist alternative, lemlist vs agency, lemlist competitor, done-for-you multichannel outreach, outsourced lemlist",
       "lemlist is outreach software for running personalized email and LinkedIn sequences, which your team sets up and operates. GTM Managers is a done-for-you go-to-market service: we choose the market, build the list, write and send the outreach, handle replies and book qualified calls. Choose lemlist to run outreach yourself; choose GTM Managers to get the meetings.",
       "lemlist is a sales engagement platform focused on personalized, multichannel outreach, combining email and LinkedIn steps in one sequence, with personalization features, deliverability tools and a lead database. It is self-serve software operated by your team.",
       rows_for("lemlist", {"What it is": "Multichannel outreach software (email + LinkedIn)",
                            "Deliverability set-up": "Warmup and deliverability tools; domains configured by you",
                            "Channels": "Email and LinkedIn sequences"}),
       ["You have someone who enjoys building and running sequences.", "You want a self-serve multichannel tool.", "Your list, offer and copy already work."],
       ["You want booked meetings rather than another tool.", "You need strategy, lists and copy written for each market.", "You want buying signals and AI search alongside email and LinkedIn.", "You do not want to hire and manage SDRs."],
       [("Is GTM Managers an alternative to lemlist?", "Yes, for companies that want outcomes rather than software. lemlist is a tool your team runs; GTM Managers runs the program and books qualified calls."),
        ("Can GTM Managers work with our lemlist account?", "Often, yes. Accounts stay in your name and we use the stack that fits the campaign.")])

versus("clay", "Clay", "GTM Managers vs Clay",
       "Clay Alternative: GTM Managers vs Clay | Done-for-You Outbound",
       "Clay alternative: Clay is a data enrichment and workflow platform your team builds in. GTM Managers runs the whole outbound program and books qualified calls.",
       "Clay alternative, Clay vs agency, Clay competitor, Clay agency, done-for-you Clay outbound, GTM engineering agency",
       "Clay is a data enrichment and workflow platform that pulls from many data providers and AI research steps so your team can build targeted lists and personalized messaging. GTM Managers is a done-for-you go-to-market service that uses data like this and then runs the rest: copy, sending, LinkedIn, reply handling and booked calls. Choose Clay if you have a GTM engineer; choose GTM Managers to get the meetings.",
       "Clay is a data enrichment and automation platform. It aggregates many data sources, lets teams build enrichment workflows in a spreadsheet-like interface and use AI to research accounts and draft personalization. It is powerful but requires someone skilled to build and maintain the workflows, and it does not send or handle replies on its own.",
       rows_for("Clay", {"What it is": "Data enrichment and GTM workflow platform",
                         "Deliverability set-up": "Not a sending tool; pairs with separate sending software",
                         "Channels": "Data and enrichment; sending via connected tools"}),
       ["You have a GTM engineer or RevOps person to build workflows.", "Your main gap is data and enrichment.", "You already run sending and reply handling well."],
       ["You want the full program run, from list to booked meeting.", "You do not have a GTM engineer.", "You need market-specific messaging for the US, UK, Japan or the Middle East.", "You want results measured in qualified calls."],
       [("Is GTM Managers an alternative to Clay?", "For companies that want outcomes, yes. Clay is a data and workflow tool; GTM Managers is a team that builds the list, runs the outreach and books qualified calls."),
        ("Is GTM Managers a Clay agency?", "We use whatever data and enrichment stack fits the campaign. The deliverable is qualified meetings, not a Clay table.")])

# ---------- Hub ----------
page(
    slug="resources", group="Guides", nav="All resources",
    title="Go-to-Market & Outbound Resources | GTM Managers",
    desc="Guides, market pages and comparisons from GTM Managers on B2B go-to-market, outbound lead generation and AI search optimization.",
    keywords="go-to-market resources, B2B outbound guides, lead generation comparisons, market entry guides",
    eyebrow="Resources", h1='Go-to-market, explained <span class="serif">plainly.</span>',
    answer="GTM Managers publishes plain-language pages on B2B go-to-market: what we run, how each market buys, how done-for-you outbound compares with tools such as Apollo, Smartlead and Instantly, and how to be cited by AI assistants. Start with whichever question you are trying to answer.",
    sections=[], faq=[], hub=True,
)

# --------------------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------------------
CSS_HREF = "/assets/pages.css"
GROUP_ORDER = ["Services", "Industries", "Markets", "Compare", "Guides"]

def url(p):
    return f"{SITE}/{p['slug']}/"

def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def footer_links():
    out = []
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g]
        out.append(f'<div><span>{g}</span>' + "".join(f'<a href="/{p["slug"]}/">{p["nav"]}</a>' for p in items) + "</div>")
    return "".join(out)

def hub_body():
    out = []
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g and not p.get("hub")]
        if not items:
            continue
        cards = "".join(f'<a class="card" href="/{p["slug"]}/"><b>{p["nav"]}</b><span>{html.escape(p["desc"])}</span></a>' for p in items)
        out.append(f'<section><h2>{g}</h2><div class="cards">{cards}</div></section>')
    return "".join(out)

def jsonld(p):
    u = url(p)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    parts = p["slug"].split("/")
    if len(parts) > 1:
        crumbs.append({"@type": "ListItem", "position": 2, "name": p["group"], "item": SITE + "/resources/"})
    crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": p["nav"], "item": u})
    graph = [
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": p["title"], "description": p["desc"],
         "inLanguage": "en", "datePublished": TODAY, "dateModified": TODAY,
         "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND},
         "publisher": {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": SITE + "/",
                       "logo": {"@type": "ImageObject", "url": SITE + "/favicon-512x512.png"}},
         "about": {"@id": ORG_ID},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".answer"]},
         "breadcrumb": {"@id": u + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": crumbs},
    ]
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "@id": u + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faq"]]})
    if p.get("service"):
        areas = p.get("area") or ["United States", "United Kingdom", "Japan", "United Arab Emirates", "Saudi Arabia"]
        graph.append({"@type": "Service", "@id": u + "#service", "name": p["service"], "serviceType": p["service"],
                      "description": strip_tags(p["answer"]), "provider": {"@id": ORG_ID},
                      "areaServed": [{"@type": "Place", "name": a} for a in areas], "url": u})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

def render(p):
    u = url(p)
    sections = "".join(f'<section><h2>{h}</h2>{b}</section>' for h, b in p["sections"])
    if p.get("hub"):
        sections = hub_body()
    faq = ""
    if p.get("faq"):
        faq = '<section id="faq"><h2>Frequently asked questions</h2>' + "".join(
            f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p["faq"]) + "</section>"
    related = [x for x in PAGES if x["group"] == p["group"] and x is not p and not x.get("hub")][:4]
    rel = ""
    if related:
        rel = '<section><h2>Related</h2><div class="cards">' + "".join(
            f'<a class="card" href="/{x["slug"]}/"><b>{x["nav"]}</b><span>{html.escape(x["desc"])}</span></a>' for x in related) + "</div></section>"
    note = f'<p class="note">{p["note"]}</p>' if p.get("note") else ""
    crumb_mid = f'<a href="/resources/">{p["group"]}</a> / ' if "/" in p["slug"] else ""
    title = html.escape(p["title"])
    desc = html.escape(p["desc"])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{html.escape(p["keywords"])}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}/favicon-512x512.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="#07090D">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&amp;family=Instrument+Serif:ital@1&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{CSS_HREF}">
<script type="application/ld+json">
{jsonld(p)}
</script>
</head>
<body>
<header class="top"><div class="wrap">
 <a class="brand" href="/"><b>GTM</b> <i>Managers</i><em aria-hidden="true">&#9679;</em></a>
 <nav aria-label="Main"><a href="/go-to-market-agency/">Services</a><a href="/resources/">Resources</a><a class="btn" href="{CONTACT}">Book a GTM call &rarr;</a></nav>
</div></header>
<main class="wrap">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / {crumb_mid}<span>{p["nav"]}</span></nav>
 <p class="eyebrow">{p["eyebrow"]}</p>
 <h1>{p["h1"]}</h1>
 <p class="answer">{p["answer"]}</p>
 <p class="cta-row"><a class="btn" href="{CONTACT}">Book a 30-minute GTM call &rarr;</a> <span>Updated {datetime.date.fromisoformat(TODAY).strftime("%-d %B %Y") if os.name != "nt" else datetime.date.fromisoformat(TODAY).strftime("%#d %B %Y")}</span></p>
 {sections}
 {faq}
 <section class="cta">
  <h2>Your product deserves <span class="serif">an audience.</span></h2>
  <p>A 30-minute call with a senior GTM manager: which market and channel we would start with, and what your first campaign and first month would look like.</p>
  <a class="btn" href="{CONTACT}">Book a GTM call &rarr;</a>
 </section>
 {rel}
 {note}
</main>
<footer class="foot"><div class="wrap">
 <div class="foot-top"><a class="brand" href="/"><b>GTM</b> <i>Managers</i><em aria-hidden="true">&#9679;</em></a><p>Go-to-market and lead generation for products and enterprises selling into the US, UK, Japan and the Middle East.</p></div>
 <div class="foot-cols">{footer_links()}</div>
 <p class="copy">&copy; 2026 GTM Managers &middot; Product is king. Distribution is god.</p>
</div></footer>
</body>
</html>
'''

def build():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in PAGES:
        d = os.path.join(root, *p["slug"].split("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(p))
    # sitemap
    urls = [(SITE + "/", "1.0", "weekly")] + [(url(p), "0.9" if p["group"] in ("Services", "Compare", "Industries") else "0.8", "monthly") for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{c}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n" for u, pr, c in urls) + "</urlset>\n"
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    # llms.txt
    base = open(os.path.join(root, "tools", "llms_base.txt"), encoding="utf-8").read().rstrip() + "\n"
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g]
        base += f"\n## {g}\n" + "".join(f"- [{p['nav']}]({url(p)}): {strip_tags(p['desc'])}\n" for p in items)
    base += "\n## Optional\n- [Full detail for LLMs](" + SITE + "/llms-full.txt)\n"
    open(os.path.join(root, "llms.txt"), "w", encoding="utf-8", newline="\n").write(base)
    print(f"built {len(PAGES)} pages, sitemap.xml ({len(urls)} urls), llms.txt")

if __name__ == "__main__":
    build()

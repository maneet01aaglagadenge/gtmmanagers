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
import json, html, os, datetime, re

SITE = "https://gtmmanagers.com"
TODAY = "2026-12-09"
PREV = "2026-12-05"  # publish date used for pages from earlier rounds

def modified(p):
    return p.get("modified") or p.get("published") or PREV
BRAND = "GTM Managers"
CONTACT = "#contact"  # every content page now carries its own form
ORG_ID = SITE + "/#org"

# --------------------------------------------------------------------------------------
# Shared building blocks
# --------------------------------------------------------------------------------------
def table(head, rows):
    h = "".join(f"<th scope=\"col\">{c}</th>" for c in head)
    lab = [html.escape(re.sub(r"<[^>]+>", "", c), quote=True) for c in head]
    b = "".join("<tr>" + "".join((f"<th scope=\"row\">{c}</th>" if i == 0 else f"<td data-label=\"{lab[i]}\">{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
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
    title="GTM Agency: Go-To-Market Agency for B2B | GTM Managers",
    desc="Done-for-you go-to-market agency: outbound email, LinkedIn, buying signals and AI search that book qualified calls in the US, UK, Japan and Middle East.",
    keywords="GTM agency, go-to-market agency, B2B GTM agency, GTM agency Europe, GTM partner, B2B go-to-market, GTM strategy agency, outsourced go-to-market, market entry agency",
    eyebrow="Go-to-market agency",
    h1='A go-to-market agency that delivers <span class="serif">booked calls.</span>',
    answer="GTM Managers is a done-for-you go-to-market agency for B2B products and enterprises. A named senior GTM manager builds and runs your outbound email, LinkedIn outreach, buying-signal prospecting and AI-search visibility in the US, UK, Japan or the Middle East. You approve every message, own every asset, and receive qualified sales calls, not activity reports.",
    sections=[
        ("What a go-to-market agency does", "<p>A go-to-market (GTM) agency takes responsibility for getting a product in front of the people who buy it. Strategy decks are the easy part. The hard part is the daily operation: choosing the market, finding the buyers, building safe sending infrastructure, writing for each audience, answering replies and booking meetings. GTM Managers runs that whole operation as one system, a model often called <a href=\"/gtm-as-a-service/\">GTM as a service</a>.</p>"),
        ("The five parts of the lead engine", ENGINE + "<p>We start with the one or two parts most likely to reach your buyer, prove them, then switch on the next.</p>"),
        ("How an engagement runs", PROCESS),
        ("You keep control", OWNERSHIP),
        ("Who it is for", "<p>B2B software and AI companies, manufacturers and exporters, professional and IT services firms, and enterprises opening a new region in the <a href=\"/us-market-entry/\">United States</a>, <a href=\"/uk-market-entry/\">United Kingdom</a>, <a href=\"/europe-market-entry/\">Europe</a>, <a href=\"/japan-market-entry/\">Japan</a> or the <a href=\"/middle-east-market-entry/\">Middle East</a>.</p>"),
    ],
    faq=[
        ("What is a go-to-market agency?", "A go-to-market agency plans and runs the work that puts a product in front of qualified buyers: market and buyer definition, outbound channels, messaging, reply handling and meeting booking. GTM Managers runs this end to end and measures success in booked, qualified calls."),
        ("How is a GTM agency different from a lead generation tool?", "A tool such as Apollo, Smartlead or Instantly gives you data or sending software that your team must operate. A GTM agency supplies the people and process: strategy, copy, infrastructure, daily sending, reply handling and booking, with results reported as meetings."),
        ("Do you replace our sales team?", "No. We fill the top of your pipeline with conversations from the right people. Your team, or you, take it from the first call."),
        ("Which markets do you cover?", "The United States, the United Kingdom, Europe (including Germany, Austria and Switzerland, France, the Netherlands and Belgium, and the Nordics), Japan and the Middle East, including the UAE (Dubai) and Saudi Arabia (Riyadh). Each market gets its own channel mix, cadence, language and tone."),
    ],
    service="Go-to-market agency services",
)

page(
    slug="gtm-as-a-service", group="Services", nav="GTM as a service", published="2026-12-08",
    title="GTM as a Service: Outsourced Go-To-Market Services | B2B",
    desc="GTM as a service: a senior GTM manager plus a running outbound engine for a monthly fee. Strategy, lists, email, LinkedIn and booked calls, done for you.",
    keywords="GTM as a service, GTM-as-a-service, GTMaaS, go-to-market as a service, GTM services, go-to-market services, outsourced GTM, GTM partner, done-for-you GTM, B2B GTM services",
    eyebrow="GTM as a service",
    h1='Go-to-market, <span class="serif">as a service.</span>',
    answer="GTM as a service (GTMaaS) means renting a complete go-to-market function instead of building one. With GTM Managers you get a named senior GTM manager plus the running engine behind them: target market and buyer definition, verified lists, warmed sending domains, cold email and LinkedIn outreach, buying signals, AI-search pages and reply handling. You approve the messages, own every asset and receive qualified sales calls.",
    sections=[
        ("What is GTM as a service?", "<p>GTM as a service is an outsourced model for go-to-market. Instead of hiring a head of growth, SDRs and a GTM engineer, and buying the tools they need, a company pays one partner to plan and run the work. The partner is measured on outcomes such as qualified meetings, not on hours or activity.</p>"),
        ("What GTM Managers includes", ENGINE + "<p>We start with the one or two channels most likely to reach your buyer, prove them, then add the next.</p>"),
        ("GTM as a service vs the alternatives", table(
            ["", "GTM as a service", "Hire in-house", "GTM consultant", "Software only"],
            [["Who does the work", "The partner, with your sign-off", "Your hires", "You, from their plan", "Your team"],
             ["Strategy and execution", "Both, in one team", "Both, once hired and ramped", "Strategy only", "Neither"],
             ["Time to first campaign", "Weeks", "Recruiting and ramp first", "Depends on your team", "Depends on your team"],
             ["Who owns domains, lists, leads", "You", "You", "You", "You"],
             ["Measured on", "Qualified booked calls", "Quotas and activity", "Deliverables", "Usage"]])
            + "<p>Compare in more detail: <a href=\"/vs/in-house-sdr-team/\">in-house SDR team</a>, <a href=\"/gtm-consulting/\">GTM consulting</a> and <a href=\"/guides/fractional-vs-full-time-gtm-manager/\">fractional vs full-time GTM manager</a>.</p>"),
        ("Who GTM as a service is for", ul([
            "B2B software, AI and fintech companies that need pipeline before they can justify a full sales team.",
            "Companies entering a new region: the <a href=\"/b2b-lead-generation-usa/\">US</a>, <a href=\"/b2b-lead-generation-uk/\">UK</a>, <a href=\"/b2b-lead-generation-europe/\">Europe</a>, <a href=\"/japan-market-entry/\">Japan</a> or the <a href=\"/middle-east-market-entry/\">Middle East</a>.",
            "Founders doing sales themselves who want qualified calls without managing SDRs.",
            "Manufacturers, exporters and service firms that rely on referrals and want a steady outbound channel.",
        ])),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP),
    ],
    faq=[
        ("What is GTM as a service?", "GTM as a service (GTMaaS) is an outsourced go-to-market function: one partner plans and runs targeting, outreach, reply handling and meeting booking for a monthly fee, measured on qualified meetings rather than activity."),
        ("What is the difference between GTM as a service and a GTM agency?", "Mostly the framing. A GTM agency that runs execution end to end, rather than only advising, is delivering GTM as a service. GTM Managers runs strategy and daily execution together."),
        ("How much does GTM as a service cost?", "It is usually a monthly retainer, sometimes combined with a per-meeting fee, depending on markets, channels and volume. See our <a href=\"/guides/lead-generation-agency-pricing/\">lead generation pricing guide</a>, or <a href=\"#contact\">book a call</a> for a scoped quote."),
        ("How fast does GTM as a service produce meetings?", "Outbound needs a few weeks of set-up and domain warm-up before launch. First conversations usually follow in the weeks after, depending on the market and offer."),
        ("Is GTM as a service the same as outsourced SDR?", "Outsourced SDR covers prospecting and booking. GTM as a service also covers the strategy around it: market choice, buyer definition, positioning, channel mix and AI-search visibility. See <a href=\"/outsourced-sdr/\">outsourced SDR</a>."),
    ],
    service="GTM as a service",
    related=["go-to-market-agency", "hire-a-gtm-manager", "gtm-consulting", "outsourced-sdr"],
)

page(
    slug="gtm-engineering", group="Services", nav="GTM engineering", published="2026-12-08",
    title="GTM Engineering Agency: Data, Signals and Outbound Systems",
    desc="GTM engineering as a service: list building, enrichment, buying-signal tracking, sending infrastructure and CRM sync, built and run for B2B outbound.",
    keywords="GTM engineering, GTM engineering agency, GTM engineering services, GTM engineer for hire, outsourced GTM engineer, Clay agency, outbound automation agency, signal-based outbound, data enrichment for outbound",
    eyebrow="GTM engineering",
    h1='GTM engineering, built and <span class="serif">run for you.</span>',
    answer="GTM engineering is the technical layer behind outbound: the data, enrichment, buying-signal tracking, sending infrastructure and CRM sync that decide who gets contacted, when and from where. GTM Managers builds and runs that layer as part of the engagement, so you get the system and the booked calls without hiring a GTM engineer. Everything is set up in your name.",
    sections=[
        ("What GTM engineering covers", ul([
            "<b>Target lists</b>: companies and roles that match your ideal customer profile, verified before sending.",
            "<b>Enrichment</b>: the firmographic and contact data each message needs, pulled from data providers and research steps, using tools such as Clay where they fit.",
            "<b>Buying signals</b>: funding rounds, hiring, new leaders, expansion and public questions, tracked and turned into timely outreach. See <a href=\"/guides/buying-signals/\">buying signals</a>.",
            "<b>Sending infrastructure</b>: separate sending domains, authenticated and warmed mailboxes, and volume limits. Check yours with the free <a href=\"/free-tools/cold-email-domain-checker/\">domain checker</a>.",
            "<b>CRM and routing</b>: replies sorted, interested prospects routed to you and every conversation logged in HubSpot or Salesforce.",
        ])),
        ("GTM engineering vs hiring a GTM engineer", table(
            ["", "GTM Managers", "Hire a GTM engineer", "Buy tools only"],
            [["Who builds the system", "We do", "Your hire", "Your team"],
             ["Who runs campaigns on it", "We do, with your sign-off", "Often still needs SDRs or a GTM manager", "Your team"],
             ["Copy, replies and booking", "Included", "Usually not the engineer's job", "Your team"],
             ["Who owns accounts and data", "You", "You", "You"],
             ["Measured on", "Qualified booked calls", "Systems shipped", "Usage"]])
            + "<p>Read <a href=\"/guides/what-is-a-gtm-engineer/\">what a GTM engineer does</a> and how the role differs from a <a href=\"/gtm-manager/\">GTM manager</a>.</p>"),
        ("Engineering serves the message", "<p>Data and automation decide who hears from you and when. They do not decide whether the buyer replies. That comes from the offer, the copy and the follow-up, which is why GTM Managers runs engineering and execution as one system under one senior GTM manager. See <a href=\"/guides/cold-email-copywriting/\">cold email copywriting</a>.</p>"),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP),
    ],
    faq=[
        ("What is GTM engineering?", "GTM engineering is the technical work behind go-to-market: building target lists, enriching data, tracking buying signals, setting up sending infrastructure and connecting it all to the CRM, so outreach reaches the right people at the right time."),
        ("What does a GTM engineering agency do?", "It builds and maintains that technical layer for you. GTM Managers also runs the campaigns on top of it, including copy, sending, reply handling and booked meetings."),
        ("Do you use Clay?", "We use data and enrichment tools such as Clay where they fit the campaign, and keep accounts in your name. The tool matters less than the list, the signal and the message."),
        ("Should I hire a GTM engineer or use an agency?", "Hire one if you already have people to run campaigns on the system and want it in-house long-term. Use an agency if you want the system and the meetings without building a team first."),
    ],
    service="GTM engineering",
    related=["guides/what-is-a-gtm-engineer", "gtm-as-a-service", "vs/clay", "guides/buying-signals"],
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
        ("How can a B2B company get leads for its business?", "By defining one market and buyer, contacting them through targeted cold email and LinkedIn timed by buying signals, adding warm introductions, and replying to every enquiry fast. GTM Managers runs this for you; to do it yourself, see <a href=\"/guides/how-to-get-leads-for-your-business/\">how to get leads for your business</a>."),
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
            "Check any domain's SPF, DKIM and DMARC with our free <a href=\"/free-tools/cold-email-domain-checker/\">cold email domain checker</a>.",
        ])),
        ("Copy written for the market", "<p>A message that books meetings in Austin can stall in Osaka. US buyers respond to a concrete outcome in the first line; UK buyers to plain claims and relevant references; German buyers to detail and local-language materials; Japanese buyers to introductions and Japanese-language materials; Middle East buyers to senior-to-senior relationships. In much of Europe, national law also decides whether B2B email needs prior consent; see our <a href=\"/guides/gdpr-cold-email/\">GDPR cold email guide</a>. See our pages on <a href=\"/us-market-entry/\">US</a>, <a href=\"/uk-market-entry/\">UK</a>, <a href=\"/europe-market-entry/\">Europe</a>, <a href=\"/japan-market-entry/\">Japan</a> and <a href=\"/middle-east-market-entry/\">Middle East</a> go-to-market.</p>"),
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
def _mk(nav):
    m = nav.replace(" market entry", "")
    return {"US": "the US", "UK": "the UK", "Middle East": "the Middle East", "Nordics": "the Nordics", "Netherlands & Benelux": "the Netherlands and Benelux", "Germany & DACH": "Germany and DACH"}.get(m, m)

def market(slug, nav, title, desc, keywords, h1, answer, tz, approach, channels, notes, faq, related=None, extra=None):
    page(slug=slug, group="Markets", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="Market entry", h1=h1, answer=answer,
         sections=[
             (f"How do B2B buyers in {_mk(nav)} decide?", f"<p>{approach}</p>"),
             (f"Which outreach channels work in {_mk(nav)}?", ul(channels)),
             (f"What changes when you sell into {_mk(nav)}?", ul(notes)),
         ] + (extra or []) + [
             ("How it runs", PROCESS),
             ("You keep control", OWNERSHIP),
         ], faq=faq, service=nav + " lead generation", area=tz, related=related)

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
             (f"What is {name}?", f"<p>{what_they_are}</p>"),
             (f"GTM Managers vs {name} at a glance", table(["", "GTM Managers", name], rows)),
             (f"When is {name} the right choice?", ul(choose_them)),
             (f"When should you choose GTM Managers over {name}?", ul(choose_us)),
             (f"What do you get with GTM Managers instead of {name}?", ENGINE + OWNERSHIP),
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
    ["Markets", "US, UK, Europe, Japan and Middle East playbooks", "Market-agnostic software"],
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
            ["Market expertise", "US, UK, Europe, Japan and Middle East playbooks", "Depends on hires"],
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
        ("Which time zones do you book in?", "The buyer's: US (ET, CT, MT, PT), UK and Ireland (GMT/BST), continental Europe (CET/CEST and EET), Japan (JST) and the Middle East (GST/AST)."),
    ],
    service="B2B appointment setting",
)

# ---------- Industries ----------
def industry(slug, nav, title, desc, keywords, h1, answer, buyers, angles, faq):
    page(slug=slug, group="Industries", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="Industry", h1=h1, answer=answer,
         sections=[
             (f"Which buyers does {nav[0].lower() + nav[1:]} target?", ul(buyers)),
             (f"What works in {nav[0].lower() + nav[1:]}?", ul(angles)),
             (f"What does GTM Managers run for {nav.replace('Lead generation for ', '')}?", ENGINE),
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

# ---------- Europe markets (added 2026-12-05) ----------
LEGAL_NOTE = "This page summarises how we approach outreach rules and is not legal advice. Rules change and differ by country; check current guidance from the national regulator or take legal advice for your situation."

EU_RULES_TABLE = table(
    ["Country", "B2B cold email to a named business contact", "What we lead with"],
    [["United Kingdom", "Allowed to corporate subscribers on an opt-out basis (PECR); sole traders and some partnerships need consent", "Email + LinkedIn"],
     ["France", "Allowed without prior consent when the message is relevant to the recipient's job, with clear identification and an opt-out (CNIL guidance)", "Email in French + LinkedIn"],
     ["Germany", "Advertising email needs prior express consent, including to businesses (UWG)", "LinkedIn, partners, events, AI search"],
     ["Austria", "Prior consent generally required for advertising email, including to businesses", "LinkedIn, partners, events"],
     ["Netherlands", "The opt-in rule for commercial email also covers businesses, with limited exceptions", "LinkedIn, introductions, events"],
     ["Denmark", "Prior consent generally required for marketing email, including to businesses", "LinkedIn, partners, events"],
     ["United States (for comparison)", "Allowed without consent under CAN-SPAM, with honest headers, a postal address and a working opt-out", "Email + LinkedIn"]])

EU_COMPLIANCE = ul([
    "<b>A documented lawful basis</b>: for B2B prospecting this is usually legitimate interest under GDPR Article 6(1)(f), backed by a written legitimate-interest assessment.",
    "<b>Country check before launch</b>: national ePrivacy rules decide whether email needs prior consent. Where it does, we lead with LinkedIn, introductions, partners and events instead.",
    "<b>Relevant, role-based targeting</b> and only the data needed to contact someone about their job.",
    "<b>Clear identification and privacy information</b> in the first message, as GDPR Article 14 requires when data was not collected from the person.",
    "<b>Every objection honoured</b>: one reply removes a contact from all campaigns, permanently.",
])

market("europe-market-entry", "Europe market entry",
       "Europe Market Entry for B2B Companies | GTM Managers",
       "Enter the European market country by country: LinkedIn, GDPR-aware email, local-language materials and partners, with calls booked in CET and EET.",
       "Europe market entry, B2B lead generation Europe, enter European market, EU go-to-market, European expansion for SaaS, GDPR compliant lead generation, EMEA go-to-market",
       'Europe is many markets. <span class="serif">We plan for each.</span>',
       "GTM Managers helps B2B companies enter Europe one country at a time. We choose the first countries with you, prepare English or local-language materials, run LinkedIn outreach, GDPR-aware email where national rules allow it, partner introductions and events, and book qualified calls in CET/CEST and EET. You approve every message and own every lead.",
       ["Europe", "European Union", "Germany", "Austria", "Switzerland", "France", "Netherlands", "Belgium", "Ireland", "Sweden", "Denmark", "Norway", "Finland", "Spain"],
       "Europe is not one market. The EU alone has 27 member states and 24 official languages, and the UK, Switzerland and Norway sit alongside it. Dutch and Nordic buyers are direct and comfortable in English; German buyers expect detail, references and German-language materials; French buyers prefer French. The rules for B2B email also change at every border, so the channel mix has to change with them.",
       ["LinkedIn outreach to decision-makers in each country", "Outbound email where national rules permit B2B email on an opt-out basis (for example the UK and France)", "Partner, reseller and distributor introductions", "Trade fairs and events, with meetings booked around them", "AI search: country and comparison pages European buyers and assistants find"],
       ["Country order: we start where your product fits and the rules suit outbound, then expand", "English, or local-language materials where buyers expect them (German, French)", "Formality and tone per country", "Calls booked in GMT, CET/CEST or EET"],
       [("How should a B2B company enter the European market?", "Pick one or two first countries rather than 'Europe', based on where your product fits, the language and the outreach rules. Prove demand there with LinkedIn, compliant email and partner introductions, then expand. GTM Managers plans the order and books the first qualified calls."),
        ("Is cold email legal in Europe?", "It depends on the country. GDPR allows B2B prospecting on a legitimate-interest basis, but national ePrivacy laws decide whether email needs prior consent: the UK and France allow relevant B2B email with an opt-out, while Germany, Austria, the Netherlands and Denmark generally require consent. See our <a href=\"/guides/gdpr-cold-email/\">GDPR cold email guide</a>."),
        ("Which European countries do you cover?", "The UK and Ireland, Germany, Austria and Switzerland, France, the Netherlands and Belgium, the Nordics, and other EU markets on request. Each gets its own channel mix and tone."),
        ("Do we need a European entity before we start?", "Not to start conversations. Many companies validate demand with outreach first and set up locally once deals are in motion.")],
       related=["germany-market-entry", "france-market-entry", "netherlands-market-entry", "nordics-market-entry"],
       extra=[("Outreach rules at a glance", EU_RULES_TABLE + "<p class=\"note\">" + LEGAL_NOTE + "</p>"),
              ("How we stay GDPR-compliant", EU_COMPLIANCE)])

market("germany-market-entry", "Germany & DACH market entry",
       "Germany Market Entry (DACH) for B2B Companies | GTM Managers",
       "Enter Germany, Austria and Switzerland with German-language materials, LinkedIn outreach, partners and trade fairs, run within strict German email rules.",
       "Germany market entry, DACH market entry, B2B lead generation Germany, enter German market, German go-to-market, B2B Leadgenerierung, Austria market entry, Switzerland market entry",
       'In Germany, detail wins <span class="serif">the meeting.</span>',
       "GTM Managers helps B2B companies enter Germany, Austria and Switzerland (DACH). Because German law requires prior consent for advertising email, even to businesses, we lead with LinkedIn outreach, German-language materials, partner and reseller introductions, trade fairs and AI-search pages, and book qualified calls in CET. You approve every message and own every lead.",
       ["Germany", "Austria", "Switzerland"],
       "German-speaking buyers are thorough. They expect detail, formal address (Sie), German-language materials, certifications, references and a clear answer on data protection before they commit. Decisions often involve several people and take longer, but relationships, once built, last.",
       ["LinkedIn outreach in German or English, depending on the buyer", "Partner, reseller and system-integrator introductions", "Trade fairs and industry events, with meetings booked around them", "Email for consent-based and reply-led follow-up, not cold advertising", "AI search: German-market answer and comparison pages"],
       ["German-language materials and formal tone", "Data-protection answers ready before the first call", "References and certifications up front", "Meetings booked in CET/CEST"],
       [("Is cold email allowed in Germany?", "For advertising, generally no. Germany's Act Against Unfair Competition (UWG) treats advertising email sent without prior express consent as an unreasonable nuisance, and courts apply this to business recipients too. We therefore lead with LinkedIn, introductions, partners, events and inbound pages. Take legal advice for your own campaigns."),
        ("How do foreign companies win B2B customers in Germany?", "With German-language materials, credible references, patience for a multi-person decision, and channels that fit German rules: LinkedIn, partners, trade fairs and introductions. GTM Managers runs this and books the first meetings."),
        ("Do you cover Austria and Switzerland?", "Yes. We treat DACH as related but separate markets, each with its own rules and buyers.")],
       related=["europe-market-entry", "france-market-entry", "netherlands-market-entry", "nordics-market-entry"],
       extra=[("Working within German rules", "<p>We do not send cold advertising email into Germany. Outreach starts on LinkedIn, through partners or at events; email follows once a contact has replied or agreed to hear more. Every message identifies the sender clearly and every objection is honoured. See the <a href=\"/guides/gdpr-cold-email/\">GDPR cold email guide</a> for how rules differ across Europe.</p><p class=\"note\">" + LEGAL_NOTE + "</p>")])

market("france-market-entry", "France market entry",
       "France Market Entry for B2B Companies | GTM Managers",
       "Enter the French market with French-language outreach, relevant B2B email within CNIL guidance, LinkedIn and partner introductions, with calls booked in CET.",
       "France market entry, B2B lead generation France, enter French market, French go-to-market, prospection B2B, Paris B2B sales, generation de leads B2B",
       'In France, speak French and <span class="serif">make the case.</span>',
       "GTM Managers helps B2B companies enter France. We prepare French-language materials, send B2B email relevant to each recipient's job within CNIL guidance, run LinkedIn outreach and partner introductions, and book qualified calls in CET with buyers in Paris and across France. You approve every message and own every lead.",
       ["France"],
       "French buyers expect to be addressed in French, formally (vous), with a well-structured argument. Credentials, references and a sense of the relationship matter, and decisions usually involve senior sign-off.",
       ["French-language B2B email relevant to the recipient's role", "LinkedIn outreach", "Partner and reseller introductions", "Events and trade fairs in Paris and the regions"],
       ["French-language materials and formal tone", "Clear sender identification and opt-out in every email, as CNIL expects", "References relevant to French buyers", "Meetings booked in CET/CEST"],
       [("Is B2B cold email legal in France?", "Yes, within limits. CNIL guidance allows B2B prospecting email without prior consent when the message relates to the recipient's professional role, the sender is clearly identified and the recipient can opt out easily. GDPR obligations such as informing people and honouring objections still apply."),
        ("Do we need French-language materials?", "For most French buyers, yes. English may work with international teams, but French materials earn more replies and more trust."),
        ("Do you cover only Paris?", "No. We target buyers across France, with calls booked in French time.")],
       related=["europe-market-entry", "germany-market-entry", "netherlands-market-entry", "uk-market-entry"])

market("netherlands-market-entry", "Netherlands & Benelux market entry",
       "Netherlands & Benelux Market Entry for B2B | GTM Managers",
       "Enter the Netherlands, Belgium and Luxembourg with direct English-language LinkedIn outreach, introductions and events, within Dutch and Belgian email rules.",
       "Netherlands market entry, Benelux market entry, B2B lead generation Netherlands, enter Dutch market, Amsterdam B2B sales, Belgium market entry, Dutch go-to-market",
       'Dutch buyers are direct. <span class="serif">So are we.</span>',
       "GTM Managers helps B2B companies enter the Netherlands, Belgium and Luxembourg. We run direct, English-language LinkedIn outreach, introductions and event-led meetings, use email within Dutch and Belgian rules, and book qualified calls in CET. Benelux is often the first stop in continental Europe because English is widely used in business. You approve every message and own every lead.",
       ["Netherlands", "Belgium", "Luxembourg"],
       "Dutch buyers are direct, quick to say no and quick to say yes when the value is clear. English is widely spoken in business, so many companies test continental Europe here first. Decisions are often made by consensus, so we reach more than one person in an account. Belgium adds Dutch- and French-speaking regions with their own tone.",
       ["LinkedIn outreach in English (Dutch or French where useful)", "Introductions through partners and networks", "Events and meetups in Amsterdam, Rotterdam, Brussels and Antwerp", "Email follow-up within Dutch and Belgian rules"],
       ["Direct, no-hype copy", "Multi-threading into consensus-led buying groups", "Dutch- or French-language materials for Belgium where needed", "Meetings booked in CET/CEST"],
       [("Is cold email allowed in the Netherlands?", "Dutch law applies its opt-in rule for commercial email to businesses as well as consumers, with limited exceptions. We therefore start on LinkedIn, through introductions and at events, and use email once a contact has engaged. Take legal advice for your own campaigns."),
        ("Can we sell in English in the Netherlands?", "Usually, yes. English is widely used in Dutch business, which is one reason Benelux is a common first market in continental Europe."),
        ("Do you cover Belgium too?", "Yes, including Flanders, Brussels and Wallonia, with tone and language adapted to each.")],
       related=["europe-market-entry", "germany-market-entry", "france-market-entry", "nordics-market-entry"])

market("nordics-market-entry", "Nordics market entry",
       "Nordics Market Entry: Sweden, Denmark, Norway, Finland",
       "Enter Sweden, Denmark, Norway and Finland with plain, English-language outreach, LinkedIn and partners, run within each country's email rules.",
       "Nordics market entry, Scandinavia market entry, B2B lead generation Sweden, B2B lead generation Denmark, Norway market entry, Finland market entry, Nordic go-to-market, Stockholm B2B sales",
       'In the Nordics, plain beats <span class="serif">polished.</span>',
       "GTM Managers helps B2B companies enter Sweden, Denmark, Norway and Finland. We write plain, honest outreach in English, run LinkedIn and partner introductions, use email only where each country's rules allow it, and book qualified calls in CET and EET. You approve every message and own every lead.",
       ["Sweden", "Denmark", "Norway", "Finland"],
       "Nordic buyers work in flat organisations, decide by consensus and have little patience for hype. English is widely used in business. Plain claims, transparency on price and data, and respect for people's time earn replies; aggressive follow-up loses them.",
       ["LinkedIn outreach in English", "Partner and reseller introductions", "Email where national rules permit B2B email with an opt-out", "Events in Stockholm, Copenhagen, Oslo and Helsinki"],
       ["Plain, low-hype copy and light follow-up", "Country-by-country email rules (Denmark is among the strictest)", "Multi-threading into consensus decisions", "Meetings booked in CET/CEST and EET"],
       [("How do you enter the Nordic B2B market?", "Start with one country, usually Sweden or Denmark, with plain English-language outreach on LinkedIn and through partners, then expand. GTM Managers plans the order and books the first calls."),
        ("Is cold email allowed in the Nordics?", "It varies by country. Denmark generally requires prior consent for marketing email, including to businesses, while other Nordic countries are more permissive for relevant B2B email with an opt-out. We check each country before launch and lead with LinkedIn where email is restricted."),
        ("Do we need Swedish, Danish, Norwegian or Finnish materials?", "Often not to start, because English is widely used in business. Local-language materials help with some sectors and the public sector.")],
       related=["europe-market-entry", "germany-market-entry", "netherlands-market-entry", "uk-market-entry"])

# ---------- Lead generation by region ----------
def region(slug, nav, title, desc, keywords, h1, answer, areas, sections, faq, related):
    page(slug=slug, group="Regions", nav=nav, title=title, desc=desc, keywords=keywords,
         eyebrow="B2B lead generation", h1=h1, answer=answer, sections=sections, faq=faq,
         service=nav, area=areas, related=related)

region("b2b-lead-generation-uk", "B2B lead generation agency UK",
       "B2B Lead Generation Agency UK | Outbound & Appointment Setting",
       "UK B2B lead generation agency: outbound email, LinkedIn and AI search within PECR and UK GDPR, booking qualified calls in the UK, Europe and the US.",
       "B2B lead generation agency UK, lead generation agency London, UK appointment setting, outbound agency UK, cold email agency UK, LinkedIn lead generation UK, outsourced SDR UK",
       'UK B2B lead generation, measured in <span class="serif">booked calls.</span>',
       "GTM Managers is a B2B lead generation agency for companies selling to UK buyers, and for UK companies expanding into Europe and the US. A senior GTM manager runs outbound email, LinkedIn, buying signals and AI search within PECR and UK GDPR, handles replies and books qualified meetings into your calendar. You approve every message and own every lead.",
       ["United Kingdom", "Ireland", "Europe", "United States"],
       [("What we run for UK companies", ENGINE),
        ("Built for UK rules", ul([
            "<b>PECR</b>: email to corporate subscribers (limited companies, LLPs, public bodies) on an opt-out basis; no cold email to sole traders or partnerships that are individual subscribers without consent.",
            "<b>UK GDPR</b>: a documented legitimate-interest assessment, role-relevant targeting, privacy information and every objection honoured.",
            "<b>Separate sending domains</b>, so your main domain is never exposed.",
        ]) + "<p class=\"note\">" + LEGAL_NOTE + "</p>"),
        ("UK first, then Europe and the US", "<p>Most UK clients start with UK buyers, then add the markets they are expanding into: <a href=\"/us-market-entry/\">the US</a>, where buyers want speed and proof; <a href=\"/europe-market-entry/\">Europe</a>, where rules and language change at each border; or <a href=\"/middle-east-market-entry/\">the Middle East</a>. One GTM manager runs every market, so learning carries across.</p>"),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP)],
       [("How do UK companies generate B2B leads?", "Most combine targeted outbound email to corporate contacts, LinkedIn outreach, buying-signal timing and content buyers find while researching, including AI assistants. GTM Managers runs these as one system and books qualified meetings."),
        ("Is B2B cold email legal in the UK?", "Yes, to corporate subscribers such as limited companies and LLPs, provided you identify yourself, give a simple way to opt out and comply with UK GDPR. Sole traders and some partnerships count as individual subscribers and need prior consent under PECR."),
        ("Do you work with UK companies selling to the US or Europe?", "Yes. Many UK companies need to open the US or continental Europe; we adapt messaging, language, rules and time zones for each."),
        ("Are you an outsourced SDR provider?", "In effect, yes: we replace hiring and managing SDRs for top-of-funnel outreach and hand qualified conversations to your team. See <a href=\"/vs/in-house-sdr-team/\">outsourced vs in-house SDR</a>.")],
       ["uk-market-entry", "b2b-lead-generation-europe", "b2b-lead-generation-usa", "guides/gdpr-cold-email"])

region("b2b-lead-generation-usa", "B2B lead generation agency USA",
       "B2B Lead Generation Agency USA | Outbound & Appointment Setting",
       "US B2B lead generation agency: outcome-first email, LinkedIn, buying signals and AI search, with qualified calls booked in ET, CT, MT and PT.",
       "B2B lead generation agency USA, lead generation agency United States, US appointment setting, outbound agency USA, cold email agency USA, outsourced SDR USA, New York lead generation",
       'US pipeline, built on speed <span class="serif">and proof.</span>',
       "GTM Managers is a B2B lead generation agency for companies selling to US buyers, whether you are US-based or entering from abroad. A senior GTM manager runs short, outcome-first email sequences, LinkedIn outreach, buying-signal timing and AI-search pages, handles replies and books qualified calls in ET, CT, MT and PT. You approve every message and own every lead.",
       ["United States", "United Kingdom", "Europe"],
       [("What we run for US pipeline", ENGINE),
        ("What works with US buyers", ul([
            "A concrete outcome in the first line and a short sequence.",
            "Proof up front: numbers you can stand behind, a relevant customer type, a clear next step.",
            "Buying signals such as funding, hiring and new leaders, because US companies change fast.",
            "Comparison and alternatives pages, because US buyers shortlist with Google and AI assistants before they reply.",
        ])),
        ("Built for US rules and inboxes", ul([
            "<b>CAN-SPAM</b>: honest headers and subject lines, your postal address, and opt-outs honoured promptly.",
            "<b>Google, Yahoo and Microsoft sender requirements</b>: SPF, DKIM and DMARC on separate sending domains, low complaint rates. See our <a href=\"/guides/cold-email-deliverability/\">deliverability guide</a>.",
            "<b>Sending in each recipient's time zone</b>, coast to coast.",
        ])),
        ("US first, then the UK and Europe", "<p>US companies expanding abroad usually go to the <a href=\"/uk-market-entry/\">UK</a> next, then <a href=\"/europe-market-entry/\">continental Europe</a>. We adapt tone, language and the much stricter European email rules so the same engine works there.</p>"),
        ("How it runs", PROCESS)],
       [("How do B2B companies generate leads in the US?", "Through targeted outbound email and LinkedIn to a well-defined buyer, timed by buying signals, plus comparison and answer pages buyers and AI assistants find. GTM Managers runs these together and books qualified calls."),
        ("Is cold email legal in the US?", "Yes. CAN-SPAM does not require prior consent for B2B email, but it requires accurate headers and subject lines, a valid postal address and a working opt-out that is honoured within 10 business days."),
        ("Can a non-US company use you to sell into the US?", "Yes. Companies from the UK, Europe, Japan, the Middle East and elsewhere use us to open the US. See <a href=\"/us-market-entry/\">US market entry</a>."),
        ("Which US time zones do you book in?", "All of them: ET, CT, MT and PT, in the buyer's working hours.")],
       ["us-market-entry", "b2b-lead-generation-uk", "b2b-lead-generation-europe", "guides/cold-email-deliverability"])

region("b2b-lead-generation-europe", "B2B lead generation agency Europe",
       "B2B Lead Generation Agency Europe | GDPR-Compliant Outbound",
       "GDPR-compliant B2B lead generation across Europe: LinkedIn, country-checked email, local-language materials and partners, with qualified calls booked for you.",
       "B2B lead generation agency Europe, GDPR compliant lead generation, European lead generation agency, EMEA appointment setting, B2B lead generation Germany, B2B lead generation France, outbound agency Europe",
       'Pan-European pipeline, <span class="serif">country by country.</span>',
       "GTM Managers runs GDPR-compliant B2B lead generation across Europe. A senior GTM manager checks each country's outreach rules, leads with LinkedIn where email needs consent, sends relevant B2B email where it is allowed, prepares local-language materials where buyers expect them, handles replies and books qualified calls in GMT, CET and EET. You approve every message and own every lead.",
       ["Europe", "European Union", "United Kingdom", "Ireland", "Germany", "Austria", "Switzerland", "France", "Netherlands", "Belgium", "Sweden", "Denmark", "Norway", "Finland", "Spain"],
       [("Why Europe needs a different engine", "<p>A US-style volume email program breaks in Europe. GDPR applies everywhere, but national ePrivacy laws decide whether B2B email needs prior consent, and buyers expect their own language and tone. We plan the channel mix per country.</p>" + EU_RULES_TABLE + "<p class=\"note\">" + LEGAL_NOTE + "</p>"),
        ("How we stay GDPR-compliant", EU_COMPLIANCE),
        ("Country playbooks", ul([
            "<a href=\"/uk-market-entry/\">United Kingdom</a>: credibility first, email and LinkedIn.",
            "<a href=\"/germany-market-entry/\">Germany, Austria, Switzerland</a>: German-language materials, LinkedIn, partners and trade fairs.",
            "<a href=\"/france-market-entry/\">France</a>: French-language email and LinkedIn within CNIL guidance.",
            "<a href=\"/netherlands-market-entry/\">Netherlands and Benelux</a>: direct English-language outreach and introductions.",
            "<a href=\"/nordics-market-entry/\">Nordics</a>: plain, low-hype outreach in English.",
        ])),
        ("What we run", ENGINE),
        ("How it runs", PROCESS)],
       [("Is B2B lead generation GDPR-compliant?", "It can be. Prospecting business contacts is usually done on the legitimate-interest basis under GDPR Article 6(1)(f), with a documented assessment, role-relevant targeting, privacy information and objections honoured. Whether email needs prior consent is a separate question decided by each country's ePrivacy law."),
        ("Which European countries allow B2B cold email?", "The UK (to corporate subscribers) and France (when relevant to the recipient's job) allow it on an opt-out basis. Germany, Austria, the Netherlands and Denmark generally require prior consent, so we lead with LinkedIn, partners and events there. See the <a href=\"/guides/gdpr-cold-email/\">full guide</a>."),
        ("Do you write in German, French and other languages?", "We prepare local-language materials where buyers expect them, especially German and French, and use English where it is the norm in business, such as the Netherlands and the Nordics."),
        ("Can you run Europe alongside the US?", "Yes. One GTM manager runs every market, with separate playbooks for the US and each European country.")],
       ["europe-market-entry", "guides/gdpr-cold-email", "b2b-lead-generation-uk", "germany-market-entry"])

# ---------- Comparison: Cognism ----------
versus("cognism", "Cognism", "GTM Managers vs Cognism",
       "Cognism Alternative: GTM Managers vs Cognism | Done-for-You",
       "Cognism alternative: Cognism is B2B contact data your team prospects with. GTM Managers runs GDPR-aware outbound in the UK, Europe and US and books qualified calls.",
       "Cognism alternative, Cognism vs agency, Cognism competitor, GDPR compliant B2B data alternative, done-for-you outbound Europe, Cognism UK",
       "Cognism is a B2B sales intelligence platform that supplies company and contact data, including phone-verified mobile numbers, with a strong focus on Europe and GDPR. Your team uses it to prospect. GTM Managers is a done-for-you service that turns data like this into booked meetings: market choice, copy, email, LinkedIn, reply handling and qualified calls. Choose Cognism for data; choose GTM Managers for the meetings.",
       "Cognism is a B2B sales intelligence and contact data platform headquartered in London. It provides company and contact data, including phone-verified mobile numbers it markets as Diamond Data, intent signals and integrations with CRMs and sales tools, and emphasises GDPR compliance and European coverage. It is data your sales team uses; it does not run outreach for you.",
       rows_for("Cognism", {"What it is": "B2B contact data and sales intelligence platform",
                            "Deliverability set-up": "Not a sending tool; pairs with your sending software",
                            "Channels": "Data, phone numbers and intent signals; outreach run by your team"}),
       ["You have SDRs who need accurate European contact and mobile data.", "Phone prospecting is central to your motion.", "Your sequencing, copy and reply handling already work."],
       ["You want booked meetings, not another data subscription.", "You have no SDR team, or it is at capacity.", "You need country-by-country rules and messaging for the UK, Europe and the US.", "You want email, LinkedIn, buying signals and AI search run as one system."],
       [("Is GTM Managers an alternative to Cognism?", "For companies that want outcomes rather than data, yes. Cognism supplies contact data your team uses; GTM Managers runs the outreach and books qualified calls."),
        ("Can GTM Managers use Cognism data?", "Yes. If you already license Cognism, we can work from it. Accounts and data stay in your company's name."),
        ("Which is better for GDPR-compliant prospecting in Europe?", "They solve different parts of it. Cognism focuses on compliant data; GTM Managers handles the outreach itself, checking each country's email rules and leading with LinkedIn where consent is required.")])

# ---------- Guides ----------
page(
    slug="guides/gdpr-cold-email", group="Guides", nav="Is cold email legal under GDPR?",
    title="Is Cold Email Legal Under GDPR? B2B Rules in the EU & UK",
    desc="B2B cold email under GDPR, PECR and national ePrivacy laws: where it needs consent, where an opt-out is enough, and a compliance checklist for the UK and Europe.",
    keywords="is cold email legal GDPR, GDPR cold email, B2B cold email Europe, cold email legal UK, PECR B2B email, legitimate interest cold email, cold email Germany UWG, CNIL B2B prospecting",
    eyebrow="Guide",
    h1='Is cold email legal under <span class="serif">GDPR?</span>',
    answer="B2B cold email can be lawful under GDPR, usually on the legitimate-interest basis, but GDPR is only half the answer. National ePrivacy laws decide whether email needs prior consent. The UK and France allow relevant B2B email with an opt-out; Germany, Austria, the Netherlands and Denmark generally require consent, even for businesses. Check the country before you send.",
    sections=[
        ("Two sets of rules, not one", "<p><b>GDPR</b> (and UK GDPR) governs processing personal data, including a named business contact's email address. <b>ePrivacy rules</b>, implemented separately in each country (PECR in the UK, the UWG in Germany, the Telecommunications Act in the Netherlands, and so on), govern sending electronic marketing. A campaign must satisfy both.</p>"),
        ("What GDPR requires for B2B prospecting", ul([
            "<b>A lawful basis.</b> Usually legitimate interest under Article 6(1)(f); Recital 47 says direct marketing may be a legitimate interest. Record a legitimate-interest assessment.",
            "<b>Relevance and minimisation.</b> Contact people about their job, using only the data you need.",
            "<b>Transparency.</b> When data was not collected from the person, Article 14 requires privacy information, at the latest in the first communication.",
            "<b>The right to object.</b> Under Article 21(3), an objection to direct marketing is absolute: stop, and suppress the contact.",
        ])),
        ("Country by country", EU_RULES_TABLE + "<p>Rules for other countries, including Ireland, Belgium, Spain, Italy, Sweden, Norway and Finland, differ again; check each before launch.</p>"),
        ("A practical checklist", ol([
            "Decide the countries first, and check each one's email rule.",
            "Where email needs consent, lead with LinkedIn, introductions, partners and events.",
            "Write a legitimate-interest assessment and keep it on file.",
            "Target by role, so every message is relevant to the recipient's job.",
            "Identify yourself clearly, link to your privacy notice and include a one-step opt-out.",
            "Suppress every objection across all campaigns, permanently.",
            "Send from separate, authenticated domains (see our <a href=\"/guides/cold-email-deliverability/\">deliverability guide</a>).",
        ])),
        ("Want it run for you?", "<p>GTM Managers runs <a href=\"/b2b-lead-generation-europe/\">GDPR-compliant lead generation across Europe</a> and the <a href=\"/b2b-lead-generation-uk/\">UK</a>, choosing the channel per country.</p>"),
    ],
    faq=[
        ("Is B2B cold email legal under GDPR?", "GDPR allows it when you have a lawful basis, usually legitimate interest, contact people about their role, provide privacy information and honour objections. Separately, national ePrivacy laws decide whether email needs prior consent."),
        ("Do I need consent to cold email businesses in the UK?", "Not for corporate subscribers such as limited companies and LLPs, under PECR, provided you identify yourself and offer an opt-out. Sole traders and some partnerships need prior consent."),
        ("Is cold email allowed in Germany?", "For advertising, generally no. The UWG requires prior express consent for advertising email, and it applies to businesses too. Use LinkedIn, introductions, partners and events instead."),
        ("Is B2B cold email allowed in France?", "Yes, when the message is relevant to the recipient's profession, the sender is identified and opting out is easy, according to CNIL guidance."),
        ("Is LinkedIn outreach covered by GDPR?", "GDPR still applies to the personal data you process, but LinkedIn messages are not regulated as email marketing in the same way, which is why LinkedIn is the usual first channel in countries that require consent for email."),
    ],
    service="GDPR-compliant B2B outreach", area=["Europe", "European Union", "United Kingdom", "Germany", "France", "Netherlands", "Austria", "Denmark"],
    related=["b2b-lead-generation-europe", "europe-market-entry", "germany-market-entry", "b2b-lead-generation-uk"],
    note=LEGAL_NOTE,
)

page(
    slug="guides/cold-email-deliverability", group="Guides", nav="Cold email deliverability: sender rules",
    title="Cold Email Deliverability 2026: Google, Yahoo, Microsoft",
    desc="What Gmail, Yahoo and Outlook require from senders: SPF, DKIM, DMARC, one-click unsubscribe and spam-rate limits, plus how to set up cold email domains safely.",
    keywords="cold email deliverability, Gmail sender requirements, Yahoo sender requirements, Microsoft Outlook sender requirements, SPF DKIM DMARC cold email, cold email domain setup, email warmup, spam rate 0.3%",
    eyebrow="Guide",
    h1='Cold email deliverability: the rules <span class="serif">inboxes enforce.</span>',
    answer="To reach the inbox in 2026, authenticate every sending domain with SPF, DKIM and DMARC, keep spam complaints below Google's 0.3% limit, honour unsubscribes quickly, and send modest volumes from separate, warmed domains. Google and Yahoo have enforced these rules for bulk senders since 2024, and Microsoft Outlook since 2025.",
    sections=[
        ("What the big inbox providers require", table(["Provider", "Applies from", "Key requirements"], [
            ["Google (Gmail)", "February 2024", "All senders: SPF or DKIM, valid reverse DNS, TLS, spam rate under 0.3%. Bulk senders (5,000+ messages a day to Gmail): SPF and DKIM, DMARC, aligned From domain, one-click unsubscribe for marketing mail."],
            ["Yahoo", "February 2024", "Similar to Google: authentication, DMARC for bulk senders, low complaint rates and easy unsubscribe."],
            ["Microsoft (Outlook.com, Hotmail, Live)", "May 2025", "High-volume senders (5,000+ messages a day): SPF, DKIM and DMARC (at least p=none, aligned); non-compliant mail is filtered and can be rejected."]])
            + "<p>Cold email programs rarely hit bulk volumes from a single domain, but meeting the bulk rules anyway is the safest standard.</p>"),
        ("How we set up cold email infrastructure", ol([
            "Buy separate sending domains so your primary domain never sends cold email.",
            "Configure SPF, DKIM and DMARC on each, plus a custom tracking domain if tracking is used.",
            "Warm mailboxes gradually before any campaign.",
            "Verify every contact to keep bounces low.",
            "Keep daily volume per mailbox modest and send in the recipient's working hours.",
            "Write plain, relevant messages: complaints, not keywords, are what hurt deliverability.",
            "Process opt-outs and bounces on every campaign.",
        ])),
        ("Rules are not only technical", "<p>Inbox rules sit alongside the law: CAN-SPAM in the US, and PECR, GDPR and national ePrivacy laws in the UK and Europe. See <a href=\"/guides/gdpr-cold-email/\">Is cold email legal under GDPR?</a></p>"),
        ("Want it run for you?", "<p>Check your own domain first with the free <a href=\"/free-tools/cold-email-domain-checker/\">cold email domain checker</a>. Deliverability is built into our <a href=\"/cold-email-agency/\">cold email service</a>, for the <a href=\"/b2b-lead-generation-usa/\">US</a>, <a href=\"/b2b-lead-generation-uk/\">UK</a> and <a href=\"/b2b-lead-generation-europe/\">Europe</a>.</p>"),
    ],
    faq=[
        ("What is the spam rate limit for Gmail?", "Google asks senders to keep the spam rate reported in Postmaster Tools below 0.3%, and recommends staying under 0.1%."),
        ("Do I need DMARC for cold email?", "Google, Yahoo and Microsoft require DMARC for bulk senders, and it is good practice for every sending domain. A policy of p=none is the minimum."),
        ("Should I send cold email from my main domain?", "No. Use separate domains created and warmed for outreach, so your primary domain's reputation, and your transactional and team email, are never at risk."),
        ("How many cold emails can I send per day?", "There is no single safe number. Keep volume per mailbox modest, spread sending across warmed mailboxes and domains, and watch complaint and bounce rates closely."),
    ],
    service="Cold email deliverability",
    related=["cold-email-agency", "guides/gdpr-cold-email", "b2b-lead-generation-usa", "vs/smartlead"],
)

# Cross-link existing pages to the new regional pages
for _p in PAGES:
    if _p["slug"] == "us-market-entry":
        _p["related"] = ["b2b-lead-generation-usa", "uk-market-entry", "europe-market-entry", "guides/cold-email-deliverability"]
    elif _p["slug"] == "uk-market-entry":
        _p["related"] = ["b2b-lead-generation-uk", "europe-market-entry", "us-market-entry", "guides/gdpr-cold-email"]
    elif _p["slug"] == "cold-email-agency":
        _p["related"] = ["guides/cold-email-deliverability", "guides/gdpr-cold-email", "linkedin-outreach-agency", "b2b-lead-generation-agency"]

# ---------- "GTM manager" / "GTM strategy" intent pages (added 2026-12-05) ----------
page(
    slug="hire-a-gtm-manager", group="Services", nav="Hire a GTM manager",
    title="Hire a GTM Manager: Fractional & Outsourced | GTM Managers",
    desc="Hire a senior GTM manager without a full-time hire: a fractional go-to-market manager who runs outbound, LinkedIn and AI search and books qualified calls.",
    keywords="hire a GTM manager, GTM manager, fractional GTM manager, outsourced GTM manager, go-to-market manager, fractional head of growth, GTM lead, interim GTM manager, GTM managers",
    eyebrow="Hire a GTM manager",
    h1='Hire a senior GTM manager, <span class="serif">without the hire.</span>',
    answer="GTM Managers gives you a named senior go-to-market manager on a fractional, outsourced basis. Your GTM manager defines the buyer and market, then runs outbound email, LinkedIn, buying signals and AI search for you, handles replies and books qualified calls in the US, UK, Europe, Japan or the Middle East. You get the role's output without recruiting, ramp time or a full-time salary.",
    sections=[
        ("What your GTM manager does", ul([
            "<b>Defines the ideal customer profile</b>: roles, company types, regions, buying signals and what counts as qualified.",
            "<b>Sharpens positioning and messaging</b> for each audience and market.",
            "<b>Chooses and runs the channels</b>: outbound email, LinkedIn, buying signals and AI search.",
            "<b>Owns the pipeline</b>: replies routed daily, meetings booked, every conversation in your CRM.",
            "<b>Reports and iterates</b>: a weekly pipeline review and a monthly strategy call on markets, channels and the next campaign.",
        ])),
        ("Fractional GTM manager vs full-time hire", table(["", "GTM Managers (fractional)", "Full-time GTM manager"], [
            ["Time to start", "Weeks", "Recruiting plus notice period and ramp"],
            ["What you get", "A senior manager plus a team that executes", "One person who still needs tools, data and people"],
            ["Channels and infrastructure", "Included and run for you", "To be bought and built"],
            ["Market playbooks", "US, UK, Europe, Japan and Middle East", "Depends on the hire"],
            ["Commitment", "Scale up, down or change markets", "Fixed headcount"],
            ["Measured on", "Qualified booked calls", "Usually activity and targets"]])),
        ("Who hires a GTM manager from us", ul([
            "Founders who have a working product and need a repeatable route to buyers.",
            "B2B software and AI companies without a sales development team, or with one at capacity.",
            "Companies entering a new market such as the <a href=\"/us-market-entry/\">US</a>, <a href=\"/uk-market-entry/\">UK</a> or <a href=\"/europe-market-entry/\">Europe</a>.",
            "Manufacturers, exporters and services firms that want pipeline beyond referrals.",
        ])),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP),
    ],
    faq=[
        ("What is a fractional GTM manager?", "A fractional GTM manager is a senior go-to-market lead who works with your company part-time or as an outsourced service, rather than as a full-time employee. They define the buyer, choose channels and run the work that turns outreach into pipeline."),
        ("How much does it cost to hire a GTM manager?", "A full-time hire means salary, recruiting, tools and data before results. A fractional GTM manager from GTM Managers includes the people, process and channels in one engagement. Book a call and we will scope it for your market and goals."),
        ("Is GTM Managers a staffing agency?", "No. We do not place employees. We provide a named senior GTM manager and a team who run your go-to-market for you and are measured on qualified booked calls."),
        ("When should a startup hire a GTM manager?", "Once the product works for at least a few customers and the founder can no longer be the only source of pipeline. Many companies start with a fractional GTM manager to prove the channel, then hire in-house."),
    ],
    service="Fractional GTM manager",
    related=["go-to-market-agency", "guides/what-is-a-gtm-manager", "guides/go-to-market-strategy", "vs/in-house-sdr-team"],
)

page(
    slug="guides/what-is-a-gtm-manager", group="Guides", nav="How to become a GTM manager", modified="2026-12-08",
    title="How to Become a GTM Manager: Skills, Career Path and Jobs",
    desc="How to become a GTM (go-to-market) manager: the skills the role needs, a five-step career path, the roles people move from, and how to land a GTM job.",
    keywords="how to become a GTM manager, GTM manager career, GTM manager skills, GTM career path, how to get a job in GTM, go-to-market manager career, what is a GTM position, GTM jobs",
    eyebrow="Career guide",
    h1='How to become a GTM <span class="serif">manager.</span>',
    answer="To become a GTM (go-to-market) manager, start in a customer-facing role such as sales development, sales or customer success, learn ICP, positioning and funnel metrics, then own a launch or run real outbound that books meetings. Results you can show matter more than titles. For what the role is, see the <a href=\"/gtm-manager/\">GTM manager</a> pillar page.",
    sections=[
        ("Skills the role needs", ul([
            "Customer understanding: talking to buyers and turning what they say into messaging.",
            "Channel execution: knowing how outbound, LinkedIn and content actually produce meetings.",
            "Analytical thinking: reading funnel data and deciding what to change.",
            "Communication and project management across teams.",
            "Market knowledge, for example how buyers in the US, UK, Europe, Japan or the Middle East decide.",
        ])),
        ("How to become a GTM manager", ol([
            "Start in a customer-facing role such as sales development, sales, customer success or pre-sales, to learn how buyers really decide.",
            "Learn the building blocks: ICP, positioning, pricing, growth motions (product-led, sales-led, marketing-led) and funnel metrics.",
            "Own a launch: a feature rollout, a campaign or a new market, from plan to measured result.",
            "Run real outbound: build a list, write the messages, handle replies and book meetings. Few skills are more valued.",
            "Write up what you did and what it produced; results are the portfolio.",
        ])),
        ("Roles people move into GTM from", table(["Starting role", "What it teaches", "Gap to close"], [
            ["SDR / BDR", "Prospecting, messaging, objection handling", "Strategy, positioning and cross-team planning"],
            ["Account executive", "How buyers decide and sign", "Channel building and top-of-funnel"],
            ["Product marketing", "Positioning, launches, enablement", "Running outbound and owning pipeline"],
            ["Growth / demand gen", "Channels, testing, metrics", "Sales-led motions and buyer conversations"],
            ["Customer success", "Why customers stay and expand", "New-market targeting and outbound"]])
            + "<p>How the GTM manager role compares with product marketing and sales manager roles is covered on the <a href=\"/gtm-manager/\">GTM manager page</a>.</p>"),
        ("Need a GTM manager rather than wanting to become one?", "<p>If you are a company that wants go-to-market done, you can <a href=\"/hire-a-gtm-manager/\">hire a fractional GTM manager</a> from GTM Managers. We run the work and book qualified calls. See also our <a href=\"/guides/go-to-market-strategy/\">go-to-market strategy guide</a>.</p>"),
    ],
    faq=[
        ("How long does it take to become a GTM manager?", "There is no fixed path. Most GTM managers have several years in sales, marketing or growth roles first, plus at least one launch or channel they built and measured themselves."),
        ("What is a GTM position?", "A GTM position is any role focused on taking a product to market, such as GTM manager, GTM strategist, GTM engineer or go-to-market lead. These roles sit between product, marketing and sales."),
        ("How do I get a job in GTM?", "Most people move into GTM from sales development, sales, product marketing, growth or customer success. Owning a launch or running real outbound that produced meetings is the strongest evidence for a GTM role."),
        ("Who is responsible for GTM strategy?", "Usually a GTM manager, head of growth or chief revenue officer, working with product, marketing and sales leaders. In startups it is often the founder until a GTM manager is hired or outsourced."),
        ("Can I outsource the GTM manager role?", "Yes. A fractional or outsourced GTM manager, such as GTM Managers provides, runs the go-to-market work for you without a full-time hire."),
    ],
    service="Fractional GTM manager",
    related=["gtm-manager", "guides/gtm-manager-job-description", "guides/what-is-a-gtm-engineer", "guides/fractional-vs-full-time-gtm-manager"],
)

page(
    slug="guides/go-to-market-strategy", group="Guides", nav="How to build a go-to-market strategy",
    title="Go-To-Market (GTM) Strategy for Your Company, With Examples",
    desc="How to build a B2B go-to-market (GTM) strategy in seven steps, with a worked example, the common GTM motions and the mistakes that stall pipeline.",
    keywords="go-to-market strategy, GTM strategy, GTM strategy example, B2B go-to-market strategy, how to build a GTM strategy, GTM framework, go-to-market plan, what are good GTM strategies, GTM plan template",
    eyebrow="Guide",
    h1='How to build a go-to-market <span class="serif">strategy.</span>',
    answer="A go-to-market (GTM) strategy is the plan for bringing a product to the buyers who will pay for it. For B2B, it means choosing a market and ideal customer, writing positioning that buyer cares about, picking one or two channels, launching, and measuring pipeline weekly. Start narrow, prove one channel in one market, then expand.",
    sections=[
        ("What a go-to-market strategy includes", table(["Component", "The question it answers", "Go deeper"], [
            ["Target market and ICP", "Who has the most urgent problem we solve and can buy soon?", "<a href=\"/guides/ideal-customer-profile/\">Ideal customer profile</a>"],
            ["Value proposition and positioning", "What problem do we fix, and why us rather than the alternatives?", "<a href=\"/guides/cold-email-copywriting/\">Messaging that gets replies</a>"],
            ["Pricing and packaging", "What do we charge, how do we bill, and what makes buyers upgrade?", "Set per product; test with first buyers"],
            ["Sales and distribution channels", "How do buyers discover, evaluate and buy: self-serve, sales, partners or a marketplace?", "<a href=\"/guides/types-of-go-to-market-strategy/\">8 GTM motions</a>"],
            ["Owners and metrics", "Who leads each part, and which numbers show it is working?", "<a href=\"/guides/go-to-market-team/\">GTM team</a>, <a href=\"/guides/gtm-metrics/\">GTM metrics</a>"]])
            + "<p>A GTM strategy is cross-functional and tied to one launch or market move, unlike an ongoing marketing strategy. See <a href=\"/guides/go-to-market-vs-marketing-strategy/\">go-to-market vs marketing strategy</a>.</p>"),
        ("The seven steps", ol([
            "<b>Pick the market.</b> One country or region first: the US, the UK, a European country, Japan or the Middle East. Each buys differently.",
            "<b>Define the ideal customer profile.</b> Company type, size, roles that sign, and the buying signals that show a need now.",
            "<b>Write the positioning.</b> The problem, the outcome, the proof, and why you rather than the alternatives.",
            "<b>Choose the motion.</b> Sales-led, product-led or marketing-led, or a mix.",
            "<b>Choose one or two channels.</b> For most B2B products: outbound email and LinkedIn, then AI search and partners.",
            "<b>Launch and handle replies.</b> Book meetings, log every conversation, learn what buyers say.",
            "<b>Measure and scale.</b> Review pipeline weekly; double down on what books qualified calls, then add the next channel or market.",
        ])),
        ("GTM motions compared", table(["Motion", "How buyers arrive", "Works best for"], [
            ["Sales-led", "Outbound, meetings and demos", "Higher-value B2B deals with several decision-makers"],
            ["Product-led", "Free trial or freemium, self-serve upgrade", "Products a single user can adopt and see value from quickly"],
            ["Marketing-led", "Content, search, events and inbound", "Categories buyers already search for"]])
            + "<p>Most B2B companies combine them: product-led for small accounts, sales-led outbound for larger ones. See all <a href=\"/guides/types-of-go-to-market-strategy/\">8 types of GTM strategy</a> and the <a href=\"/guides/gtm-metrics/\">GTM metrics</a> to track.</p>"),
        ("Build yours in two minutes", "<p>Use the free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a>: answer nine questions and get a one-page go-to-market plan for your company, with channels, a 90-day plan and metrics.</p>"),
        ("A worked example", "<p>A European B2B software company wants US customers. <b>Market</b>: the US. <b>ICP</b>: heads of operations at 200-2,000 person logistics companies, triggered by new leadership or hiring for operations roles. <b>Positioning</b>: one concrete outcome with proof from European customers. <b>Channels</b>: short outcome-first email from separate warmed domains, plus LinkedIn from the founder's profile. <b>Measure</b>: replies, qualified calls and pipeline each week; refine messages and lists; add AI-search comparison pages once the first calls show which questions buyers ask. See <a href=\"/us-market-entry/\">US market entry</a>.</p>"),
        ("GTM strategy examples by company type", table(["Company type", "Market and buyer", "Motion and first channels", "First proof point"], [
            ["B2B SaaS startup", "One country; a specific role at companies of one size band", "Sales-led: founder LinkedIn + outbound email", "10 discovery calls with the target role"],
            ["Manufacturer or exporter", "One export country; procurement and engineering leads", "Partner- and distributor-led, plus outbound to importers", "First distributor or pilot order"],
            ["IT or professional services firm", "Mid-size companies with a trigger such as a new CIO", "Senior-to-senior outreach and warm introductions", "Three qualified conversations a month"],
            ["AI product company", "Teams actively evaluating AI; one use case", "Outbound with a concrete use case + comparison pages for AI search", "Pilot with a named customer"],
            ["Enterprise entering a new region", "Named accounts in one region", "Account-based outreach + local partners and events", "Meetings with three target accounts"]])
            + "<p>These are illustrative patterns, not client results. See <a href=\"/lead-generation-for-saas/\">SaaS</a>, <a href=\"/lead-generation-for-manufacturers/\">manufacturers</a> and <a href=\"/enterprise-lead-generation/\">enterprise</a> for more detail.</p>"),
        ("GTM tools by category", table(["Category", "What it does", "Well-known examples"], [
            ["CRM", "Stores accounts, contacts, deals and pipeline", "HubSpot, Salesforce, Pipedrive"],
            ["Contact data", "Finds companies and contacts", "Apollo.io, Cognism, ZoomInfo"],
            ["Enrichment and workflows", "Adds data and research to lists", "Clay"],
            ["Cold email sending", "Sends sequences from many mailboxes", "Smartlead, Instantly, lemlist"],
            ["LinkedIn", "Prospecting and outreach on LinkedIn", "LinkedIn Sales Navigator"],
            ["Planning and collaboration", "GTM plans, launches and tasks", "Asana, Notion, Miro"]])
            + "<p>Tools do not make a GTM strategy; the market, buyer, message and follow-through do. Compare tools with a done-for-you service: <a href=\"/vs/apollo/\">Apollo</a>, <a href=\"/vs/clay/\">Clay</a>, <a href=\"/vs/smartlead/\">Smartlead</a>.</p>"),
        ("Common mistakes", ul([
            "Targeting 'everyone' or 'Europe' instead of one market and buyer.",
            "Too many channels at once, none done well.",
            "Measuring opens and clicks instead of qualified conversations.",
            "Sending cold email from the main company domain.",
            "Copying one market's playbook into another; see <a href=\"/guides/gdpr-cold-email/\">European email rules</a>.",
        ])),
        ("Want it run for you?", "<p>GTM Managers is a <a href=\"/go-to-market-agency/\">go-to-market agency</a>: a <a href=\"/hire-a-gtm-manager/\">senior GTM manager</a> builds and runs this plan for you and books qualified calls.</p>"),
    ],
    faq=[
        ("What is a GTM strategy?", "A GTM strategy is the plan for how a product reaches the buyers who will pay for it: which market, which customer, what message, which channels and how success is measured."),
        ("What does go-to-market mean?", "Go-to-market means bringing a product to the buyers who will pay for it. It is used for a new product launch, entering a new market, or changing how a company sells, and it coordinates product, marketing, sales and operations."),
        ("What are the key components of a go-to-market strategy?", "Five building blocks: the target market and ideal customer profile, the value proposition and positioning, pricing and packaging, sales and distribution channels, and the owners and metrics that show whether it works."),
        ("What is the difference between a GTM strategy and a marketing strategy?", "A GTM strategy is a cross-functional plan for one launch or market move. A marketing strategy is the ongoing plan for brand and demand across the business. See <a href=\"/guides/go-to-market-vs-marketing-strategy/\">GTM vs marketing</a>."),
        ("What are good GTM strategies for B2B?", "Starting with one market and one well-defined buyer; leading with a concrete outcome and proof; running outbound email and LinkedIn timed by buying signals; publishing comparison and answer pages buyers and AI assistants find; and measuring qualified meetings weekly."),
        ("What is GTM in a company?", "In a company, GTM (go-to-market) is the plan and work that take a product to the customers who will pay for it: market, ideal customer, positioning, pricing, channels, sales process and launch."),
        ("What are the top GTM tools?", "Most B2B GTM stacks combine a CRM (HubSpot or Salesforce), contact data (Apollo.io or Cognism), enrichment (Clay), cold email sending (Smartlead, Instantly or lemlist), LinkedIn Sales Navigator, and a planning tool such as Asana or Notion."),
        ("How do I make a GTM strategy for my company?", "Pick one market and one buyer, write positioning with proof, choose one or two channels, launch, and review qualified meetings weekly. The free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a> drafts it for you."),
        ("What should a GTM plan include?", "Target market, ideal customer profile, positioning, pricing, GTM motion, channels, launch timeline, owners and the metrics you will review."),
        ("How long does it take to see results from a GTM strategy?", "Outbound usually produces first conversations within weeks of launch once infrastructure is ready; search and AI-search results build over months."),
    ],
    service="Go-to-market strategy and execution",
    related=["gtm-manager", "hire-a-gtm-manager", "go-to-market-agency", "guides/what-is-gtm"],
)

page(
    slug="guides/what-is-gtm", group="Guides", nav="What does GTM mean?",
    title="What Does GTM Mean? Go-To-Market in Sales and Marketing",
    desc="GTM means go-to-market: the plan and work that take a product to its buyers. What GTM means in sales and marketing, and how it differs from Google Tag Manager.",
    keywords="what does GTM mean, GTM meaning, what is GTM in sales, GTM in marketing, GTM full form, go-to-market meaning, GTM business, GTM vs Google Tag Manager",
    eyebrow="Guide",
    h1='What does GTM <span class="serif">mean?</span>',
    answer="GTM stands for go-to-market. In sales and marketing, it means the plan and day-to-day work that take a product to the people who buy it: choosing the market and customer, positioning, channels, pricing, sales and launch. A GTM strategy is that plan; a GTM manager or GTM agency runs it. In web analytics, GTM can also mean Google Tag Manager.",
    sections=[
        ("GTM in sales", "<p>In sales, GTM covers how deals are created: who the team targets, how prospects are reached through outbound email, LinkedIn, calls or partners, and how meetings turn into pipeline. Terms you will hear include GTM team, GTM motion and GTM engineer.</p>"),
        ("GTM in marketing", "<p>In marketing, GTM covers positioning, messaging, launches, content and demand generation: making sure the right buyers hear about the product and understand why it matters.</p>"),
        ("Common GTM terms", table(["Term", "Meaning"], [
            ["GTM strategy", "The plan for reaching and winning buyers (<a href=\"/guides/go-to-market-strategy/\">guide</a>)"],
            ["GTM manager", "The person who plans and runs it (<a href=\"/gtm-manager/\">GTM manager</a>)"],
            ["GTM motion", "Sales-led, product-led or marketing-led route to revenue (<a href=\"/guides/types-of-go-to-market-strategy/\">all 8 types</a>)"],
            ["GTM engineer", "A technical role building data and automation for outbound (<a href=\"/guides/what-is-a-gtm-engineer/\">guide</a>)"],
            ["GTM agency", "An outside team that runs go-to-market for a company (<a href=\"/go-to-market-agency/\">example</a>)"],
            ["ICP", "Ideal customer profile: the companies and roles a GTM plan targets"],
            ["GTM team", "The people who run go-to-market across marketing, sales and customer success (<a href=\"/guides/go-to-market-team/\">guide</a>)"],
            ["RTM", "Route to market: the distribution path, such as direct, distributors or marketplaces (<a href=\"/guides/go-to-market-vs-marketing-strategy/\">GTM vs RTM</a>)"]])),
        ("GTM in software and tech companies", "<p>In software and tech companies, GTM means go-to-market for a software product: which customers to target, how the product is priced and packaged, whether growth is sales-led or product-led, and how outbound, content and partners create pipeline. Tech companies often have dedicated GTM roles such as <a href=\"/gtm-manager/\">GTM manager</a>, GTM engineer and GTM operations. In web development, GTM can instead mean Google Tag Manager.</p>"),
        ("GTM vs Google Tag Manager", "<p>Google Tag Manager, also abbreviated GTM, is a free Google tool for adding tracking tags to a website. It is unrelated to go-to-market. If you meant the tracking tool, see Google's own documentation.</p>"),
    ],
    faq=[
        ("What is the full form of GTM?", "In business, GTM stands for go-to-market. In web analytics it can also stand for Google Tag Manager."),
        ("What does 'to go to market' mean?", "To go to market means to launch a product and start selling it, for the first time or in a new market. With hyphens, go-to-market describes the plan and teams behind that launch, as in go-to-market strategy."),
        ("What does a go-to-market do?", "Go-to-market work takes a product to buyers: choosing the market and customer, positioning and pricing the product, creating demand, selling and measuring results. It is done by a <a href=\"/guides/go-to-market-team/\">go-to-market team</a>."),
        ("What is GTM vs sales?", "GTM is the whole plan for reaching buyers, including market, positioning, pricing and channels. Sales is the part that wins deals inside that plan. See <a href=\"/guides/go-to-market-vs-marketing-strategy/\">GTM vs marketing, sales and RTM</a>."),
        ("What is GTM in sales?", "GTM in sales is the way a company finds, reaches and wins customers: target accounts, outreach channels, sales process and pipeline."),
        ("What is a GTM team?", "The people responsible for taking a product to market, typically spanning marketing, sales, sales development, customer success and revenue operations."),
        ("What is GTM in software?", "In a software business, GTM is go-to-market: how a software product is targeted, priced, positioned and sold. In web development, GTM usually means Google Tag Manager, a tool for adding tracking tags to websites."),
        ("Which company is GTM?", "GTM is an abbreviation, not one company. It usually means go-to-market, and several companies use it in their name. GTM Managers (gtmmanagers.com) is a go-to-market and B2B lead generation agency."),
        ("What is a GTM role?", "A GTM role is a job focused on taking a product to market, such as GTM manager, GTM engineer, GTM operations or go-to-market lead. These roles sit between product, marketing and sales and are measured on pipeline and revenue."),
    ],
    related=["gtm-manager", "guides/go-to-market-strategy", "gtm-as-a-service", "go-to-market-agency"],
)

# ---------- "gtm manager" query cluster (round 6, 2026-12-07) ----------
# Google treats the bare query "gtm manager" as Google Tag Manager. These pages target the
# go-to-market side of that results page: People Also Ask and "People also search for" queries.
page(
    slug="gtm-manager", group="Guides", nav="GTM manager (go-to-market manager)",
    published="2026-12-07", modified="2026-12-08",
    title="GTM Manager: Meaning, Role, Skills and Full Form (Go-To-Market)",
    desc="GTM manager means go-to-market manager: the person who takes a product to its buyers. Role, full form, duties, jobs, and how it differs from Google Tag Manager.",
    keywords="GTM manager, what is a GTM manager, GTM manager meaning, GTM manager role, GTM manager responsibilities, GTM manager skills, GTM manager full form, go-to-market manager, GTM manager jobs, GTM manager vs product marketing manager, GTM manager vs Google Tag Manager, GTM managers",
    eyebrow="GTM manager",
    h1='What is a GTM manager? <span class="serif">The go-to-market role, explained.</span>',
    answer="A GTM manager is a go-to-market manager: the person who plans and runs how a product reaches its buyers and becomes revenue. They choose the market and ideal customer, shape the message, run channels such as outbound email and LinkedIn, and own pipeline. GTM manager is a job title; Google Tag Manager is an unrelated Google tracking tool that shares the abbreviation.",
    sections=[
        ("Two meanings of \"GTM manager\"", table(["", "GTM manager (go-to-market)", "Google Tag Manager (GTM)"], [
            ["What it is", "A job role or outsourced service (some go-to-market software products also use the name)", "A free software tool from Google"],
            ["What it does", "Takes a product to market and builds sales pipeline", "Adds and manages tracking tags on websites and apps"],
            ["Who uses it", "B2B companies, startups and enterprises launching products or entering new markets", "Marketers and analysts setting up web analytics and conversion tracking"],
            ["Typical words around it", "ICP, positioning, outbound, pipeline, launch", "Tags, triggers, variables, containers, data layer"],
            ["Where to go", "This page", "Google's own Tag Manager help pages"]])),
        ("GTM manager full form", "<p><b>GTM manager</b> stands for <b>go-to-market manager</b>. You will also see go-to-market lead, GTM lead, GTM strategist and head of GTM for similar roles. The plural, <b>GTM Managers</b>, is also the name of this agency, which provides <a href=\"/hire-a-gtm-manager/\">fractional GTM managers</a> to companies.</p>"),
        ("The GTM manager role in one list", ul([
            "<b>Market and buyer</b>: which country, which companies, which roles sign.",
            "<b>Positioning</b>: the problem, the outcome, the proof and why this product over the alternatives.",
            "<b>Channels</b>: outbound email, LinkedIn, partners, events, content and AI search.",
            "<b>Launch</b>: coordinating product, marketing, sales and customer success on one plan.",
            "<b>Pipeline</b>: qualified meetings, conversion and revenue, reviewed weekly.",
        ])),
        ("Skills a GTM manager needs", ul([
            "<b>Customer understanding</b>: talking to buyers and turning what they say into targeting and messaging.",
            "<b>Channel execution</b>: knowing how outbound email, LinkedIn, partners and content actually produce meetings.",
            "<b>Analytical thinking</b>: reading funnel data weekly and deciding what to change.",
            "<b>Cross-team leadership</b>: getting product, marketing and sales behind one plan.",
            "<b>Market knowledge</b>: how buyers in the US, UK, Europe, Japan or the Middle East decide.",
        ]) + "<p>Want to move into the role? See <a href=\"/guides/what-is-a-gtm-manager/\">how to become a GTM manager</a>.</p>"),
        ("GTM manager vs product marketing manager vs sales manager", table(["Role", "Main focus", "Measured on"], [
            ["GTM manager", "The whole route to revenue: market, buyer, channels, launch and pipeline", "Pipeline and revenue from new markets or products"],
            ["Product marketing manager", "Positioning, messaging, launches and sales enablement", "Adoption, win rates, launch results"],
            ["Sales manager", "Running the sales team and closing deals", "Closed revenue and quota"],
            ["GTM engineer", "Data, enrichment and automation behind outbound", "List quality, signal coverage, system reliability"]])),
        ("GTM manager jobs", "<p>GTM manager roles are usually advertised as GTM manager, go-to-market manager, GTM lead, GTM strategist or GTM engineer, mostly at B2B software, AI and technology companies. Search job boards with several of these titles, not only one. For what these jobs typically ask for, see the <a href=\"/guides/gtm-manager-job-description/\">GTM manager job description</a>; for the technical variant, see <a href=\"/guides/what-is-a-gtm-engineer/\">what a GTM engineer does</a>.</p>"),
        ("Hiring a GTM manager vs outsourcing one", table(["", "Full-time hire", "Fractional / outsourced (GTM Managers)"], [
            ["Who does the work", "One person, who then needs tools, data and often SDRs", "A named senior GTM manager plus a team that runs the channels"],
            ["Time to first campaign", "After recruiting and onboarding", "After the buyer is defined and sending infrastructure is warmed"],
            ["What you own", "The hire's output", "All domains, mailboxes, lists, leads and CRM records"],
            ["Measured on", "Whatever the role is set up to own", "Qualified booked calls"]])
            + "<p>See <a href=\"/hire-a-gtm-manager/\">hire a GTM manager</a> or <a href=\"#contact\">book a 30-minute GTM call</a>.</p>"),
        ("Everything about GTM managers", table(["If you want to…", "Read"], [
            ["Become a GTM manager", "<a href=\"/guides/what-is-a-gtm-manager/\">How to become a GTM manager</a>"],
            ["Write a job ad or hire one", "<a href=\"/guides/gtm-manager-job-description/\">GTM manager job description</a>"],
            ["Decide fractional or full-time", "<a href=\"/guides/fractional-vs-full-time-gtm-manager/\">Fractional vs full-time GTM manager</a>"],
            ["Understand the technical role", "<a href=\"/guides/what-is-a-gtm-engineer/\">What is a GTM engineer?</a>"],
            ["Get a GTM manager without hiring", "<a href=\"/hire-a-gtm-manager/\">Hire a fractional GTM manager</a> or <a href=\"/gtm-as-a-service/\">GTM as a service</a>"],
            ["Understand go-to-market itself", "<a href=\"/guides/what-is-gtm/\">What does GTM mean?</a> and <a href=\"/guides/go-to-market-strategy/\">GTM strategy</a>"]])),
    ],
    faq=[
        ("What is a GTM manager?", "A GTM manager is a go-to-market manager: the person responsible for taking a product to its buyers, from choosing the market and ideal customer to positioning, channels, launch and pipeline."),
        ("What is the full form of GTM manager?", "Go-to-market manager. In web analytics, GTM can also stand for Google Tag Manager, a Google tracking tool, which is unrelated to the job title."),
        ("Is a GTM manager the same as Google Tag Manager?", "No. A GTM manager is a person who runs go-to-market. Google Tag Manager is free Google software for managing tracking tags on websites."),
        ("What does a GTM manager do?", "A GTM manager decides which market and buyers to target, shapes the positioning, runs channels such as outbound email and LinkedIn, coordinates product, marketing and sales on launches, and owns the pipeline that results."),
        ("What is a GTM role in tech?", "In tech companies, GTM roles take software products to market. The main ones are GTM manager (strategy and pipeline), GTM engineer (data and automation) and GTM operations (tools and process)."),
        ("What skills does a GTM manager need?", "Customer understanding, hands-on channel execution such as outbound and LinkedIn, analytical thinking about funnel data, cross-team leadership and knowledge of how buyers in the target market decide."),
        ("What is the difference between a GTM manager and a product marketing manager?", "A product marketing manager owns positioning, messaging and launches. A GTM manager owns the whole route to revenue, including channels and pipeline, and is measured on pipeline and revenue."),
        ("What does a GTM manager do day to day?", "Reviews pipeline and campaign results, talks to buyers and sales, refines targeting and messaging, plans launches and coordinates product, marketing and sales on one plan."),
        ("Where can I find GTM manager jobs?", "On general job boards and LinkedIn, searching for GTM manager, go-to-market manager, GTM lead, GTM strategist and GTM engineer. Most openings are at B2B software, AI and technology companies."),
        ("Can a company hire a GTM manager part-time?", "Yes. A fractional GTM manager works part-time or as an outsourced service. GTM Managers provides a named senior GTM manager and a team who run outbound, LinkedIn and AI search and book qualified calls."),
    ],
    service="Fractional GTM manager",
    related=["hire-a-gtm-manager", "guides/what-is-a-gtm-manager", "guides/gtm-manager-job-description", "gtm-as-a-service"],
)

page(
    slug="guides/gtm-manager-job-description", group="Guides", nav="GTM manager job description",
    published="2026-12-07",
    title="GTM (Go-To-Market) Manager Job Description and Duties",
    desc="A GTM (go-to-market) manager job description template: role summary, responsibilities, requirements, interview questions and the metrics the role is measured on.",
    keywords="GTM manager job description, go-to-market manager job description, GTM manager responsibilities, GTM manager requirements, GTM manager role, GTM manager jobs, GTM manager interview questions, GTM lead job description",
    eyebrow="Guide",
    h1='GTM manager job <span class="serif">description.</span>',
    answer="A GTM manager job description usually asks for someone who owns the route to revenue for a product or market: defining the ideal customer, positioning, choosing and running channels, coordinating product, marketing and sales, and reporting pipeline. Typical requirements are several years in sales, sales development, product marketing or growth, plus proof of a launch or outbound program that produced meetings.",
    sections=[
        ("Role summary (template)", "<p><i>We are looking for a GTM manager to own how [product] reaches [buyer] in [market]. You will define who we sell to and why they buy, launch and run the channels that create qualified pipeline, and work with product, marketing and sales so every team works from one plan. You report to [founder / head of revenue] and are measured on qualified pipeline.</i></p>"),
        ("Responsibilities", ul([
            "Define and maintain the ideal customer profile, buyer personas and buying signals.",
            "Write positioning and messaging with product marketing; test it with real buyers.",
            "Plan and run go-to-market for launches, new segments and new countries.",
            "Own one or more pipeline channels, often outbound email and LinkedIn, from list to booked meeting.",
            "Build the weekly pipeline review: replies, qualified meetings, conversion and revenue.",
            "Feed what buyers say back to product and leadership.",
        ])),
        ("Requirements", ul([
            "Experience in a customer-facing or growth role: sales development, sales, product marketing, growth or customer success.",
            "Evidence of owning a launch, campaign or market from plan to measured result.",
            "Hands-on knowledge of outbound: list building, copy, deliverability and reply handling.",
            "Comfort with a CRM such as HubSpot or Salesforce and with reading funnel data.",
            "Clear writing, and the ability to get product, marketing and sales to agree.",
            "Useful: experience selling into the specific market, such as the US, UK, a European country, Japan or the Middle East.",
        ])),
        ("What the role is measured on", table(["Metric", "Why it matters"], [
            ["Qualified meetings booked", "The clearest early signal that targeting and message work"],
            ["Pipeline created", "Value of opportunities the GTM work produced"],
            ["Conversion by stage", "Shows where buyers drop off"],
            ["Customer acquisition cost", "Whether the channel is affordable at scale"],
            ["Time to first revenue in a new market", "The point of most GTM roles"]])),
        ("Interview questions to ask", ol([
            "Walk me through a launch or market you owned. What was the result, and what would you change?",
            "How would you define our ideal customer with the data we have today?",
            "Write the first outbound email you would send to our buyer.",
            "Which one channel would you start with here, and why not the others?",
            "Which numbers would you review every week?",
        ])),
        ("Not ready to hire?", "<p>Many companies prove the channel first with a <a href=\"/hire-a-gtm-manager/\">fractional GTM manager</a>, then hire in-house with a clear playbook. See also <a href=\"/gtm-manager/\">GTM manager: role and meaning</a>.</p>"),
    ],
    faq=[
        ("What are the responsibilities of a GTM manager?", "Defining the ideal customer, positioning the product, planning launches, running pipeline channels such as outbound email and LinkedIn, aligning product, marketing and sales, and reporting qualified pipeline."),
        ("What qualifications does a GTM manager need?", "There is no single degree. Employers look for experience in sales development, sales, product marketing or growth, and evidence of a launch or outbound program that produced meetings."),
        ("Who does a GTM manager report to?", "Usually the founder, CEO, head of growth, chief marketing officer or chief revenue officer, depending on company size."),
        ("Is GTM manager a sales or marketing role?", "Both. It sits between product, marketing and sales and is measured on pipeline and revenue rather than on one department's activity."),
    ],
    related=["gtm-manager", "guides/what-is-a-gtm-manager", "guides/what-is-a-gtm-engineer", "hire-a-gtm-manager"],
)

page(
    slug="guides/what-is-a-gtm-engineer", group="Guides", nav="What is a GTM engineer?",
    published="2026-12-07",
    title="What Is a GTM Engineer? Role, Skills and Tools",
    desc="A GTM engineer builds the data, enrichment and automation behind outbound and pipeline. What the role does, the skills it needs and how it differs from a GTM manager.",
    keywords="what is a GTM engineer, GTM engineer, GTM engineering, go-to-market engineer, GTM engineer role, GTM engineer skills, GTM engineer vs GTM manager, GTM engineer tools",
    eyebrow="Guide",
    h1='What is a GTM <span class="serif">engineer?</span>',
    answer="A GTM engineer is a technical go-to-market role that builds the systems behind pipeline: prospect data, enrichment, buying-signal tracking, outbound sequencing, CRM workflows and automation. Where a GTM manager decides who to target and what to say, a GTM engineer makes that targeting and outreach run reliably at scale. The role is most common at B2B software and AI companies.",
    sections=[
        ("What a GTM engineer builds", ul([
            "<b>Lists and enrichment</b>: pulling accounts and contacts, verifying emails, adding firmographic and technographic data.",
            "<b>Signal tracking</b>: watching for <a href=\"/guides/buying-signals/\">buying signals</a> such as hiring, funding or leadership changes.",
            "<b>Outbound systems</b>: sending domains and mailboxes, sequences, routing replies.",
            "<b>CRM workflows</b>: clean records, lead routing and reporting in HubSpot or Salesforce.",
            "<b>Automation and AI</b>: scripts and AI steps that research accounts and draft first lines for review.",
        ])),
        ("Skills", ul([
            "Data handling: spreadsheets, APIs, basic scripting or SQL.",
            "Working knowledge of enrichment, sequencing and CRM tools, for example <a href=\"/vs/clay/\">Clay</a>, Apollo, Smartlead or Instantly.",
            "Email deliverability: SPF, DKIM, DMARC and warm-up (<a href=\"/guides/cold-email-deliverability/\">guide</a>).",
            "Enough sales sense to know which data actually changes who gets contacted and what they are told.",
        ])),
        ("GTM engineer vs GTM manager", table(["", "GTM engineer", "GTM manager"], [
            ["Main question", "How do we run this reliably and at scale?", "Who do we target, with what message, through which channel?"],
            ["Output", "Data pipelines, workflows, automations", "Strategy, campaigns, launches and pipeline"],
            ["Measured on", "Data quality, speed, system reliability", "Qualified meetings and revenue"]])
            + "<p>Small teams often need both skill sets in one engagement. GTM Managers covers both: a <a href=\"/hire-a-gtm-manager/\">senior GTM manager</a> sets the strategy and the team builds and runs the systems. See <a href=\"/gtm-engineering/\">GTM engineering as a service</a>.</p>"),
    ],
    faq=[
        ("What does a GTM engineer do?", "A GTM engineer builds the data, enrichment, signal tracking, outbound and CRM automation that a go-to-market team uses to find and contact buyers."),
        ("Is a GTM engineer a software engineer?", "Not usually. Most GTM engineers work with no-code and low-code tools, APIs and light scripting rather than building a product."),
        ("How is a GTM engineer different from a GTM manager?", "The GTM manager owns strategy and pipeline: who to target and what to say. The GTM engineer builds the systems that make that targeting and outreach run at scale."),
    ],
    related=["gtm-manager", "guides/what-is-a-gtm-manager", "guides/buying-signals", "vs/clay"],
)

for _p in PAGES:
    if _p["slug"] == "guides/what-is-a-gtm-manager":
        _p["related"] = ["gtm-manager", "hire-a-gtm-manager", "guides/gtm-manager-job-description", "guides/go-to-market-strategy"]
    elif _p["slug"] == "guides/what-is-gtm":
        _p["sections"][-1] = ("GTM vs Google Tag Manager", "<p>Google Tag Manager, also abbreviated GTM, is a free Google tool for adding tracking tags to a website. It is unrelated to go-to-market. For the go-to-market job title, see <a href=\"/gtm-manager/\">GTM manager: role and meaning</a>; if you meant the tracking tool, see Google's own documentation.</p>")

for _p in PAGES:
    if _p["slug"] == "go-to-market-agency":
        _p["related"] = ["hire-a-gtm-manager", "guides/go-to-market-strategy", "guides/what-is-a-gtm-manager", "b2b-lead-generation-agency"]
# ---------- Enterprise, networking, copy, leads, warm-up (added 2026-12-05) ----------
page(
    slug="enterprise-lead-generation", group="Services", nav="Enterprise lead generation",
    title="Enterprise B2B Lead Generation Across Regions | GTM Managers",
    desc="Enterprise lead generation across the US, UK, Europe, Japan and the Middle East: account-based, multi-threaded, warm-intro outreach with no spam.",
    keywords="enterprise lead generation, enterprise B2B lead generation, account-based outbound, enterprise appointment setting, multi-region go-to-market, enterprise pipeline generation, ABM agency, grow enterprise revenue",
    eyebrow="Enterprise lead generation",
    h1='Enterprise pipeline, in every region <span class="serif">you sell to.</span>',
    answer="GTM Managers runs account-based lead generation for enterprises selling across regions. A senior GTM manager maps target accounts and buying committees, reaches several decision-makers per account through email, LinkedIn and warm introductions, adapts the message for the US, UK, Europe, Japan and the Middle East, and books qualified meetings. No bulk sending, no spam: every message is targeted and approved by you.",
    sections=[
        ("Built for how enterprises buy", ul([
            "<b>Account-based</b>: a defined list of target accounts, not a spray of contacts.",
            "<b>Multi-threaded</b>: the economic buyer, the user lead, IT, procurement and the champion, each with a message about their concern.",
            "<b>Warm where it counts</b>: introductions through mutual connections, partners and events layered over cold channels. See <a href=\"/network-led-outreach/\">network-led outreach</a>.",
            "<b>Signal-timed</b>: new leaders, funding, expansion, hiring and initiatives that create a reason to talk now.",
            "<b>Security and procurement ready</b>: the answers enterprise buyers ask for, prepared before the first call.",
        ])),
        ("One engine, many regions", table(["Region", "What changes", "Playbook"], [
            ["United States", "Speed, a concrete outcome and proof up front", "<a href=\"/us-market-entry/\">US</a>"],
            ["United Kingdom", "Plain claims and relevant references", "<a href=\"/uk-market-entry/\">UK</a>"],
            ["Europe", "Language, formality and country email rules", "<a href=\"/europe-market-entry/\">Europe</a>"],
            ["Japan", "Japanese materials, introductions and partners", "<a href=\"/japan-market-entry/\">Japan</a>"],
            ["Middle East", "Senior-to-senior relationships and presence", "<a href=\"/middle-east-market-entry/\">Middle East</a>"]])
            + "<p>A single GTM manager runs every region, so what works in one market informs the next, and reporting stays in one place.</p>"),
        ("No spam, by design", ul([
            "Targeted account lists, verified contacts and modest volumes per mailbox.",
            "Separate, authenticated and warmed sending domains; your corporate domain never sends cold email.",
            "Country rules checked before launch, including <a href=\"/guides/gdpr-cold-email/\">GDPR and national email laws</a>.",
            "Every opt-out honoured across all campaigns.",
        ])),
        ("From meetings to revenue", "<p>We measure what moves revenue: qualified meetings, opportunities created and the accounts progressing. Every conversation is logged in your HubSpot or Salesforce, so pipeline can be traced from first touch to closed deal.</p>"),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP),
    ],
    faq=[
        ("How is enterprise lead generation different?", "Enterprise deals involve several decision-makers, longer cycles and procurement. It needs account-based targeting, outreach to multiple people per account, warm introductions where possible, and materials that answer security and procurement questions."),
        ("Do you work with enterprises in several regions at once?", "Yes. We run campaigns across the US, UK, Europe, Japan and the Middle East with one GTM manager, adapting language, tone, channels and rules for each region."),
        ("Will outreach damage our corporate brand or domain?", "No. Outreach is targeted and approved by you, sent from separate warmed domains, and every opt-out is honoured. Your corporate domain never sends cold email."),
        ("Can you work alongside our sales and marketing teams?", "Yes. We fill the top of the pipeline, hand qualified meetings to your account executives and keep everything in your CRM."),
    ],
    service="Enterprise account-based lead generation",
    related=["network-led-outreach", "go-to-market-agency", "b2b-lead-generation-europe", "guides/buying-signals"],
)

page(
    slug="network-led-outreach", group="Services", nav="Network-led outreach & warm introductions",
    title="Warm Introductions & Network-Led Outreach | GTM Managers",
    desc="Network-led outreach: we map mutual connections and partners to your target accounts and layer warm introductions over email and LinkedIn for more replies.",
    keywords="warm introductions, network-led outreach, warm outreach agency, referral-based lead generation, mutual connections outreach, partner introductions, warm outbound, relationship-led selling",
    eyebrow="Networking layer",
    h1='Warm introductions, layered over <span class="serif">every campaign.</span>',
    answer="GTM Managers adds a networking layer to outbound. We map the mutual connections, investors, partners, customers and communities that already link you to target accounts, ask for warm introductions where they exist, and use email and LinkedIn where they do not. Buyers who hear about you through someone they trust reply more, so the same accounts produce more meetings.",
    sections=[
        ("How the networking layer works", ol([
            "<b>Map your network</b>: founders', leaders' and investors' connections, partners, existing customers, advisors and communities.",
            "<b>Match it to target accounts</b>: who knows whom at the companies you want.",
            "<b>Ask well</b>: short, forwardable introduction requests that make it easy to say yes.",
            "<b>Warm the cold</b>: engage target buyers on LinkedIn and at events before the first direct message.",
            "<b>Fall back to precise outbound</b>: targeted email and LinkedIn for accounts with no warm path.",
        ])),
        ("Where warm beats cold", ul([
            "<b>Enterprise deals</b>, where a trusted introduction shortens the path to the decision-maker.",
            "<b><a href=\"/japan-market-entry/\">Japan</a> and the <a href=\"/middle-east-market-entry/\">Middle East</a></b>, where trust and introductions come before meetings.",
            "<b><a href=\"/germany-market-entry/\">Germany</a> and other European countries</b> where cold email needs prior consent.",
            "<b>Senior buyers</b> who rarely answer unknown senders.",
        ])),
        ("Part of one engine", "<p>The networking layer runs alongside the <a href=\"/go-to-market-agency/\">five-part lead engine</a>: outbound email, LinkedIn, buying signals, AI search, and meetings and CRM. Every introduction and conversation is tracked in your CRM next to cold-channel results, so you can see which path produces revenue.</p>"),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("What is network-led outreach?", "Network-led outreach uses existing relationships, such as mutual connections, investors, partners and customers, to reach target buyers through warm introductions, with cold email and LinkedIn used where no warm path exists."),
        ("Are warm introductions better than cold outreach?", "Warm introductions usually earn more replies and trust, but they do not scale on their own. The best results come from combining them with precise cold outreach so every target account has a route in."),
        ("Do you need access to our LinkedIn network?", "We work with your team to map connections and draft introduction requests. You approve every request, and messages are sent from your own profiles."),
    ],
    service="Warm introductions and network-led outreach",
    related=["enterprise-lead-generation", "linkedin-outreach-agency", "guides/how-to-get-more-b2b-leads", "guides/cold-email-copywriting"],
)

page(
    slug="guides/cold-email-copywriting", group="Guides", nav="How to write better cold email copy",
    title="How to Write Cold Emails That Get Replies (B2B Copy Guide)",
    desc="How to write better B2B cold email and LinkedIn copy: lead with the trigger, one problem, proof and a low-friction ask, with a worked example and a checklist.",
    keywords="cold email copywriting, how to write cold emails, better cold email copy, B2B cold email examples, cold email templates, outbound copywriting, LinkedIn message copy, sales copy that converts, better copies",
    eyebrow="Guide",
    h1='How to write cold emails that <span class="serif">get replies.</span>',
    answer="Better cold email copy starts with better targeting. Then open with the trigger, meaning why you are writing now, name one problem the buyer likely has, offer brief proof, and close with a low-friction question. Keep it under about 100 words, plain and specific, written for one role. Generic AI-sounding pitches and long product descriptions get ignored.",
    sections=[
        ("Fix the list before the words", "<p>No copy rescues the wrong audience. Define the role, the company type and the signal that suggests a need now (see <a href=\"/guides/buying-signals/\">buying signals</a>). Copy written for one role at one kind of company outperforms copy written for everyone.</p>"),
        ("The four-part structure", ol([
            "<b>Trigger</b>: why now. A new role, a hiring push, an expansion, a public statement.",
            "<b>Problem</b>: one bottleneck that trigger usually creates, in the buyer's words.",
            "<b>Proof</b>: a short, true line: a comparable customer type, a result you can stand behind, or how you do it.",
            "<b>Ask</b>: a low-friction question, such as whether it is worth a short conversation or whether to send a one-page summary.",
        ])),
        ("A worked example", "<p><i>Illustrative example, not a real campaign.</i></p><blockquote><p><b>Subject:</b> new EU expansion team</p><p>Hi Anna, saw you are hiring three account executives for Germany. Teams entering DACH often find cold email is off the table under German rules, so pipeline stalls until LinkedIn and partner routes are built.</p><p>We run that for B2B software companies: German-language outreach, partner introductions and meetings booked in CET.</p><p>Worth a 15-minute conversation, or should I send a one-page outline?</p></blockquote><p>It is under 80 words, opens with a real trigger, names one problem and asks a small question.</p>"),
        ("Copy that adapts by market", table(["Market", "What works"], [
            ["US", "Outcome in the first line, short, a clear next step"],
            ["UK", "Understated, plain claims, a relevant reference"],
            ["Germany / DACH", "Detail, formal tone, German language, no hype"],
            ["France", "French language, formal, a structured argument"],
            ["Netherlands / Nordics", "Direct, plain English, low pressure"],
            ["Japan", "Japanese language, introductions first, respectful"],
            ["Middle East", "Senior-to-senior, relationship-first"]])),
        ("Checklist before you send", ul([
            "Is it written for one role, and would they recognise the problem?",
            "Does the first line give a reason for writing now?",
            "Is every claim true and checkable?",
            "Is it under about 100 words, with no attachments or heavy formatting?",
            "Is the ask small and easy to answer?",
            "Would it make sense on a phone screen?",
            "Does it identify the sender and offer an easy opt-out?",
        ])),
        ("Want it written and run for you?", "<p>GTM Managers writes every sequence per audience and market, and nothing sends without your approval. See our <a href=\"/cold-email-agency/\">cold email</a> and <a href=\"/linkedin-outreach-agency/\">LinkedIn outreach</a> services.</p>"),
    ],
    faq=[
        ("How long should a cold email be?", "Short: usually under about 100 words. Busy buyers read on phones; one trigger, one problem, one line of proof and one question is enough."),
        ("What is the best subject line for a cold email?", "A short, plain subject that refers to something specific to the recipient, such as their initiative or a recent change, usually works better than clever or salesy lines."),
        ("Should I use AI to write cold emails?", "AI can help research and draft, but buyers recognise generic AI pitches. Edit every message so it is specific, true and in a human voice."),
        ("How many follow-ups should I send?", "A few short, polite follow-ups that each add something useful. Fewer in the UK, Europe and the Nordics, where persistence reads as pressure."),
    ],
    service="Outbound copywriting",
    related=["guides/how-to-get-more-b2b-leads", "guides/buying-signals", "cold-email-agency", "guides/email-warmup"],
)

page(
    slug="guides/how-to-get-more-b2b-leads", group="Guides", nav="How to get more (and better) B2B leads",
    title="How to Get More B2B Leads (and Better Ones) in 2026",
    desc="How to get more and better B2B leads: tighter targeting, buying signals, better copy, warm introductions, AI search visibility and measuring meetings, not clicks.",
    keywords="how to get more B2B leads, better B2B leads, increase B2B leads, B2B lead generation strategies, lead quality, more qualified leads, how to generate leads for B2B, grow pipeline, increase revenue B2B",
    eyebrow="Guide",
    h1='How to get more B2B leads, <span class="serif">and better ones.</span>',
    answer="To get more and better B2B leads, tighten targeting first: one market, one buyer, and live buying signals. Then write short, specific copy tied to those signals, add warm introductions through your network, send from properly warmed domains, make your company visible in Google and AI assistants, and measure qualified meetings and pipeline rather than opens.",
    sections=[
        ("Seven levers, in order", ol([
            "<b>Targeting</b>: one market and a precise ideal customer profile.",
            "<b>Buying signals</b>: hiring, funding, new leaders, expansions and tech changes. See <a href=\"/guides/buying-signals/\">buying signals</a>.",
            "<b>Copy</b>: trigger, problem, proof and a small ask. See <a href=\"/guides/cold-email-copywriting/\">cold email copywriting</a>.",
            "<b>Warm introductions</b>: a networking layer over cold outreach. See <a href=\"/network-led-outreach/\">network-led outreach</a>.",
            "<b>Deliverability</b>: separate, authenticated, warmed domains. See <a href=\"/guides/email-warmup/\">email warm-up</a>.",
            "<b>Visibility</b>: answer and comparison pages that Google and AI assistants cite. See <a href=\"/ai-search-optimization/\">AI search optimization</a>.",
            "<b>Measurement</b>: lead, reply, meeting, opportunity, closed revenue. Fix the step where leads drop off.",
        ])),
        ("More leads vs better leads", table(["", "Chasing volume", "Chasing quality"], [
            ["List", "Large and generic", "Small, signal-based, one buyer"],
            ["Copy", "Templated", "Written for one role and trigger"],
            ["Sending", "High volume, spam risk", "Modest volume from warmed domains"],
            ["Metric", "Opens and clicks", "Qualified meetings and pipeline"],
            ["Result", "Busy reports, little revenue", "Fewer, better conversations that close"]])),
        ("Not B2B, or just starting?", "<p>For free and paid ways to get leads for any business, including local ones, and the 5-minute rule for replying to enquiries, see <a href=\"/guides/how-to-get-leads-for-your-business/\">how to get leads for your business</a>. To use AI tools in prospecting, see <a href=\"/guides/chatgpt-for-lead-generation/\">ChatGPT for lead generation</a>.</p>"),
        ("Test small, then scale", "<p>Run short campaigns to a few hundred well-chosen contacts, compare reply and meeting rates across messages and segments, keep the winner and expand. Scale only what already books qualified calls.</p>"),
        ("Want it run for you?", "<p>GTM Managers runs every lever above as one engine for the <a href=\"/b2b-lead-generation-usa/\">US</a>, <a href=\"/b2b-lead-generation-uk/\">UK</a>, <a href=\"/b2b-lead-generation-europe/\">Europe</a>, Japan and the Middle East, and books qualified calls.</p>"),
    ],
    faq=[
        ("What is the fastest way to get more B2B leads?", "Targeted outbound email and LinkedIn to a well-defined buyer, timed by buying signals, usually produces conversations fastest. Search and AI-search visibility build more slowly but compound."),
        ("Why are my leads low quality?", "Usually because targeting is too broad or success is measured by clicks and form fills. Define who qualifies before launch and count only replies from the right people who agree to talk."),
        ("Where can I find B2B leads for my business?", "In LinkedIn and contact-data tools filtered by industry, role and location, in your own network and past customers, and from buying signals such as hiring and funding news. Verify every email before sending."),
        ("How do I increase revenue from lead generation?", "Track every lead through to closed revenue, find where they drop off, and invest in the segments and messages that produce opportunities, not just meetings."),
    ],
    service="B2B lead generation",
    related=["guides/cold-email-copywriting", "guides/buying-signals", "network-led-outreach", "b2b-lead-generation-agency"],
)

page(
    slug="guides/buying-signals", group="Guides", nav="Buying signals for B2B outreach",
    title="B2B Buying Signals: How to Find Leads Ready to Buy",
    desc="What B2B buying signals are, the signals that predict demand (hiring, funding, new leaders, expansion, tech changes) and how to turn them into timely outreach.",
    keywords="buying signals, B2B buying signals, intent signals, trigger events sales, signal-based outbound, signal-based selling, sales triggers, find leads ready to buy",
    eyebrow="Guide",
    h1='Buying signals: reach buyers <span class="serif">when it matters.</span>',
    answer="Buying signals are public events suggesting a company may need what you sell now, such as hiring for a related role, new funding, a new leader, expansion into a region, or a technology change. Outreach timed to a signal and referring to it is more relevant than outreach to a static list, so it earns more replies and better leads.",
    sections=[
        ("Signals that predict demand", table(["Signal", "Why it matters", "Where to find it"], [
            ["Hiring for a related role", "A team is growing or a problem is being addressed", "Job boards and careers pages"],
            ["New funding", "Budget and pressure to grow", "Press releases, funding databases"],
            ["New leader in the seat", "New leaders often review vendors and processes", "LinkedIn job changes, announcements"],
            ["Expansion into a new region", "New market, new needs", "News, new office and job locations"],
            ["Technology change", "Adoption or replacement of related tools", "Job descriptions, public tech footprints"],
            ["Public questions and engagement", "The buyer is actively thinking about the problem", "LinkedIn posts, communities, events"]])),
        ("Turning a signal into a message", ol([
            "Pick two or three signals that fit your product.",
            "Monitor them for your target accounts.",
            "Mention the signal in the first line and link it to one likely problem.",
            "Reach out quickly; signals lose value with time.",
            "Track which signals produce meetings and drop the ones that do not.",
        ]) + "<p>See <a href=\"/guides/cold-email-copywriting/\">how to write the message</a>.</p>"),
        ("Want signals run for you?", "<p>Buying signals are one of the five parts of the GTM Managers <a href=\"/go-to-market-agency/\">lead engine</a>, used across email, LinkedIn and <a href=\"/network-led-outreach/\">warm introductions</a>.</p>"),
    ],
    faq=[
        ("What is a buying signal in B2B?", "A public event or behaviour suggesting a company may need a product now, such as hiring, funding, leadership change, expansion or technology change."),
        ("What is the difference between intent data and buying signals?", "Intent data usually refers to research behaviour, such as topics a company reads about online. Buying signals is broader and includes public events like hiring, funding and leadership changes."),
        ("Is signal-based outreach GDPR-compliant?", "Using public business information to time relevant outreach can be compatible with GDPR when you have a lawful basis, contact people about their role and honour objections. National email rules still apply; see our <a href=\"/guides/gdpr-cold-email/\">GDPR guide</a>."),
    ],
    service="Signal-based outbound",
    related=["guides/cold-email-copywriting", "guides/how-to-get-more-b2b-leads", "enterprise-lead-generation", "lead-generation-for-saas"],
)

page(
    slug="guides/email-warmup", group="Guides", nav="Email warm-up: no-spam sending",
    title="Email Warm-Up: How to Send Cold Email Without Landing in Spam",
    desc="What email warm-up is, why new sending domains need it, how long it takes, and the set-up that keeps cold email out of spam: separate domains, SPF, DKIM, DMARC.",
    keywords="email warmup, email warm-up, warm up email domain, how long to warm up email, cold email spam, avoid spam folder, no spam outreach, warmup inbox, domain warmup",
    eyebrow="Guide",
    h1='Email warm-up: outreach that stays <span class="serif">out of spam.</span>',
    answer="Email warm-up builds a sending reputation for a new domain or mailbox by starting with low volumes and increasing gradually, so inbox providers learn to trust it. Combined with separate sending domains, SPF, DKIM and DMARC, verified lists and relevant copy that people do not mark as spam, it keeps cold email out of the spam folder.",
    sections=[
        ("Why new domains need warming", "<p>Inbox providers such as Gmail and Outlook judge senders by history. A brand-new domain sending hundreds of emails on day one looks like spam. Warm-up builds that history gradually.</p>"),
        ("A no-spam set-up", ol([
            "Use separate sending domains, never your main company domain.",
            "Set up SPF, DKIM and DMARC on each domain.",
            "Warm each mailbox gradually over several weeks before campaigns start.",
            "Verify every contact so bounces stay low.",
            "Keep daily volume per mailbox modest and spread it across mailboxes.",
            "Write relevant messages to the right people: spam complaints hurt more than anything else.",
            "Honour opt-outs and watch bounce and complaint rates every week.",
        ])),
        ("How long does warm-up take?", "<p>Plan for several weeks before full campaign volume, and keep low-level warm-up running afterwards. The exact time depends on the domain, mailbox provider and volume you need; we watch placement and reputation rather than a fixed calendar.</p>"),
        ("Warm-up is not enough on its own", "<p>Warm-up cannot save a campaign with poor targeting or high complaint rates. Inbox providers also enforce sender rules; see <a href=\"/guides/cold-email-deliverability/\">Google, Yahoo and Microsoft requirements</a>.</p>"),
        ("Want it handled for you?", "<p>Domains, authentication, warm-up and monitoring are included in our <a href=\"/cold-email-agency/\">cold email service</a>.</p>"),
    ],
    faq=[
        ("What is email warm-up?", "The gradual increase of sending volume from a new domain or mailbox so inbox providers build trust in it before larger campaigns."),
        ("How long should I warm up a new email domain?", "Typically several weeks before full volume, with ongoing light warm-up afterwards. Monitor inbox placement and reputation rather than relying on a fixed schedule."),
        ("Why are my cold emails going to spam?", "Common causes are missing SPF, DKIM or DMARC, sending from a new domain without warm-up, high volume per mailbox, unverified lists with bounces, and messages recipients mark as spam."),
        ("Can I send cold email from my main domain?", "It is not recommended. Use separate domains so your main domain's reputation and everyday email are protected."),
    ],
    service="Email deliverability and warm-up",
    related=["guides/cold-email-deliverability", "cold-email-agency", "guides/cold-email-copywriting", "guides/how-to-get-more-b2b-leads"],
)

for _p in PAGES:
    if _p["slug"] == "b2b-lead-generation-agency":
        _p["related"] = ["enterprise-lead-generation", "network-led-outreach", "guides/how-to-get-more-b2b-leads", "appointment-setting-agency"]
    elif _p["slug"] == "linkedin-outreach-agency":
        _p["related"] = ["network-led-outreach", "guides/cold-email-copywriting", "cold-email-agency", "enterprise-lead-generation"]

# ---------- Round 4: winnable long-tail searches (added 2026-12-05) ----------
region("b2b-lead-generation-netherlands", "B2B lead generation agency Netherlands",
       "B2B Lead Generation & GTM Agency Netherlands | GTM Managers",
       "B2B lead generation for Dutch companies: LinkedIn, warm introductions and compliant outbound that book qualified calls in the Netherlands, UK, US and wider Europe.",
       "B2B lead generation agency Netherlands, leadgeneratie B2B, lead generation bureau, GTM agency Netherlands, go-to-market agency Netherlands, outbound agency Netherlands, appointment setting Netherlands, Amsterdam lead generation",
       'Dutch companies, more pipeline <span class="serif">at home and abroad.</span>',
       "GTM Managers runs B2B lead generation and go-to-market for Dutch companies. A senior GTM manager builds your buyer list, leads with LinkedIn and warm introductions within Dutch email rules, runs compliant outbound into the UK, US and the rest of Europe, handles replies and books qualified calls. You approve every message and own every lead.",
       ["Netherlands", "Belgium", "United Kingdom", "United States", "Germany", "Europe"],
       [("What we run for Dutch companies", ENGINE),
        ("Within Dutch rules, and every market you sell to", ul([
            "<b>Netherlands</b>: the opt-in rule for commercial email also covers businesses, so we lead with LinkedIn, introductions and events.",
            "<b>United Kingdom</b>: B2B email to corporate subscribers on an opt-out basis, plus LinkedIn. See <a href=\"/b2b-lead-generation-uk/\">UK</a>.",
            "<b>United States</b>: short, outcome-first email and LinkedIn under CAN-SPAM. See <a href=\"/b2b-lead-generation-usa/\">USA</a>.",
            "<b>Germany</b>: German-language LinkedIn, partners and trade fairs. See <a href=\"/germany-market-entry/\">Germany</a>.",
        ]) + "<p class=\"note\">" + LEGAL_NOTE + "</p>"),
        ("Why Dutch companies outsource outbound", ul([
            "Pipeline this quarter instead of after recruiting and ramping SDRs.",
            "One GTM manager who knows how buyers in each export market decide.",
            "Warm introductions layered over outreach. See <a href=\"/network-led-outreach/\">network-led outreach</a>.",
        ])),
        ("How it runs", PROCESS),
        ("You keep control", OWNERSHIP)],
       [("Is cold email allowed in the Netherlands?", "Dutch law applies its opt-in rule for commercial email to businesses as well as consumers, with limited exceptions, so we lead with LinkedIn, introductions and events in the Netherlands and use email where the target country's rules allow it."),
        ("Can you help a Dutch company sell into the UK, US or Germany?", "Yes. Most Dutch clients sell abroad. We run each market with its own playbook, language and rules from one engagement."),
        ("Do you work in English or Dutch?", "We work with clients in English. Outreach is written in the language that fits each market: English for the UK, US, Netherlands and Nordics, German for DACH, French for France."),
        ("What does a lead generation agency do for a Dutch B2B company?", "It finds the right buyers, reaches them through LinkedIn, email and introductions, handles replies and books sales meetings. GTM Managers is measured on qualified booked calls.")],
       ["netherlands-market-entry", "b2b-lead-generation-europe", "germany-market-entry", "network-led-outreach"])

page(
    slug="guides/what-is-outbound-lead-generation", group="Guides", nav="What is outbound lead generation?",
    title="What Is Outbound Lead Generation? B2B Definition and How It Works",
    desc="Outbound lead generation explained: what it is, how it differs from inbound, the channels it uses, how to measure it and when to run it yourself or outsource it.",
    keywords="what is outbound lead generation, outbound lead generation, outbound vs inbound, outbound sales, B2B outbound, outbound prospecting, outbound marketing, outbound strategy",
    eyebrow="Guide",
    h1='What is outbound lead <span class="serif">generation?</span>',
    answer="Outbound lead generation is when a company contacts potential buyers first, rather than waiting for them to find it. In B2B it usually means targeted cold email, LinkedIn outreach, calls and introductions to a defined list of decision-makers, followed by handling replies and booking meetings. It is the fastest way to start conversations in a new market.",
    sections=[
        ("Outbound vs inbound", table(["", "Outbound", "Inbound"], [
            ["Who starts", "You contact the buyer", "The buyer finds you"],
            ["Channels", "Cold email, LinkedIn, calls, introductions", "Search, AI search, content, ads, referrals"],
            ["Speed", "Conversations within weeks", "Builds over months"],
            ["Control", "You choose exactly who to reach", "You attract whoever searches"],
            ["Best for", "New markets, enterprise accounts, defined buyers", "Categories buyers already search for"]])
            + "<p>The strongest programs run both: outbound to chosen accounts, and <a href=\"/ai-search-optimization/\">search and AI-search pages</a> those buyers find when they check you out.</p>"),
        ("How outbound works", PROCESS),
        ("What to measure", ul([
            "Positive reply rate from the right people.",
            "Qualified meetings booked.",
            "Opportunities and pipeline created.",
            "Closed revenue, traced back to the campaign.",
        ]) + "<p>Opens and clicks are unreliable and should not be the goal.</p>"),
        ("Do it yourself or outsource?", "<p>Running outbound in-house needs data, sending infrastructure, copywriting, reply handling and management. An <a href=\"/b2b-lead-generation-agency/\">outbound agency</a> supplies all of it; see <a href=\"/vs/in-house-sdr-team/\">outsourced vs in-house SDR</a>.</p>"),
    ],
    faq=[
        ("What is an example of outbound lead generation?", "A software company identifies operations leaders at logistics firms that are hiring, sends each a short personalised email and LinkedIn message about a likely problem, and books meetings with those who reply with interest."),
        ("Is outbound lead generation still effective?", "Yes, when it is targeted, relevant, compliant and technically sound. Generic bulk sending is what no longer works."),
        ("What is the difference between outbound sales and outbound lead generation?", "Outbound lead generation creates the first conversations and qualified meetings; outbound sales also covers running those meetings and closing deals."),
    ],
    service="Outbound lead generation",
    related=["guides/how-to-get-more-b2b-leads", "b2b-lead-generation-agency", "guides/cold-email-copywriting", "guides/lead-generation-agency-pricing"],
)

page(
    slug="guides/lead-generation-agency-pricing", group="Guides", nav="How lead generation agencies charge",
    title="How Much Does a B2B Lead Generation Agency Cost? Pricing Models",
    desc="How B2B lead generation and outbound agencies price their work (retainer, pay-per-meeting, hybrid), what is usually included, and how to compare quotes fairly.",
    keywords="lead generation agency cost, lead generation agency pricing, how much does lead generation cost, appointment setting pricing, pay per meeting lead generation, outbound agency retainer, cost of outsourced SDR",
    eyebrow="Guide",
    h1='How lead generation agencies <span class="serif">charge.</span>',
    answer="B2B lead generation agencies usually charge a monthly retainer, a fee per qualified meeting, or a hybrid of the two, often with a set-up fee for domains, data and copy. The right comparison is not the monthly price but cost per qualified meeting and pipeline created, including what is included: strategy, data, infrastructure, copy, reply handling and reporting.",
    sections=[
        ("The common pricing models", table(["Model", "How it works", "Watch out for"], [
            ["Monthly retainer", "Fixed fee for a defined program and team", "Clear deliverables and reporting"],
            ["Pay per meeting", "A fee for each meeting booked", "How 'qualified' is defined; meetings with the wrong people"],
            ["Hybrid", "Lower retainer plus a per-meeting or performance fee", "Both of the above"],
            ["Set-up fee", "One-off cost for domains, warm-up, data and copy", "Who owns the domains and data afterwards"]])),
        ("What should be included", ul([
            "Strategy: market, ideal customer profile and qualification criteria.",
            "Data: verified contact lists.",
            "Infrastructure: separate warmed sending domains and mailboxes, in your name.",
            "Copy written per audience and market, approved by you.",
            "Sending, reply handling and meeting booking.",
            "CRM logging and weekly reporting on meetings and pipeline.",
        ])),
        ("How to compare quotes", ol([
            "Agree what a qualified meeting is before comparing prices.",
            "Ask who owns the domains, lists and CRM records.",
            "Compare against the full cost of an in-house SDR: salary, recruiting, tools, data and management. See <a href=\"/vs/in-house-sdr-team/\">in-house vs outsourced</a>.",
            "Look at cost per qualified meeting and pipeline, not cost per month.",
        ])),
        ("GTM Managers pricing", "<p>We scope each engagement to the markets, channels and goals involved. <a href=\"#contact\">Book a 30-minute call</a> and we will outline the first campaign and what it would cost.</p>"),
    ],
    faq=[
        ("Is pay-per-meeting lead generation worth it?", "It can be, if 'qualified' is defined strictly. Otherwise it can reward booking meetings with the wrong people. Agree the role, company and market criteria first."),
        ("Is an agency cheaper than hiring an SDR?", "Often, once recruiting, ramp time, tools, data, deliverability set-up and management are counted. It is also faster to start and easier to change."),
        ("Who should own the domains and data?", "You should. Make sure domains, mailboxes, contact lists and CRM records are in your company's name from day one."),
    ],
    service="B2B lead generation",
    related=["b2b-lead-generation-agency", "vs/in-house-sdr-team", "guides/what-is-outbound-lead-generation", "hire-a-gtm-manager"],
)

page(
    slug="guides/gtm-agency-vs-marketing-agency", group="Guides", nav="GTM agency vs marketing agency",
    title="GTM Agency vs Marketing Agency vs Lead Gen Agency: Differences",
    desc="What a go-to-market agency does compared with a marketing agency and a lead generation agency, and how to choose the right one for your stage and goals.",
    keywords="GTM agency vs marketing agency, go-to-market agency vs marketing agency, what does a GTM agency do, GTM agency, lead generation agency vs marketing agency, best GTM agency, choose a GTM agency",
    eyebrow="Guide",
    h1='GTM agency vs marketing agency: <span class="serif">which one?</span>',
    answer="A marketing agency builds awareness through brand, content, ads and social. A lead generation agency books meetings, usually through outbound. A go-to-market (GTM) agency covers the whole route to revenue: market and buyer choice, positioning, channels, outreach and booked meetings. Choose by the outcome you need: attention, meetings, or a working route to buyers in a market.",
    sections=[
        ("Side by side", table(["", "Marketing agency", "Lead generation agency", "GTM agency"], [
            ["Main outcome", "Awareness and inbound demand", "Booked meetings", "A working route to revenue in a market"],
            ["Typical work", "Brand, content, ads, social, SEO", "Lists, cold email, LinkedIn, calls", "Market and ICP choice, positioning, outbound, AI search, meetings"],
            ["Measured on", "Traffic, leads, cost per lead", "Meetings booked", "Qualified meetings and pipeline"],
            ["Best when", "Buyers already search for the category", "The offer and market are proven", "Entering a new market or finding the first repeatable channel"]])),
        ("How to choose", ul([
            "Need people to know you exist? A marketing agency.",
            "Know exactly who buys and need more meetings? A lead generation agency.",
            "Need to decide where and how to sell, then get the meetings? A <a href=\"/go-to-market-agency/\">GTM agency</a>.",
        ])),
        ("Questions to ask any agency", ol([
            "What exactly counts as a result, and how is it measured?",
            "Who will work on the account, and how senior are they?",
            "Who owns the domains, data and accounts?",
            "Do you have playbooks for the markets we sell into?",
            "Does anything send without our approval?",
        ])),
    ],
    faq=[
        ("What does a GTM agency do?", "A GTM agency plans and runs how a product reaches its buyers: choosing the market and ideal customer, shaping positioning, running channels such as outbound email, LinkedIn and AI search, and booking qualified meetings."),
        ("Is a GTM agency the same as a lead generation agency?", "They overlap. A lead generation agency focuses on booking meetings; a GTM agency also owns the market, buyer and positioning decisions that make those meetings worth having."),
        ("Can I use a GTM agency and a marketing agency together?", "Yes. Many companies use a marketing agency for brand and inbound and a GTM agency for outbound and market entry."),
    ],
    service="Go-to-market agency services",
    related=["go-to-market-agency", "hire-a-gtm-manager", "guides/go-to-market-strategy", "guides/what-is-gtm"],
)

# Broaden region page titles to also catch "GTM agency" searches
for _p in PAGES:
    if _p["slug"] == "b2b-lead-generation-uk":
        _p["title"] = "B2B Lead Generation & GTM Agency UK | GTM Managers"
        _p["keywords"] += ", GTM agency UK, go-to-market agency UK, GTM agency London"
    elif _p["slug"] == "b2b-lead-generation-usa":
        _p["title"] = "B2B Lead Generation & GTM Agency USA | GTM Managers"
        _p["keywords"] += ", GTM agency USA, go-to-market agency USA, GTM agency New York"
    elif _p["slug"] == "b2b-lead-generation-europe":
        _p["title"] = "B2B Lead Generation & GTM Agency Europe | GDPR-Compliant"
        _p["keywords"] += ", GTM agency Europe, go-to-market agency Europe"
    elif _p["slug"] == "go-to-market-agency":
        _p["keywords"] += ", GTM managers, best GTM agency, go-to-market agency UK, go-to-market agency USA, go-to-market agency Europe"

# ---------- Round 7: high-intent services, industries and how-to guides (2026-12-07) ----------
R7 = "2026-12-07"
MARKETS = "the US, UK, Europe, Japan and the Middle East"

page(
    slug="outsourced-sdr", group="Services", nav="Outsourced SDR services", published=R7,
    title="Outsourced SDR Services: SDR-as-a-Service for B2B | GTM Managers",
    desc="Outsourced SDR services for B2B companies: a managed sales development team that prospects, runs email and LinkedIn, handles replies and books qualified meetings.",
    keywords="outsourced SDR, outsourced SDR services, SDR as a service, outsourced sales development, outsourced BDR, SDR agency, outsource cold calling and email, rent an SDR team",
    eyebrow="Outsourced SDR",
    h1='An SDR team, <span class="serif">without the hiring.</span>',
    answer=f"GTM Managers provides outsourced SDR services: a managed sales development team, led by a named senior GTM manager, that defines your buyer, builds verified lists, runs email and LinkedIn outreach, handles replies and books qualified meetings into your calendar. You approve every message and own all data. It suits B2B companies selling into {MARKETS} that need pipeline without recruiting SDRs.",
    sections=[
        ("What an outsourced SDR team does", ul([
            "<b>Research and lists</b>: accounts and contacts that match your ideal customer, verified before sending.",
            "<b>Outreach</b>: email from separate warmed domains and LinkedIn from your team's profiles.",
            "<b>Timing</b>: <a href=\"/guides/buying-signals/\">buying signals</a> such as hiring, funding and new leaders.",
            "<b>Replies</b>: objections answered, interested buyers qualified, meetings booked in their time zone.",
            "<b>Reporting</b>: qualified meetings and pipeline, logged in your CRM.",
        ])),
        ("Outsourced SDR vs hiring SDRs", table(["", "In-house SDRs", "Outsourced SDR team (GTM Managers)"], [
            ["Start", "Recruit, onboard, ramp", "After buyer definition and domain warm-up"],
            ["Management", "Your sales leader coaches daily", "A senior GTM manager runs it"],
            ["Tools and data", "You buy and set up", "Included and set up in your name"],
            ["Risk if someone leaves", "Pipeline stalls, knowledge leaves", "Team and playbook stay"],
            ["You own", "The work your SDRs produce", "All domains, lists, leads and CRM records"]])
            + "<p>Full comparison: <a href=\"/vs/in-house-sdr-team/\">GTM Managers vs an in-house SDR team</a>.</p>"),
        ("What to look for in an outsourced SDR agency", ul([
            "Whether they own the infrastructure or set it up in <i>your</i> name.",
            "Whether you approve messages before they go out.",
            "Whether they report qualified meetings rather than emails sent.",
            "How they handle opt-outs and <a href=\"/guides/gdpr-cold-email/\">European email rules</a>.",
            "Who actually runs your account, and how senior they are.",
        ])),
        ("How it runs", PROCESS),
    ],
    faq=[
        ("What is an outsourced SDR?", "An outsourced SDR is a sales development representative supplied by an external company. They prospect, contact and qualify buyers and book meetings for your sales team, without you hiring or managing them."),
        ("What is SDR as a service?", "SDR as a service is a managed sales development function bought as a service: people, process, data and tools. GTM Managers runs it with a named senior GTM manager and measures it on qualified meetings."),
        ("Is outsourcing SDRs worth it?", "It is usually worth it when you need pipeline faster than you can hire, want to test a new market or segment, or lack someone to manage SDRs. It is less suited if you already have a strong, well-managed SDR team with capacity."),
        ("Do outsourced SDRs make cold calls?", "GTM Managers focuses on email, LinkedIn, buying signals and warm introductions, which reach senior B2B buyers across time zones. Calls can be part of follow-up where they fit the market."),
    ],
    service="Outsourced SDR services",
    related=["vs/in-house-sdr-team", "appointment-setting-agency", "guides/sdr-vs-bdr", "b2b-lead-generation-agency"],
)

page(
    slug="gtm-consulting", group="Services", nav="GTM consulting", published=R7,
    title="GTM Strategy Consultants for B2B and Startups | GTM Managers",
    desc="GTM consulting that goes past the plan: a senior consultant defines your market, ICP, positioning and channels, then runs the outbound that proves it.",
    keywords="GTM consulting, GTM strategy consultants, GTM strategy services, GTM strategy agency for B2B, GTM strategy specialists for startups, affordable GTM consultants, B2B GTM consultants, go-to-market consultant, GTM advisory, hire GTM lead generation experts",
    eyebrow="GTM consulting",
    h1='GTM consulting that ends in <span class="serif">booked calls.</span>',
    answer="GTM Managers offers go-to-market consulting with execution attached. A senior GTM consultant works with you on market choice, ideal customer profile, positioning, pricing logic and channel plan, then our team runs the outbound email, LinkedIn and AI-search work that tests it with real buyers. You get a strategy that is proven by qualified meetings, not only a slide deck.",
    sections=[
        ("What GTM consulting covers", ul([
            "<b>Market selection</b>: which country or segment to start with, and why.",
            "<b>Ideal customer profile</b>: companies, roles and buying signals (<a href=\"/guides/ideal-customer-profile/\">ICP guide</a>).",
            "<b>Positioning and messaging</b>: problem, outcome, proof and differentiation.",
            "<b>GTM motion and channels</b>: sales-led, product-led or marketing-led, and which channels first.",
            "<b>Metrics</b>: what to review weekly and what counts as a qualified meeting.",
        ])),
        ("Consulting only vs consulting plus execution", table(["", "Strategy-only consultant", "GTM Managers"], [
            ["Deliverable", "Strategy document and recommendations", "Strategy plus running campaigns"],
            ["Proof", "Assumptions", "Replies and qualified meetings from real buyers"],
            ["After the engagement", "Your team must execute", "A working channel and playbook you own"]])),
        ("Typical engagements", ul([
            "A European or Asian company entering the <a href=\"/us-market-entry/\">US</a> or <a href=\"/uk-market-entry/\">UK</a>.",
            "A startup moving from founder-led sales to a repeatable channel.",
            "An enterprise opening a new region or segment (<a href=\"/enterprise-lead-generation/\">enterprise</a>).",
            "A product launch that needs pipeline in its first months.",
        ])),
        ("Planning templates", "<p>If you want to do it yourself first, use our <a href=\"/guides/go-to-market-plan-template/\">go-to-market plan template</a> and <a href=\"/guides/go-to-market-strategy/\">GTM strategy guide</a>.</p>"),
    ],
    faq=[
        ("What does a GTM consultant do?", "A GTM consultant helps a company decide which market and customer to target, how to position the product, which channels to use and how to measure success. GTM Managers also runs the outreach that tests the plan."),
        ("When should you hire a go-to-market consultant?", "Before entering a new market, launching a new product, or when founder-led sales has stalled and you need a repeatable channel."),
        ("What is the difference between a GTM consultant and a GTM agency?", "A consultant advises; an agency executes. GTM Managers does both: strategy from a senior GTM manager, and a team that runs the campaigns."),
    ],
    service="Go-to-market consulting",
    related=["go-to-market-agency", "hire-a-gtm-manager", "guides/go-to-market-plan-template", "guides/go-to-market-strategy"],
)

page(
    slug="account-based-outreach", group="Services", nav="Account-based outreach (ABM)", published=R7,
    title="Account-Based Outreach & ABM Outbound Agency | GTM Managers",
    desc="Account-based outreach for B2B: named target accounts, several decision-makers each, researched email and LinkedIn messages, and meetings with buying committees.",
    keywords="account-based outreach, ABM outbound, account-based marketing agency, ABM agency, account-based selling, target account outreach, multi-threading outreach, enterprise ABM",
    eyebrow="Account-based outreach",
    h1='Every account you want, <span class="serif">one by one.</span>',
    answer="Account-based outreach focuses outbound on a named list of target accounts instead of a broad market. GTM Managers researches each account, maps the buying committee, writes messages for each role, runs coordinated email and LinkedIn outreach and warm introductions, and books meetings. It suits B2B companies with high deal values and a defined list of companies they want to win.",
    sections=[
        ("How account-based outreach works", ol([
            "<b>Choose the accounts</b>: tiered by fit and value, usually a few dozen to a few hundred.",
            "<b>Map the buying committee</b>: economic buyer, champion, technical evaluator, procurement.",
            "<b>Research</b>: priorities, recent news, hiring and public statements per account.",
            "<b>Coordinate outreach</b>: role-specific messages on email and LinkedIn, plus <a href=\"/network-led-outreach/\">warm introductions</a> where they exist.",
            "<b>Meet and expand</b>: meetings booked, then more contacts in the same account.",
        ])),
        ("Account-based vs volume outbound", table(["", "Volume outbound", "Account-based outreach"], [
            ["Target", "A segment of many companies", "A named list of accounts"],
            ["Personalisation", "By segment and role", "By account and person"],
            ["Contacts per company", "Usually one or two", "Several across the buying committee"],
            ["Best for", "Mid-market and smaller deals", "Enterprise and high-value deals"]])),
        ("Where it works best", "<p>Enterprise software, IT services, industrial suppliers and any business where one customer is worth a lot. See <a href=\"/enterprise-lead-generation/\">enterprise lead generation</a>.</p>"),
    ],
    faq=[
        ("What is account-based outreach?", "Outbound prospecting aimed at a named list of target companies, contacting several people in each account with messages researched for that account and role."),
        ("Is account-based outreach the same as ABM?", "It is the outbound part of account-based marketing (ABM). ABM can also include ads, events and content aimed at the same accounts; GTM Managers runs the outreach and meeting side."),
        ("How many accounts should an ABM list have?", "It depends on deal size and team capacity. Many B2B companies start with a few dozen top-tier accounts and a larger second tier with lighter personalisation."),
    ],
    service="Account-based outreach",
    related=["enterprise-lead-generation", "network-led-outreach", "guides/ideal-customer-profile", "guides/buying-signals"],
)

industry("lead-generation-for-startups", "Lead generation for startups",
         "B2B Lead Generation for Startups | GTM Managers",
         "Lead generation for B2B startups: move beyond founder-led sales with outbound email, LinkedIn, warm intros and AI search that book qualified calls.",
         "lead generation for startups, B2B startup lead generation, startup go-to-market, startup outbound, how startups get first customers, founder-led sales, startup sales outsourcing",
         'Beyond founder-led <span class="serif">sales.</span>',
         f"GTM Managers helps B2B startups turn founder-led sales into a repeatable pipeline. We narrow the ideal customer, write outreach from the founder's voice, run email and LinkedIn outreach and warm introductions, publish pages AI assistants cite, and book qualified calls in {MARKETS}, so the founder spends time on calls rather than prospecting.",
         ["Early adopters with the exact problem you solve.", "Decision-makers at companies like your first happy customers.", "Investors' and advisors' networks, through warm introductions."],
         ["Founder voice: early buyers respond to founders, so outreach is written for and sent from the founder's profile.", "One market and one buyer first; expand only after the channel works.", "Learn from every reply: objections shape positioning and product.", "Cheap credibility: comparison pages, a clear about page and accurate AI-assistant answers."],
         [("How do B2B startups get their first customers?", "Usually through the founder's network, targeted outbound to a narrow ideal customer, and warm introductions from investors and advisors. GTM Managers runs this as a system so it does not depend on the founder's spare time."),
          ("When should a startup outsource lead generation?", "Once the product works for a few customers and the founder can describe who buys it, but has no time or team to prospect consistently."),
          ("Can outreach go out under the founder's name?", "Yes. Founder-voice outreach often works best for startups. Every message is approved by you before it is sent.")])

industry("lead-generation-for-fintech", "Lead generation for fintech",
         "Fintech Lead Generation Agency | B2B Outbound",
         "B2B lead generation for fintech companies: reach finance leaders, banks and payment teams with compliant, credible outreach that books qualified meetings.",
         "fintech lead generation, fintech marketing agency, B2B fintech outbound, sell to banks, sell to CFOs, payments lead generation, regtech lead generation, fintech go-to-market",
         'Credible outreach for <span class="serif">fintech.</span>',
         f"GTM Managers runs B2B lead generation for fintech companies. We reach CFOs, finance operations, treasury, payments, risk and compliance leaders, lead with proof, security and regulatory readiness, run email and LinkedIn outreach you approve, and book qualified meetings with banks, fintechs and corporate finance teams in {MARKETS}.",
         ["CFOs, controllers, treasury and finance operations leaders.", "Heads of payments, risk, compliance and fraud.", "Banks, lenders, insurers, payment companies and other fintechs."],
         ["Trust first: security certifications, regulatory status and reference customers in the first messages.", "Precise language: finance buyers punish vague claims.", "Longer cycles: plan for several stakeholders, including risk and procurement.", "Country-specific rules for B2B email; see <a href=\"/guides/gdpr-cold-email/\">GDPR and cold email</a>."],
         [("How do fintech companies generate B2B leads?", "Through targeted outbound to finance, payments and risk leaders, warm introductions, partnerships and credible content. GTM Managers runs outbound and introductions and books qualified meetings."),
          ("Can you reach banks and financial institutions?", "Yes, with account-based outreach to named institutions and several roles in each, since bank deals involve buying committees.")])

industry("lead-generation-for-cybersecurity", "Lead generation for cybersecurity",
         "Cybersecurity Lead Generation: Outbound to CISOs",
         "B2B lead generation for cybersecurity companies: reach CISOs and security leaders with specific, non-alarmist outreach and book qualified meetings.",
         "cybersecurity lead generation, cybersecurity marketing agency, sell to CISOs, security vendor outbound, cybersecurity go-to-market, infosec lead generation, MSSP lead generation",
         'Get past the CISO\'s <span class="serif">inbox.</span>',
         f"GTM Managers runs lead generation for cybersecurity vendors and service providers. We reach CISOs, security architects and IT leaders with specific, evidence-based messages rather than fear, use signals such as new security leaders and hiring to time outreach, run email and LinkedIn you approve, and book qualified meetings in {MARKETS}.",
         ["CISOs, heads of security and security architects.", "CIOs, CTOs and IT directors at companies without a dedicated security team.", "Risk, compliance and audit leaders."],
         ["Specific over scary: name the problem and the outcome; avoid fear-based claims.", "Proof that matters to security buyers: integrations, certifications and comparable customers.", "Signals: a new CISO, security hiring, audits and compliance deadlines.", "Peer credibility: warm introductions and practitioner-to-practitioner messaging."],
         [("How do cybersecurity companies get leads?", "Through targeted outbound to security leaders timed by buying signals, partnerships with MSPs and resellers, warm introductions and technical content. GTM Managers runs the outbound and introductions."),
          ("Do CISOs respond to cold email?", "Generic vendor email is widely ignored. Short, specific messages tied to a real trigger, sent to a well-defined list, perform far better than volume sending.")])

R9 = "2026-12-08"

industry("lead-generation-for-logistics", "Lead generation for logistics & supply chain",
         "Logistics Lead Generation Agency | Freight & Supply Chain",
         "B2B lead generation for logistics, freight and supply-chain companies: reach operations, procurement and supply-chain leaders and book qualified meetings.",
         "logistics lead generation, freight lead generation, supply chain lead generation, 3PL sales leads, logistics software outbound, freight broker leads, logistics cold email",
         'Reach the people who <span class="serif">move the freight.</span>',
         f"GTM Managers runs B2B lead generation for logistics providers, freight forwarders, 3PLs and supply-chain software companies. We reach heads of operations, procurement and supply chain, time outreach to signals such as new warehouses, expansion and leadership changes, run email and LinkedIn you approve, and book qualified meetings in {MARKETS}.",
         ["Heads of operations, logistics and supply chain.", "Procurement and purchasing leaders who choose carriers, 3PLs and software.", "COOs and CFOs at shippers, manufacturers, retailers and D2C brands."],
         ["Operational specifics beat slogans: lanes, transit times, capacity, visibility and cost per shipment.", "Signals: new warehouses or sites, expansion into a region, new operations leaders, hiring for logistics roles.", "Timing around contract and tender cycles, which often decide when a buyer will switch.", "Peer proof from the same industry and lane, since logistics buyers trust what has worked for similar shippers."],
         [("How do logistics companies get B2B leads?", "Mostly through targeted outbound to operations and procurement leaders, tender and RFP participation, referrals and partnerships. GTM Managers runs the outbound: list building, signal timing, email and LinkedIn, reply handling and booked meetings."),
          ("Does cold email work for freight and 3PL sales?", "Yes, when it is specific. A short message tied to a real trigger, such as a new site or a lane the prospect ships, performs far better than a generic capabilities pitch."),
          ("Can you reach supply-chain buyers outside our home market?", f"Yes. We run outreach in {MARKETS}, in the buyer's time zone and with the tone each market expects.")])

industry("lead-generation-for-hr-tech", "Lead generation for HR tech",
         "HR Tech Lead Generation | Outbound to HR Leaders",
         "B2B lead generation for HR software and HR services: reach CHROs, people leaders and talent heads with relevant outreach and book qualified demos.",
         "HR tech lead generation, HR software lead generation, sell to CHROs, HR SaaS outbound, people ops software marketing, recruiting software leads, HR tech go-to-market",
         'More demos with the people who <span class="serif">run people.</span>',
         f"GTM Managers runs lead generation for HR software and HR service companies. We reach CHROs, heads of people, talent acquisition and HR operations, use signals such as hiring surges, new HR leaders and expansion to time outreach, run email and LinkedIn you approve, and book qualified demos in {MARKETS}.",
         ["CHROs, chief people officers and heads of HR.", "Talent acquisition, recruiting and HR operations leaders.", "Finance and IT stakeholders who sign off on HR software."],
         ["Signals: rapid hiring, a new people leader, office openings, funding rounds and restructuring.", "Outcome language HR leaders use: time to hire, retention, employee experience and admin hours saved.", "Respect for HR buyers' inboxes: short, relevant messages instead of volume.", "Local rules and norms: employment and data-protection expectations differ across the US, UK and Europe."],
         [("How do HR tech companies generate leads?", "Through outbound to HR and talent leaders timed by hiring and leadership signals, partnerships with payroll and HR platforms, events and content. GTM Managers runs the outbound and books qualified demos."),
          ("Who should HR software outreach target?", "Usually the head of people or talent for the problem, plus the finance or IT stakeholder who approves the purchase. We map these roles with you before launch.")])

industry("lead-generation-for-consulting-firms", "Lead generation for consulting firms",
         "Lead Generation for Consulting Firms | B2B Client Acquisition",
         "Client acquisition for consulting firms: senior-to-senior outreach, warm introductions and booked calls with the executives who hire consultants.",
         "lead generation for consulting firms, consulting client acquisition, how to get consulting clients, management consulting lead generation, advisory firm business development, B2B consulting outreach",
         'Win consulting clients without <span class="serif">waiting for referrals.</span>',
         f"GTM Managers runs client acquisition for consulting and advisory firms. We identify the executives who hire firms like yours, time outreach to triggers such as new leaders, funding, expansion and transformation programmes, run senior-to-senior email and LinkedIn in your partners' voice, and book qualified conversations in {MARKETS}.",
         ["C-level executives and functional heads who commission consulting work.", "Leaders newly in role, who often bring in outside help in their first months.", "Private-equity operating partners and portfolio companies."],
         ["Expertise first: a specific point of view on the buyer's problem earns the reply, not a list of services.", "Senior-to-senior messaging from partners' own profiles, with a named person behind every message.", "Triggers: new executives, funding, acquisitions, market entry and regulatory change.", "Warm paths: introductions through mutual connections and alumni networks; see <a href=\"/network-led-outreach/\">network-led outreach</a>."],
         [("How do consulting firms get new clients?", "Most rely on referrals and repeat work. Adding a steady outbound channel, timed by triggers such as new executives and funding, makes growth less dependent on who happens to refer you. GTM Managers runs that channel and books the conversations."),
          ("Does outbound work for high-value consulting services?", "Yes, when it is senior, specific and low-volume. A short message from a partner with a relevant point of view starts a conversation; a services brochure does not."),
          ("Will outreach go out in our partners' names?", "Yes, with their approval. Messages are written in each partner's voice and nothing sends without sign-off.")])

for _p in PAGES:
    if _p["slug"] in ("lead-generation-for-logistics", "lead-generation-for-hr-tech", "lead-generation-for-consulting-firms"):
        _p["published"] = R9

R11 = "2026-12-09"

page(
    slug="guides/types-of-go-to-market-strategy", group="Guides", nav="Types of GTM strategy", published=R11,
    title="8 Types of Go-To-Market Strategy (GTM Motions) Explained",
    desc="The eight main types of go-to-market strategy: sales-led, product-led, marketing-led, partner-led, account-based, outbound-led, community-led and ecosystem-led.",
    keywords="types of go-to-market strategy, GTM motions, types of GTM strategy, go-to-market models, sales-led vs product-led, GTM motion examples, partner-led growth, account-based GTM, community-led growth",
    eyebrow="Guide",
    h1='8 types of go-to-market <span class="serif">strategy.</span>',
    answer="The main types of go-to-market (GTM) strategy, also called GTM motions, are sales-led, product-led, marketing-led, partner-led, account-based, outbound-led, community-led and ecosystem-led. They differ in how buyers first meet the product and who does the selling. Most B2B companies run one primary motion and add a second once the first reliably produces pipeline.",
    sections=[
        ("The eight GTM motions compared", table(["Motion", "How buyers arrive", "Works best when", "Main risk"], [
            ["Sales-led", "Sales conversations, demos and proposals", "Deals are large and several people decide", "High cost per deal; slow to scale"],
            ["Product-led", "Free trial or freemium, self-serve upgrade", "One user can see value quickly without help", "Many free users who never pay"],
            ["Marketing-led (inbound)", "Search, content, ads and events", "Buyers already search for the category", "Slow to build; competitive keywords"],
            ["Partner-led (channel)", "Resellers, distributors, integrators and referrals", "Partners already own the buyer relationship", "Less control over message and margin"],
            ["Account-based", "Coordinated outreach to a named list of accounts", "A small number of large accounts matter most", "Long cycles; needs tight sales and marketing"],
            ["Outbound-led", "Cold email, LinkedIn and calls to a defined ICP", "The buyer is easy to identify but does not search for you", "Deliverability and message quality"],
            ["Community-led", "Communities, user groups and practitioners", "Users talk to each other about the problem", "Hard to attribute; slow"],
            ["Ecosystem-led", "Marketplaces and platforms such as app stores", "The product extends a platform buyers already use", "Platform dependency"]])),
        ("How to choose your GTM motion", ol([
            "<b>Start from deal size.</b> Large, multi-stakeholder deals point to sales-led, account-based or outbound-led. Low-price, single-user products point to product-led.",
            "<b>Ask how buyers look for you today.</b> If they search for the category, invest in marketing-led and AI search. If they do not, go to them with outbound or partners.",
            "<b>Check who already owns the relationship.</b> If distributors or platforms sit between you and the buyer, partner-led or ecosystem-led may be faster.",
            "<b>Pick one primary motion</b>, prove it in one market, then add a second.",
        ]) + "<p>Turn the choice into a plan with the free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a>.</p>"),
        ("Common combinations", ul([
            "<b>Product-led + sales-led</b>: self-serve for small teams, sales for larger accounts that show usage.",
            "<b>Outbound-led + marketing-led</b>: outbound fills the pipeline now while search and AI-search pages compound.",
            "<b>Account-based + partner-led</b>: for enterprise deals in a new region, where local partners open doors.",
        ])),
        ("Can GTM Managers run it?", "<p>GTM Managers runs outbound-led, account-based and network-led motions, plus the <a href=\"/ai-search-optimization/\">AI-search</a> side of marketing-led, for B2B companies in the US, UK, Europe, Japan and the Middle East. See <a href=\"/go-to-market-agency/\">GTM agency</a>.</p>"),
    ],
    faq=[
        ("What are the types of go-to-market strategy?", "The main types are sales-led, product-led, marketing-led, partner-led, account-based, outbound-led, community-led and ecosystem-led. Each describes how buyers first meet the product and who does the selling."),
        ("What is a GTM motion?", "A GTM motion is the repeatable way a company acquires customers, such as sales-led, product-led or partner-led. A company's GTM strategy usually combines one primary motion with one secondary motion."),
        ("What is the difference between sales-led and product-led growth?", "In sales-led growth, salespeople create and close deals. In product-led growth, the product itself drives adoption through a free trial or freemium plan, and users upgrade on their own."),
        ("Which GTM motion is best for B2B?", "It depends on deal size and how buyers search. Larger B2B deals usually need sales-led, account-based or outbound-led motions; low-priced tools a single user can adopt suit product-led."),
    ],
    related=["guides/go-to-market-strategy", "free-tools/gtm-plan-generator", "account-based-outreach", "guides/what-is-outbound-lead-generation"],
)

page(
    slug="guides/gtm-metrics", group="Guides", nav="GTM metrics and KPIs", published=R11,
    title="GTM Metrics: 12 Go-To-Market KPIs and How to Calculate Them",
    desc="The go-to-market metrics B2B teams track, with formulas: pipeline, meetings, reply and conversion rates, win rate, sales cycle, CAC, payback, LTV:CAC and NRR.",
    keywords="GTM metrics, go-to-market metrics, GTM KPIs, go-to-market KPIs, how to measure GTM success, B2B sales metrics, CAC payback, LTV to CAC ratio, pipeline coverage, outbound metrics",
    eyebrow="Guide",
    h1='GTM metrics that show <span class="serif">what is working.</span>',
    answer="Go-to-market (GTM) metrics measure whether a GTM strategy is producing revenue efficiently. Early on, track leading indicators: qualified meetings, reply and conversion rates, and pipeline created. As deals close, add win rate, sales cycle length, customer acquisition cost (CAC), CAC payback, LTV:CAC and net revenue retention. Opens and clicks are not GTM metrics.",
    sections=[
        ("The 12 GTM metrics, with formulas", table(["Metric", "Formula", "What it tells you"], [
            ["Qualified meetings", "Count of held meetings that meet your qualification bar", "Whether the top of the funnel works"],
            ["Reply rate", "Replies / prospects contacted", "Whether targeting and copy land"],
            ["Positive reply rate", "Interested replies / all replies", "Whether the offer resonates"],
            ["Meeting-to-opportunity rate", "Opportunities / qualified meetings held", "Whether meetings are with the right buyers"],
            ["Pipeline created", "Sum of opportunity value created in a period", "Future revenue being built"],
            ["Pipeline coverage", "Open pipeline / revenue target for the period", "Whether there is enough pipeline to hit the target"],
            ["Win rate", "Deals won / deals closed (won + lost)", "Sales effectiveness and fit"],
            ["Sales cycle length", "Average days from opportunity to close", "How fast revenue arrives"],
            ["Average contract value (ACV)", "Total contract value / number of contracts, per year", "Deal size and pricing power"],
            ["Customer acquisition cost (CAC)", "Sales and marketing cost / new customers", "What a customer costs to win"],
            ["CAC payback", "CAC / (monthly revenue per customer x gross margin)", "Months to earn back acquisition cost"],
            ["LTV:CAC and NRR", "Customer lifetime value / CAC; (starting revenue + expansion - churn - contraction) / starting revenue", "Whether growth is profitable and customers grow"]])),
        ("Which metrics to watch at each stage", table(["Stage", "Focus on", "Review"], [
            ["First 90 days in a market", "Reply rate, positive replies, qualified meetings", "Weekly"],
            ["Pipeline building", "Pipeline created, meeting-to-opportunity, coverage", "Weekly to monthly"],
            ["Revenue and scale", "Win rate, sales cycle, CAC, payback, LTV:CAC, NRR", "Monthly to quarterly"]])
            + "<p>Work out the volume behind your meeting target with the free <a href=\"/free-tools/outbound-pipeline-calculator/\">outbound pipeline calculator</a>.</p>"),
        ("Metrics that mislead", ul([
            "<b>Email opens</b>: privacy features in mail apps make open tracking unreliable.",
            "<b>Leads or MQLs without a qualification bar</b>: volume that sales cannot use.",
            "<b>Meetings booked but not held</b>: count meetings that happened with the right person.",
            "<b>Blended CAC across very different segments</b>: hides which market or channel is profitable.",
        ])),
        ("How GTM Managers reports", "<p>We report <a href=\"/b2b-lead-generation-agency/\">qualified booked calls</a>, replies by segment and message, and pipeline created, in a weekly review with your <a href=\"/gtm-manager/\">GTM manager</a>.</p>"),
    ],
    faq=[
        ("What are GTM metrics?", "GTM metrics measure whether a go-to-market strategy works: leading indicators such as qualified meetings, reply rates and pipeline created, and outcome metrics such as win rate, sales cycle, CAC, CAC payback, LTV:CAC and net revenue retention."),
        ("How do you measure GTM success?", "In the first months, by qualified meetings and pipeline created in the target market. Later, by revenue efficiency: win rate, CAC payback and LTV:CAC."),
        ("What is a good LTV to CAC ratio?", "A ratio of about 3:1 is an often-cited rule of thumb for SaaS, meaning a customer is worth three times what it cost to acquire. The right target depends on margins, cash and growth goals."),
        ("How do you calculate CAC payback?", "Divide customer acquisition cost by the monthly revenue per customer multiplied by gross margin. The result is the number of months it takes to earn back what you spent to win the customer."),
    ],
    related=["guides/go-to-market-strategy", "free-tools/outbound-pipeline-calculator", "guides/types-of-go-to-market-strategy", "b2b-lead-generation-agency"],
)

page(
    slug="guides/go-to-market-vs-marketing-strategy", group="Guides", nav="Go-to-market vs marketing strategy", published=R11,
    title="Go-To-Market vs Marketing Strategy, Sales and RTM: Differences",
    desc="How a go-to-market strategy differs from a marketing strategy, a sales strategy, route to market (RTM) and a business plan, with a side-by-side table.",
    keywords="go-to-market vs marketing, GTM vs marketing strategy, GTM vs sales, go-to-market vs sales strategy, GTM and RTM, route to market vs go to market, GTM vs business plan, difference between GTM and marketing",
    eyebrow="Guide",
    h1='Go-to-market vs marketing, sales <span class="serif">and RTM.</span>',
    answer="A go-to-market (GTM) strategy is a cross-functional plan for one launch or market move: which buyers, what message, what price, which channels and how success is measured. A marketing strategy is the ongoing plan for building demand and brand across the whole business. A sales strategy covers how deals are won. Route to market (RTM) is the distribution path a product takes to the buyer.",
    sections=[
        ("Side by side", table(["", "Scope", "Time frame", "Owned by", "Answers"], [
            ["Go-to-market strategy", "One product, launch, market or new way of selling", "A defined launch and the months after it", "Product, marketing, sales and operations together", "Who buys, why, at what price, through which channels, measured how"],
            ["Marketing strategy", "The whole company and brand", "Ongoing, usually annual", "Marketing", "How we build awareness and demand over time"],
            ["Sales strategy", "Pipeline and deals", "Ongoing, usually quarterly", "Sales", "Which accounts, which process, which quotas"],
            ["Route to market (RTM)", "The distribution path", "Changes rarely", "Commercial or channel teams", "Direct, distributors, resellers, marketplaces or retail"],
            ["Business plan", "The whole business", "Multi-year", "Founders and leadership", "Why the business exists and how it makes money"]])),
        ("GTM vs marketing strategy", "<p>A marketing strategy is the long-running plan for the brand: audiences, positioning, content and demand generation across every product. A GTM strategy is narrower and more time-bound: it takes one product or move into one market and coordinates product, marketing, sales and operations around it. Marketing is one input to GTM, alongside pricing, sales process and channels.</p>"),
        ("GTM vs sales strategy", "<p>A sales strategy decides how the sales team creates and closes deals: territories, target accounts, sales process and quotas. GTM sits above it and decides whether the product should be sold by a sales team at all, or through self-serve, partners or a marketplace. When the GTM motion is <a href=\"/guides/types-of-go-to-market-strategy/\">sales-led or outbound-led</a>, the sales strategy is the part of GTM that does most of the work.</p>"),
        ("GTM and RTM: what is the difference?", "<p>Route to market (RTM) is the path a product takes to the buyer: direct sales, distributors, resellers, retail, marketplaces or partners. The term is common in consumer goods and manufacturing. GTM includes the RTM choice, but also covers the buyer, positioning, pricing, launch and metrics. In short: RTM is <i>how the product gets there</i>; GTM is <i>the whole plan for winning buyers</i>. See <a href=\"/lead-generation-for-manufacturers/\">lead generation for manufacturers</a> for a partner- and distributor-led example.</p>"),
        ("What 'go to market' means as a verb", "<p>To <i>go to market</i> means to launch a product, or a new version of it, and start selling to customers. A company that is 'going to market in Germany' is starting to sell there. As an adjective, written with hyphens, <i>go-to-market</i> describes the plan and the teams involved: a go-to-market strategy, a go-to-market team. See <a href=\"/guides/what-is-gtm/\">what GTM means</a>.</p>"),
        ("Where to start", "<p>If you have a product and a market in mind, draft the plan with the free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a>, then follow the <a href=\"/guides/go-to-market-strategy/\">seven-step GTM strategy guide</a>.</p>"),
    ],
    faq=[
        ("What is the difference between go-to-market and marketing?", "Go-to-market is a cross-functional plan for launching one product or entering one market, covering buyer, positioning, pricing, channels, sales and metrics. Marketing is the ongoing work of building awareness and demand for the whole company. Marketing is one part of a GTM strategy."),
        ("What is GTM vs sales?", "GTM decides who to sell to, what to offer, at what price and through which channels. Sales is the team and process that wins deals within that plan. In a sales-led GTM motion, sales does most of the execution."),
        ("What is GTM and RTM?", "GTM (go-to-market) is the full plan for bringing a product to buyers. RTM (route to market) is the distribution path within it, such as direct sales, distributors, resellers or marketplaces."),
        ("What does 'to go to market' mean?", "To go to market means to launch a product and begin selling it to customers, either for the first time or in a new market."),
        ("Is a go-to-market strategy short-term or long-term?", "A GTM strategy is usually tied to a specific launch or market move and its first months, while a marketing strategy is ongoing. Successful GTM plans are then folded into the regular marketing and sales plans."),
    ],
    related=["guides/go-to-market-strategy", "guides/what-is-gtm", "guides/go-to-market-team", "guides/gtm-agency-vs-marketing-agency"],
)

page(
    slug="guides/go-to-market-team", group="Guides", nav="Go-to-market team", published=R11,
    title="Go-To-Market Team: Roles, Structure and Who Does What",
    desc="Who is on a go-to-market (GTM) team: product marketing, marketing, sales development, sales, customer success, RevOps and GTM engineering, and how small teams structure it.",
    keywords="go-to-market team, GTM team, go-to-market roles, GTM team structure, what does a go-to-market team do, go-to-market role, GTM org chart, GTM team for startups",
    eyebrow="Guide",
    h1='The go-to-market team: <span class="serif">who does what.</span>',
    answer="A go-to-market (GTM) team is the group of people who take a product to its buyers and turn demand into revenue. It usually spans product marketing, marketing, sales development, sales, customer success and revenue operations, often led by a GTM manager or head of GTM. Startups often start with a founder and one GTM lead; larger companies have a team per function.",
    sections=[
        ("GTM roles and what they own", table(["Role", "Owns", "Measured on"], [
            ["GTM manager or head of GTM", "The GTM plan: market, buyer, positioning, channels and pipeline", "Qualified pipeline and revenue (<a href=\"/gtm-manager/\">role guide</a>)"],
            ["Product marketing", "Positioning, messaging, launches and sales materials", "Launch adoption, win rate"],
            ["Marketing (demand generation)", "Content, search, AI search, ads and events", "Pipeline from inbound"],
            ["Sales development (SDR/BDR)", "Prospecting and booking first meetings", "Qualified meetings held (<a href=\"/guides/sdr-vs-bdr/\">SDR vs BDR</a>)"],
            ["Sales (account executives)", "Discovery, demos, proposals and closing", "Win rate, revenue, sales cycle"],
            ["Customer success", "Onboarding, retention and expansion", "Net revenue retention, churn"],
            ["Revenue operations (RevOps)", "CRM, data, reporting and process", "Data quality, forecast accuracy"],
            ["GTM engineering", "Enrichment, signals and outbound automation", "System reliability, speed (<a href=\"/guides/what-is-a-gtm-engineer/\">guide</a>)"]])),
        ("What a go-to-market team does", ol([
            "<b>Chooses the market and buyer</b> and writes down the <a href=\"/guides/ideal-customer-profile/\">ideal customer profile</a>.",
            "<b>Positions and prices</b> the product for that buyer.",
            "<b>Creates demand</b> through outbound, content, AI search, partners and events.",
            "<b>Converts it</b> into meetings, opportunities and closed deals.",
            "<b>Keeps and grows customers</b> through onboarding and expansion.",
            "<b>Measures it</b> with the <a href=\"/guides/gtm-metrics/\">GTM metrics</a> that matter at each stage.",
        ])),
        ("GTM team structure by company stage", table(["Stage", "Typical team", "Common gap"], [
            ["Pre-launch or first customers", "Founder plus one GTM lead or outside help", "Time to prospect consistently"],
            ["Early traction", "GTM lead, one or two SDRs or AEs, part-time marketing", "Repeatable outbound and reporting"],
            ["Scaling", "Separate marketing, SDR, sales, customer success and RevOps teams", "Alignment between teams on one ICP and one definition of qualified"],
            ["Entering a new region", "Existing team plus local partners or an outside team", "Local market knowledge and language"]])),
        ("In-house, fractional or outsourced?", "<p>Companies that cannot yet justify a full team often hire a <a href=\"/hire-a-gtm-manager/\">fractional GTM manager</a> or an <a href=\"/outsourced-sdr/\">outsourced SDR service</a> to cover strategy and sales development, then hire in-house once a channel is proven. See <a href=\"/guides/fractional-vs-full-time-gtm-manager/\">fractional vs full-time</a> and <a href=\"/gtm-as-a-service/\">GTM as a service</a>.</p>"),
    ],
    faq=[
        ("What does a go-to-market team do?", "A go-to-market team takes a product to its buyers: it chooses the market and customer, positions and prices the product, creates demand, converts it into deals, keeps customers and measures the results."),
        ("Who is on a GTM team?", "Typically product marketing, marketing, sales development (SDRs or BDRs), sales (account executives), customer success and revenue operations, often with a GTM manager or head of GTM leading the plan."),
        ("What is a go-to-market role?", "A go-to-market role is any job focused on bringing a product to buyers and turning demand into revenue, such as GTM manager, product marketing manager, SDR, account executive, RevOps or GTM engineer."),
        ("Who leads go-to-market in a startup?", "Usually a founder, often with one GTM lead or a fractional GTM manager, until there is enough pipeline to hire dedicated sales and marketing people."),
    ],
    related=["gtm-manager", "guides/go-to-market-vs-marketing-strategy", "hire-a-gtm-manager", "guides/what-is-a-gtm-engineer"],
)

R12 = "2026-12-09"

page(
    slug="guides/how-to-get-leads-for-your-business", group="Guides", nav="How to get leads for your business", published=R12,
    title="How to Get Leads for Your Business: Free and Paid Ways",
    desc="How to get leads for your business: free and paid lead generation for B2B and local companies, the 5-minute rule, follow-ups, and free lead generation tools.",
    keywords="leads for my business, how to get leads for my business, get leads for my business free, find leads for my business, how to generate leads for my business, free lead generation, leads for my business online, 5 minute rule for leads, B2B lead generation tools free",
    eyebrow="Guide",
    h1='How to get leads for <span class="serif">your business.</span>',
    answer="To get leads for your business, first decide who buys from you. Local and consumer businesses get most leads from Google Business Profile, local ads, referrals and social content. B2B companies get them from targeted cold email, LinkedIn outreach, warm introductions and search visibility. Pick one or two channels, reply to every enquiry within minutes, and follow up until each lead says yes or no.",
    sections=[
        ("Do you sell to businesses or local customers?", table(["", "Local and consumer (B2C)", "B2B"], [
            ["Who buys", "People near you or online shoppers", "Companies, through one or more decision-makers"],
            ["Best free channels", "Google Business Profile, reviews, referrals, social posts", "LinkedIn, warm introductions, answer pages for Google and AI assistants"],
            ["Best paid channels", "Local search ads, social ads", "Outbound email and LinkedIn, run in-house or by an agency"],
            ["What a lead looks like", "A call, message or booking", "A reply from the right role who agrees to a meeting"]])
            + "<p>GTM Managers works with B2B companies only. If you sell to consumers nearby, start with Google Business Profile and Google's own guide to local lead generation.</p>"),
        ("How do I get leads for free?", ol([
            "<b>Ask past customers for referrals</b> and introductions, with a specific request: who, and why now.",
            "<b>Follow up old enquiries and lost quotes</b> every few months with a clear reason to talk again.",
            "<b>Use your network</b>: a short list of people who know your buyers can open doors cold outreach cannot. See <a href=\"/network-led-outreach/\">network-led outreach</a>.",
            "<b>Post on LinkedIn</b> from the founder's profile about the problems your buyers have, then message people who engage. See <a href=\"/guides/linkedin-prospecting/\">LinkedIn prospecting</a>.",
            "<b>Publish answer pages</b> for the questions buyers type into Google and AI assistants. See <a href=\"/guides/how-to-get-recommended-by-chatgpt/\">how to get recommended by ChatGPT</a>.",
            "<b>Keep a listing up to date</b>: Google Business Profile for local, directories and review sites for B2B.",
        ])),
        ("Paid ways to get leads", table(["Option", "How it works", "Best for"], [
            ["Search ads", "Pay per click on searches with buying intent", "Categories buyers already search for"],
            ["Social and LinkedIn ads", "Pay to show offers to a targeted audience", "Building awareness with a defined audience"],
            ["Outbound email and LinkedIn", "Contact a defined list of decision-makers first", "B2B buyers who do not search for you yet (<a href=\"/guides/what-is-outbound-lead-generation/\">guide</a>)"],
            ["Lead generation agency", "An outside team finds buyers and books meetings", "Teams without time to prospect (<a href=\"/guides/lead-generation-agency-pricing/\">pricing models</a>)"],
            ["Bought lead lists", "A list of contacts for sale", "Rarely worth it: often outdated, unverified, and risky under GDPR in Europe"]])),
        ("What is the 5-minute rule for leads?", "<p>The 5-minute rule is a sales guideline: reply to a new inbound lead within five minutes, while the person is still at their desk and still thinking about the problem. The longer you wait, the more likely they talk to a competitor or forget they asked. Route every form, call and message to one person, reply by phone or email straight away, and offer a time to talk.</p>"),
        ("Follow up until you get an answer", ul([
            "Keep every lead in one place: a free CRM is enough to start.",
            "Most buyers do not reply to the first message. Plan several useful follow-ups over a few weeks.",
            "Stop when someone says no or asks you to, and record it.",
            "Measure meetings and sales, not form fills or clicks. See <a href=\"/guides/gtm-metrics/\">GTM metrics</a>.",
        ])),
        ("Free lead generation tools", table(["Tool type", "What it does", "Free options"], [
            ["CRM", "Tracks leads, follow-ups and deals", "HubSpot's free CRM; free tiers of other CRMs"],
            ["Contact data", "Finds B2B decision-makers and emails", "Free plans from Apollo.io and Hunter, with monthly limits"],
            ["LinkedIn", "Finds and messages buyers", "A free LinkedIn profile and company page"],
            ["Local listing", "Shows your business in Google Search and Maps", "Google Business Profile"],
            ["Search visibility", "Shows which searches find your site", "Google Search Console, Bing Webmaster Tools"],
            ["Outbound planning", "Checks domains and plans volume", "Our free <a href=\"/free-tools/cold-email-domain-checker/\">cold email domain checker</a> and <a href=\"/free-tools/outbound-pipeline-calculator/\">pipeline calculator</a>"]])
            + "<p>Free plans and limits change; check each vendor's current pricing. Always verify emails before sending to protect deliverability.</p>"),
        ("Want B2B leads done for you?", "<p>GTM Managers is a <a href=\"/b2b-lead-generation-agency/\">B2B lead generation agency</a>: a senior GTM manager finds your buyers, runs outbound email and LinkedIn from warmed domains, answers replies and books qualified calls in the <a href=\"/b2b-lead-generation-usa/\">US</a>, <a href=\"/b2b-lead-generation-uk/\">UK</a>, <a href=\"/b2b-lead-generation-europe/\">Europe</a>, Japan and the Middle East.</p>"),
    ],
    faq=[
        ("How can I get leads for my business?", "Decide whether you sell to local consumers or to businesses, then pick one or two matching channels: Google Business Profile, referrals and local ads for local businesses; targeted cold email, LinkedIn and warm introductions for B2B. Reply fast and follow up consistently."),
        ("How do I get leads for my business for free?", "Ask past customers for referrals, follow up old enquiries, use your network for introductions, post on LinkedIn, keep Google Business Profile or directory listings current, and publish pages that answer your buyers' questions in Google and AI assistants."),
        ("What is the 5 minute rule for leads?", "The 5-minute rule says to respond to a new inbound lead within five minutes of the enquiry, while their interest is highest. Fast replies make it more likely you reach the person before they move on or contact a competitor."),
        ("Can ChatGPT generate leads?", "ChatGPT does not have its own database of contacts, but it can help research target companies, draft outreach and define your ideal customer. It can also send you leads when it recommends your business in answers. See <a href=\"/guides/chatgpt-for-lead-generation/\">ChatGPT for lead generation</a>."),
        ("Should I buy leads for my business?", "Usually not. Bought lists are often outdated and unverified, they hurt email deliverability, and in Europe they can be hard to use lawfully under GDPR. Building a targeted list yourself or with an agency is safer."),
        ("What are the best free lead generation websites?", "For B2B: LinkedIn, the free plans of contact-data tools such as Apollo.io and Hunter, and a free CRM such as HubSpot. For local businesses: Google Business Profile and review sites."),
    ],
    service="B2B lead generation",
    related=["guides/how-to-get-more-b2b-leads", "guides/chatgpt-for-lead-generation", "b2b-lead-generation-agency", "guides/what-is-outbound-lead-generation"],
)

page(
    slug="guides/chatgpt-for-lead-generation", group="Guides", nav="ChatGPT for lead generation", published=R12,
    title="Can ChatGPT Generate Leads? Using AI for Lead Generation",
    desc="What ChatGPT and other AI assistants can and cannot do for lead generation: research, ICPs, outreach drafts, and getting your business recommended in AI answers.",
    keywords="can ChatGPT generate leads, ChatGPT lead generation, AI lead generation, leads AI, how to use ChatGPT for lead generation, ChatGPT prompts for lead generation, AI for B2B prospecting, get leads from ChatGPT",
    eyebrow="Guide",
    h1='Can ChatGPT <span class="serif">generate leads?</span>',
    answer="ChatGPT cannot hand you a verified list of leads: it has no contact database of its own, and names or emails it suggests must be checked. It is useful for lead generation in two other ways. It speeds up research, ideal customer profiles and outreach drafts. And it can become a lead source itself when it recommends your company to buyers asking for a provider like you.",
    sections=[
        ("What ChatGPT can and cannot do", table(["Task", "Useful?", "Notes"], [
            ["Define your ideal customer profile", "Yes", "Give it your best customers and ask what they have in common (<a href=\"/guides/ideal-customer-profile/\">ICP guide</a>)"],
            ["Research target companies", "Yes, with checking", "Versions with web search can summarise public information; verify every fact"],
            ["Draft cold emails and LinkedIn messages", "Yes", "Edit for your voice and one specific trigger (<a href=\"/guides/cold-email-copywriting/\">copywriting guide</a>)"],
            ["Find contact emails", "No", "Use a contact-data tool and verify addresses before sending"],
            ["Send outreach at volume", "No", "Needs warmed domains and a sending tool (<a href=\"/guides/email-warmup/\">warm-up</a>)"],
            ["Recommend your business to buyers", "Yes, if you are visible", "Depends on clear, consistent information about you across the web"]])),
        ("Prompts that help", ol([
            "<b>ICP</b>: \"Here are my five best customers and why they bought. What do they have in common, and which other company types share those traits?\"",
            "<b>Account research</b>: \"Summarise what [company] does, who it sells to and any recent public news. List your sources.\"",
            "<b>Buying signals</b>: \"Which public events suggest a [company type] needs [your product] now?\" See <a href=\"/guides/buying-signals/\">buying signals</a>.",
            "<b>First draft</b>: \"Write a cold email under 90 words to a [role] at a [company type] that just [signal]. One problem, one proof point, one question.\"",
        ])),
        ("Getting leads from ChatGPT answers", "<p>Buyers increasingly ask AI assistants questions like \"best B2B lead generation agency for the UK\". To be named in those answers, publish clear pages that answer the questions buyers ask, keep your company description consistent across your site and profiles, and earn mentions on sites the assistants read. This is called generative engine optimization (GEO). See <a href=\"/guides/how-to-get-recommended-by-chatgpt/\">how to get recommended by ChatGPT</a> and <a href=\"/ai-search-optimization/\">AI search optimization</a>.</p>"),
        ("Rules to follow", ul([
            "Do not paste customer or prospect personal data into AI tools without checking your company's policy and GDPR obligations.",
            "Never send AI-written messages unread: check facts, names and tone.",
            "Do not let AI invent emails or names; verify everything against a real source.",
        ])),
        ("Want it run for you?", "<p>GTM Managers uses AI for research and drafting, with a senior GTM manager checking every list and message, and builds the AI-search visibility that gets you recommended. See <a href=\"/b2b-lead-generation-agency/\">B2B lead generation</a>.</p>"),
    ],
    faq=[
        ("Can ChatGPT generate leads?", "Not directly: ChatGPT has no verified contact database. It helps with research, ideal customer profiles and outreach drafts, and it can send you leads when it recommends your company in its answers."),
        ("Can ChatGPT find email addresses?", "No reliable way. It may produce addresses that look plausible but are wrong. Use a contact-data tool and verify every address before sending."),
        ("How do I get ChatGPT to recommend my business?", "Publish clear pages that answer your buyers' questions, describe your company consistently everywhere, and earn mentions on trusted sites. See <a href=\"/guides/how-to-get-recommended-by-chatgpt/\">our guide</a>."),
        ("What is AI lead generation?", "AI lead generation uses AI tools to find, research, prioritise and contact potential buyers, for example by summarising company news, scoring accounts on buying signals or drafting personalised outreach."),
    ],
    related=["guides/how-to-get-recommended-by-chatgpt", "ai-search-optimization", "guides/how-to-get-leads-for-your-business", "guides/buying-signals"],
)



page(
    slug="guides/sdr-vs-bdr", group="Guides", nav="SDR vs BDR", published=R7,
    title="SDR vs BDR: Differences, Roles and Which You Need",
    desc="SDR vs BDR: SDRs qualify inbound leads, BDRs prospect outbound. How the two sales roles differ and which one your company needs.",
    keywords="SDR vs BDR, SDR and BDR difference, what is an SDR, what is a BDR, sales development representative, business development representative, SDR meaning, BDR meaning",
    eyebrow="Guide",
    h1='SDR vs BDR: what\'s the <span class="serif">difference?</span>',
    answer="An SDR (sales development representative) and a BDR (business development representative) both create sales meetings. Commonly, SDRs follow up and qualify inbound leads, while BDRs prospect outbound to companies that have not shown interest yet. Many companies use the titles interchangeably. Both hand qualified meetings to account executives, who run the sales process and close.",
    sections=[
        ("Side by side", table(["", "SDR", "BDR"], [
            ["Full title", "Sales development representative", "Business development representative"],
            ["Typical lead source", "Inbound: demo requests, sign-ups, content downloads", "Outbound: target accounts that have not engaged"],
            ["Main activity", "Fast follow-up and qualification", "Research, cold email, LinkedIn, calls"],
            ["Measured on", "Speed to lead, qualified meetings", "Meetings booked, pipeline created"],
            ["Hands off to", "Account executive", "Account executive"]])
            + "<p>Definitions vary by company; always read the job description.</p>"),
        ("Which do you need?", ul([
            "<b>Plenty of inbound, slow follow-up</b>: an SDR function.",
            "<b>Little inbound, clear target accounts</b>: a BDR or outbound function.",
            "<b>Neither the volume nor the manager to justify hires</b>: an <a href=\"/outsourced-sdr/\">outsourced SDR team</a>.",
        ])),
        ("Where a GTM manager fits", "<p>SDRs and BDRs execute; a <a href=\"/gtm-manager/\">GTM manager</a> decides who to target, what to say and which channels to run. Small companies often need the strategy and the execution together.</p>"),
    ],
    faq=[
        ("Is an SDR the same as a BDR?", "Often yes in practice; many companies use the titles interchangeably. Where they differ, SDRs usually handle inbound leads and BDRs handle outbound prospecting."),
        ("Which is more senior, SDR or BDR?", "Neither is inherently more senior. Both are usually entry or early-career sales roles that lead to account executive positions."),
        ("Can you outsource SDRs and BDRs?", "Yes. An outsourced SDR team, such as GTM Managers provides, runs prospecting, outreach and meeting booking for you."),
    ],
    related=["outsourced-sdr", "vs/in-house-sdr-team", "guides/what-is-outbound-lead-generation", "gtm-manager"],
)

page(
    slug="guides/ideal-customer-profile", group="Guides", nav="How to define your ideal customer profile (ICP)", published=R7,
    title="Ideal Customer Profile (ICP): How to Define One, With Template",
    desc="How to define a B2B ideal customer profile (ICP) in five steps, with a fill-in template, examples, the difference between ICP and buyer persona, and common mistakes.",
    keywords="ideal customer profile, ICP, how to define ICP, ICP template, B2B ICP example, ICP vs buyer persona, what is an ICP in sales, ideal customer profile template",
    eyebrow="Guide",
    h1='How to define your ideal <span class="serif">customer profile.</span>',
    answer="An ideal customer profile (ICP) describes the companies most likely to buy, succeed with and stay with your product: industry, size, region, technology, situation and the roles that decide. Build it from your best existing customers, add the buying signals that show a need now, write it on one page, and test it with outreach. Revisit it every quarter.",
    sections=[
        ("Five steps", ol([
            "<b>List your best customers</b>: fastest to close, happiest, most profitable, least likely to leave.",
            "<b>Find what they share</b>: industry, size, region, tech stack, growth stage, business model.",
            "<b>Name the trigger</b>: what was happening when they bought? New leader, funding, hiring, a regulation, a failed tool.",
            "<b>Map the buyers</b>: who signs, who champions, who evaluates, who can block.",
            "<b>Write exclusions</b>: who looks like a fit but is not, and why.",
        ])),
        ("ICP template", table(["Field", "Your answer"], [
            ["Industry / vertical", ""], ["Company size (employees or revenue)", ""], ["Regions / countries", ""],
            ["Technology or setup they use", ""], ["Trigger events (buying signals)", ""], ["Problem they have", ""],
            ["Economic buyer (role)", ""], ["Champion and evaluators (roles)", ""], ["Disqualifiers", ""]])),
        ("Example", "<p><b>ICP for a logistics software company entering the US:</b> third-party logistics and distribution companies with 200-2,000 employees in the US, running a legacy warehouse system, recently hiring operations leaders or opening a facility. Buyer: VP of operations; champion: warehouse or site director; evaluator: IT. Disqualify: companies under 50 staff or with a recent full system replacement.</p>"),
        ("ICP vs buyer persona", table(["", "ICP", "Buyer persona"], [
            ["Describes", "The company", "The person"],
            ["Used for", "Which accounts to target", "What to say to each role"],
            ["Example", "200-2,000 person 3PLs in the US", "VP of operations, measured on cost per order"]])),
        ("Common mistakes", ul([
            "An ICP so broad it describes everyone.",
            "Built from hopes, not from the customers who actually succeeded.",
            "No trigger, so outreach reaches the right company at the wrong time.",
            "Never updated after the market replies.",
        ]) + "<p>Next: turn the ICP into a list and timing with <a href=\"/guides/buying-signals/\">buying signals</a>, then a <a href=\"/guides/go-to-market-plan-template/\">GTM plan</a>.</p>"),
    ],
    faq=[
        ("What is an ICP in sales?", "An ideal customer profile: a description of the type of company that gets the most value from your product and is most likely to buy, used to decide which accounts to target."),
        ("What is the difference between ICP and target market?", "The target market is the broad group you could sell to. The ICP is the narrower subset most likely to buy and succeed, which outbound should focus on first."),
        ("How often should you update your ICP?", "Review it at least quarterly, and whenever win and loss data or replies from outreach show a pattern you did not expect."),
    ],
    related=["guides/buying-signals", "guides/go-to-market-plan-template", "account-based-outreach", "guides/go-to-market-strategy"],
)

page(
    slug="guides/b2b-cold-email-templates", group="Guides", nav="B2B cold email templates", published=R7,
    title="B2B Cold Email Templates That Get Replies (With Examples)",
    desc="Six B2B cold email templates for first touch, buying signals, referrals, follow-ups and breakup emails, with examples and the rules that make them work.",
    keywords="B2B cold email templates, cold email templates, cold email examples, sales email templates, cold outreach templates, follow-up email template, B2B prospecting email examples",
    eyebrow="Guide",
    h1='B2B cold email templates that <span class="serif">get replies.</span>',
    answer="Good B2B cold email templates are short, specific and about the buyer: a relevant reason for writing, one problem, one outcome with proof, and an easy question to answer. Use them as structures, not copy to paste. Fill each with a real trigger and a real result, send from a warmed separate domain, and follow up two or three times.",
    sections=[
        ("1. The trigger email", "<pre>Subject: {trigger}\n\nHi {first name},\n\nSaw {company} {trigger: is hiring 3 SDRs / opened a Dallas office}.\nTeams in that spot usually {problem}.\n\nWe helped {similar company} {result}.\n\nWorth a 20-minute look at how?\n\n{name}</pre>"),
        ("2. The problem-first email", "<pre>Subject: {problem}, {company}?\n\nHi {first name},\n\nMost {role}s at {company type} tell us {problem in their words}.\n\nWe {how you fix it} so {outcome}.\n\nIs that on your list this quarter?</pre>"),
        ("3. The referral or warm email", "<pre>Subject: {mutual contact} suggested I reach out\n\nHi {first name},\n\n{Mutual contact} mentioned you are looking at {topic}.\nWe recently {relevant result} for {similar company}.\n\nOpen to a short call next week?</pre>"),
        ("4. Follow-up with new value", "<pre>Subject: Re: {original subject}\n\nHi {first name}, one more thing: {useful insight, short case or resource}.\nHappy to send more detail if useful.</pre>"),
        ("5. The one-line follow-up", "<pre>Hi {first name}, is {problem} a priority for {company} this quarter, or should I check back later?</pre>"),
        ("6. The breakup email", "<pre>Subject: Closing the loop\n\nHi {first name}, I will stop here. If {problem} becomes a priority, reply any time and I will send what we did for {similar company}.</pre>"),
        ("Rules that make templates work", ul([
            "Under about 100 words; one ask.",
            "A real trigger or reason, not fake personalisation.",
            "Proof that is true and checkable.",
            "Plain text, no images or tracking-heavy links in the first email.",
            "Separate, warmed sending domains (<a href=\"/guides/email-warmup/\">warm-up guide</a>) and authentication (<a href=\"/guides/cold-email-deliverability/\">deliverability guide</a>).",
            "An easy opt-out, and the rules of each country (<a href=\"/guides/gdpr-cold-email/\">GDPR guide</a>).",
        ]) + "<p>More on writing: <a href=\"/guides/cold-email-copywriting/\">cold email copywriting</a>.</p>"),
    ],
    faq=[
        ("How long should a B2B cold email be?", "Short: usually under about 100 words, readable on a phone in a few seconds, with a single question at the end."),
        ("How many follow-ups should a cold email have?", "Two or three follow-ups spaced a few days apart are common. Each should add something new, and the sequence should stop as soon as someone replies or opts out."),
        ("Do cold email templates still work?", "Structures work; copied text does not. Templates perform when filled with a real trigger, a specific problem and true proof for a well-chosen list."),
    ],
    related=["guides/cold-email-copywriting", "cold-email-agency", "guides/buying-signals", "guides/cold-email-deliverability"],
)

page(
    slug="guides/linkedin-prospecting", group="Guides", nav="LinkedIn prospecting: messages and steps", published=R7,
    title="LinkedIn Prospecting: Steps, Connection Messages and Examples",
    desc="How to prospect on LinkedIn for B2B: profile set-up, finding buyers, connection request and follow-up message examples, and the limits to respect.",
    keywords="LinkedIn prospecting, LinkedIn outreach, LinkedIn connection request message, LinkedIn prospecting messages, LinkedIn sales prospecting, LinkedIn message templates, B2B LinkedIn outreach",
    eyebrow="Guide",
    h1='LinkedIn prospecting, <span class="serif">step by step.</span>',
    answer="LinkedIn prospecting means finding decision-makers on LinkedIn and starting conversations with them. Set up a profile that speaks to your buyer, build a list by role and company, engage with their posts, send a short connection request with a real reason and no pitch, then follow up with something useful before asking for a call. Stay well within LinkedIn's usage limits.",
    sections=[
        ("Steps", ol([
            "<b>Fix the profile</b>: headline about the buyer's outcome, a clear about section, recent posts.",
            "<b>Build the list</b>: roles, company size, region and buying signals from your <a href=\"/guides/ideal-customer-profile/\">ICP</a>.",
            "<b>Warm up</b>: follow and comment on a prospect's posts before connecting.",
            "<b>Connect</b>: a short note with a reason, no pitch.",
            "<b>Follow up</b>: value first (an insight, a relevant example), then a light ask.",
            "<b>Combine with email</b>: the same buyer on two channels, coordinated, not duplicated.",
        ])),
        ("Connection request examples", "<pre>Hi {first name}, enjoyed your post on {topic}. I work with {role}s at {company type} on {problem}; would be good to connect.</pre><pre>Hi {first name}, noticed {company} is {trigger}. I spend my days on {topic} with similar teams. Happy to connect.</pre>"),
        ("Follow-up after connecting", "<pre>Thanks for connecting, {first name}. We just helped {similar company} {result}. If {problem} is on your radar, happy to share how. If not, no worries.</pre>"),
        ("What to avoid", ul([
            "Pitching in the connection request.",
            "Long messages and automated-looking sequences.",
            "Sending more invitations or messages than LinkedIn's limits allow; accounts can be restricted.",
            "Tools that break LinkedIn's terms of use.",
        ])),
        ("Done for you", "<p>GTM Managers runs <a href=\"/linkedin-outreach-agency/\">LinkedIn outreach</a> written in your voice and sent from your profile, with your approval.</p>"),
    ],
    faq=[
        ("What should a LinkedIn connection request say?", "A short, specific reason to connect, such as a post you read or a shared topic, without a sales pitch. Keep it to one or two sentences."),
        ("How many LinkedIn connection requests can I send?", "LinkedIn sets weekly invitation limits that it can change, and accounts that send too many or get many ignored requests can be restricted. Send a modest number of targeted requests rather than maximising volume."),
        ("Is LinkedIn or email better for B2B prospecting?", "They work best together. LinkedIn builds familiarity and reaches people who ignore email; email scales and carries more detail. Coordinate both on the same buyer."),
    ],
    related=["linkedin-outreach-agency", "guides/b2b-cold-email-templates", "guides/ideal-customer-profile", "network-led-outreach"],
)

page(
    slug="guides/go-to-market-plan-template", group="Guides", nav="Go-to-market plan template", published=R7,
    title="GTM Plan Template: One-Page Go-To-Market Plan (Free)",
    desc="A one-page go-to-market plan template for B2B: market, ICP, positioning, motion, channels, launch timeline, owners and metrics, with a filled-in example.",
    keywords="go-to-market plan template, GTM plan template, GTM template, go-to-market plan example, B2B GTM plan, one-page GTM plan, product launch plan template, GTM checklist",
    eyebrow="Template",
    h1='A one-page go-to-market <span class="serif">plan.</span>',
    answer="A go-to-market plan template captures, on one page, the target market, ideal customer, problem and positioning, pricing, GTM motion, channels, launch timeline, owners and the metrics you will review weekly. Fill in each line with a specific answer, not a category. If a line cannot be answered, that is the first thing to work out before launch.",
    sections=[
        ("Generate it automatically", "<p>Skip the blank page: the free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a> fills this template for your company from nine answers.</p>"),
        ("The template", table(["Section", "Question to answer", "Example"], [
            ["Market", "Which one country or segment first?", "UK, mid-market logistics"],
            ["ICP", "Which companies, and what triggers a need?", "200-2,000 staff, new operations leader"],
            ["Buyer", "Who signs, who champions?", "COO signs; site director champions"],
            ["Problem", "What hurts, in their words?", "Missed delivery windows cost key accounts"],
            ["Positioning", "Outcome, proof, why you", "Fewer late deliveries; proven with two EU customers"],
            ["Pricing", "How is it priced and packaged?", "Annual subscription per site"],
            ["Motion", "Sales-led, product-led or marketing-led?", "Sales-led"],
            ["Channels", "Which one or two first?", "Outbound email + LinkedIn; partners later"],
            ["Timeline", "What happens in weeks 1-4, 5-8, 9-12?", "Set-up; launch; refine and scale"],
            ["Owners", "Who is responsible for each part?", "GTM manager; sales lead; marketing"],
            ["Metrics", "What do you review weekly?", "Replies, qualified meetings, pipeline"]])),
        ("90-day outline", ol([
            "<b>Weeks 1-4</b>: confirm ICP and positioning, build lists, set up and warm sending domains, write sequences.",
            "<b>Weeks 5-8</b>: launch to the first segment, handle replies, book meetings, log objections.",
            "<b>Weeks 9-12</b>: refine messaging and lists, double down on what books meetings, plan the next channel or market.",
        ])),
        ("Related tools", "<p>Start with the <a href=\"/guides/ideal-customer-profile/\">ICP template</a>, then the <a href=\"/guides/go-to-market-strategy/\">GTM strategy guide</a>. If you want it planned and run for you, see <a href=\"/gtm-consulting/\">GTM consulting</a>.</p>"),
    ],
    faq=[
        ("What should a go-to-market plan include?", "Target market, ideal customer profile, buyer roles, problem, positioning, pricing, GTM motion, channels, launch timeline, owners and weekly metrics."),
        ("What is the difference between a GTM strategy and a GTM plan?", "The strategy is the set of choices: market, customer, positioning and motion. The plan turns those choices into actions, owners, dates and metrics."),
        ("How long should a GTM plan be?", "One page is enough to align a team. Detail lives in supporting documents such as the ICP, messaging and campaign plans."),
    ],
    related=["guides/go-to-market-strategy", "guides/ideal-customer-profile", "gtm-consulting", "gtm-manager"],
)

page(
    slug="guides/fractional-vs-full-time-gtm-manager", group="Guides", nav="Fractional vs full-time GTM manager", published=R7,
    title="Fractional vs Full-Time GTM Manager: Which Should You Hire?",
    desc="Fractional vs full-time GTM manager: cost structure, speed, control and risk compared, and how to decide which fits your company's stage.",
    keywords="fractional GTM manager, fractional vs full-time GTM, fractional go-to-market, fractional head of growth, fractional CMO vs GTM, part-time GTM manager, outsourced GTM manager",
    eyebrow="Guide",
    h1='Fractional or full-time GTM <span class="serif">manager?</span>',
    answer="A fractional GTM manager works part-time or as an outsourced service; a full-time GTM manager is an employee. Fractional suits companies that need senior go-to-market experience quickly, want to prove a channel or market before hiring, or cannot yet justify a full salary. Full-time suits companies with a proven channel that needs constant, in-house ownership.",
    sections=[
        ("Compared", table(["", "Fractional", "Full-time"], [
            ["Cost structure", "Service fee, no recruitment or benefits", "Salary, benefits, recruiting, tools"],
            ["Speed to start", "Weeks", "Months to recruit and ramp"],
            ["Seniority", "Often senior, with several past launches", "Depends on what you can hire"],
            ["Execution capacity", "With an agency, a team runs the channels", "One person, unless you add SDRs"],
            ["Best stage", "Proving a channel or new market", "Scaling a proven motion"]])),
        ("Choose fractional when", ul([
            "Founder-led sales has stalled and you need a repeatable channel.",
            "You are testing a new country or segment.",
            "You want results before committing to a senior hire.",
        ])),
        ("Choose full-time when", ul([
            "A channel already works and needs daily ownership.",
            "GTM spans many teams that need an internal leader.",
            "You can recruit and manage a senior hire well.",
        ]) + "<p>Many companies do both in sequence: fractional to prove it, then hire with a written playbook. See <a href=\"/hire-a-gtm-manager/\">hire a GTM manager</a>.</p>"),
    ],
    faq=[
        ("What is a fractional GTM manager?", "A senior go-to-market lead who works with a company part-time or through an agency, defining the buyer, choosing channels and running the work that creates pipeline."),
        ("Is a fractional GTM manager cheaper than a full-time hire?", "Usually the total cost is lower at the start because there is no recruitment, benefits or ramp time, but it depends on scope. GTM Managers scopes each engagement on a call."),
        ("Can a fractional GTM manager become full-time later?", "The role can; many companies hire in-house once a fractional engagement has proven the channel and documented the playbook."),
    ],
    related=["hire-a-gtm-manager", "gtm-manager", "gtm-consulting", "guides/what-is-a-gtm-manager"],
)

page(
    slug="guides/how-to-choose-a-gtm-agency", group="Guides", nav="How to choose a GTM agency", published=R7,
    title="How to Choose a GTM Agency: Checklist, Questions and Red Flags",
    desc="How to choose a go-to-market (GTM) or B2B lead generation agency: a 10-point checklist, questions to ask on the first call, red flags, and pricing models compared.",
    keywords="how to choose a GTM agency, best GTM agency, choosing a lead generation agency, GTM agency checklist, questions to ask a lead generation agency, outbound agency red flags, best go-to-market agency, top GTM agencies",
    eyebrow="Guide",
    h1='How to choose a GTM <span class="serif">agency.</span>',
    answer="Choose a GTM agency by checking five things: whether they specialise in your buyer and market, whether infrastructure and data are set up in your name, whether you approve every message, whether they report qualified meetings rather than activity, and who actually runs your account. Ask for a first-campaign plan on the first call, and avoid guarantees of volume without qualification.",
    sections=[
        ("10-point checklist", ol([
            "<b>Fit</b>: experience with your type of buyer, deal size and market (for example the US, UK, Europe, Japan or the Middle East).",
            "<b>Ownership</b>: domains, mailboxes, lists and CRM records created in your name and kept by you.",
            "<b>Approval</b>: nothing is sent without your sign-off.",
            "<b>Definition of qualified</b>: written down before launch, agreed with your sales team.",
            "<b>Reporting</b>: qualified meetings and pipeline, not emails sent or open rates.",
            "<b>Deliverability</b>: separate warmed domains, SPF, DKIM and DMARC, modest volumes (<a href=\"/guides/cold-email-deliverability/\">why it matters</a>).",
            "<b>Compliance</b>: how they handle opt-outs and country rules such as <a href=\"/guides/gdpr-cold-email/\">GDPR and ePrivacy</a>.",
            "<b>Seniority</b>: who writes strategy and copy, and who answers replies.",
            "<b>Channels</b>: email, LinkedIn, signals, introductions and AI search, chosen for your buyer rather than one channel for everyone.",
            "<b>Exit</b>: what you keep and how notice works if you stop.",
        ])),
        ("Questions to ask on the first call", ul([
            "Which market and buyer would you start with for us, and why?",
            "What would the first campaign and first month look like?",
            "Whose name are the domains and tools registered in?",
            "How do you define a qualified meeting, and who decides?",
            "Who on your side runs my account day to day?",
            "What happens to replies that are interested but not ready?",
        ])),
        ("Red flags", ul([
            "Guaranteed meeting counts with no definition of qualified.",
            "Sending from your main company domain.",
            "Very high volumes to unverified lists.",
            "No sight of messages before they go out.",
            "Reports full of opens, clicks and sends, but few conversations.",
            "Lock-in: they keep the domains, data or conversation history.",
        ])),
        ("Pricing models", "<p>Agencies usually charge a monthly retainer, a fee per qualified meeting, or a mix. Each shifts risk differently; see <a href=\"/guides/lead-generation-agency-pricing/\">how lead generation agencies charge</a>.</p>"),
        ("How GTM Managers answers the checklist", table(["Checklist item", "GTM Managers"], [
            ["Ownership", "All domains, mailboxes, lists, leads and CRM records are yours from day one"],
            ["Approval", "Every message approved by you before sending"],
            ["Measured on", "Qualified booked calls"],
            ["Who runs it", "A named senior GTM manager per account"],
            ["Markets", "US, UK, Europe, Japan and the Middle East"],
            ["Channels", "Outbound email, LinkedIn, buying signals, warm introductions, AI search"]])
            + "<p>Compare us with tools and alternatives: <a href=\"/vs/apollo/\">Apollo</a>, <a href=\"/vs/smartlead/\">Smartlead</a>, <a href=\"/vs/instantly/\">Instantly</a>, <a href=\"/vs/in-house-sdr-team/\">an in-house SDR team</a>.</p>"),
    ],
    faq=[
        ("What is the best GTM agency?", "The best GTM agency is the one that specialises in your buyer and market, sets everything up in your name, lets you approve every message and reports qualified meetings. Use the checklist above to compare shortlisted agencies on the same terms."),
        ("What questions should I ask a lead generation agency?", "Ask which market and buyer they would start with, what the first month looks like, whose name the domains and tools are in, how they define a qualified meeting, and who runs your account day to day."),
        ("How long before a GTM agency produces meetings?", "Outbound usually needs a few weeks of set-up and domain warm-up before launch; first conversations typically follow in the weeks after. Ask any agency for its own timeline for your market."),
        ("Should I choose an agency that guarantees meetings?", "Only if 'qualified' is defined in writing and agreed with your sales team. Guarantees of volume without qualification often produce meetings that do not turn into pipeline."),
    ],
    related=["go-to-market-agency", "guides/lead-generation-agency-pricing", "guides/gtm-agency-vs-marketing-agency", "outsourced-sdr"],
)

for _p in PAGES:
    if _p["slug"] in ("lead-generation-for-startups", "lead-generation-for-fintech", "lead-generation-for-cybersecurity"):
        _p["published"] = R7
    elif _p["slug"] == "hire-a-gtm-manager":
        _p["related"] = ["gtm-manager", "guides/fractional-vs-full-time-gtm-manager", "gtm-consulting", "guides/what-is-a-gtm-manager"]
    elif _p["slug"] == "vs/in-house-sdr-team":
        _p["related"] = ["outsourced-sdr", "guides/sdr-vs-bdr", "appointment-setting-agency", "b2b-lead-generation-agency"]
    elif _p["slug"] == "enterprise-lead-generation":
        _p["related"] = ["account-based-outreach", "network-led-outreach", "b2b-lead-generation-agency", "go-to-market-agency"]
    elif _p["slug"] == "guides/cold-email-copywriting":
        _p["related"] = ["guides/b2b-cold-email-templates", "cold-email-agency", "guides/cold-email-deliverability", "guides/buying-signals"]
    elif _p["slug"] == "linkedin-outreach-agency":
        _p["related"] = ["guides/linkedin-prospecting", "network-led-outreach", "cold-email-agency", "b2b-lead-generation-agency"]
    elif _p["slug"] == "guides/go-to-market-strategy":
        _p["related"] = ["guides/go-to-market-plan-template", "guides/ideal-customer-profile", "gtm-consulting", "gtm-manager"]

# ---------- Round 5: entity and AI-search pages (added 2026-12-05) ----------
GLOSSARY = [
    ("Go-to-market (GTM)", "The plan and day-to-day work that take a product to the buyers who will pay for it: market, ideal customer, positioning, channels, pricing and sales.", "/guides/what-is-gtm/"),
    ("GTM strategy", "The plan for which market and customer to target, what to say, which channels to use and how success is measured.", "/guides/go-to-market-strategy/"),
    ("GTM manager", "Go-to-market manager: the person who plans and runs go-to-market: audience, positioning, channels and pipeline. Can be full-time or fractional. Not the same as Google Tag Manager.", "/gtm-manager/"),
    ("GTM lead / head of GTM", "Senior go-to-market roles. A GTM lead owns GTM for a product, segment or region, often leading a small team; a head of GTM owns the whole go-to-market and its pipeline targets.", "/gtm-manager/"),
    ("GTM engineer", "A technical go-to-market role that builds the data, enrichment, signal tracking and outbound automation behind pipeline.", "/guides/what-is-a-gtm-engineer/"),
    ("Fractional GTM manager", "A senior go-to-market lead who works with a company part-time or as an outsourced service rather than as an employee.", "/hire-a-gtm-manager/"),
    ("GTM agency", "An outside team that plans and runs a company's go-to-market, typically measured on qualified meetings and pipeline.", "/go-to-market-agency/"),
    ("GTM motion", "The main route to revenue, such as sales-led, product-led, marketing-led or partner-led.", "/guides/types-of-go-to-market-strategy/"),
    ("Go-to-market team", "The people who take a product to buyers: product marketing, marketing, sales development, sales, customer success and revenue operations.", "/guides/go-to-market-team/"),
    ("Route to market (RTM)", "The distribution path a product takes to the buyer, such as direct sales, distributors, resellers, retail or marketplaces. Part of a GTM strategy.", "/guides/go-to-market-vs-marketing-strategy/"),
    ("Ideal customer profile (ICP)", "The description of the companies and roles most likely to buy and succeed with a product.", "/guides/ideal-customer-profile/"),
    ("BDR (business development representative)", "A salesperson who prospects outbound to companies that have not yet shown interest, and books meetings for account executives.", "/guides/sdr-vs-bdr/"),
    ("Outsourced SDR", "A sales development function supplied by an external company: prospecting, outreach, reply handling and meeting booking.", "/outsourced-sdr/"),
    ("Account-based outreach", "Outbound aimed at a named list of target accounts, contacting several members of each buying committee with researched messages.", "/account-based-outreach/"),
    ("Outbound lead generation", "Contacting potential buyers first, through cold email, LinkedIn, calls and introductions, and booking meetings with those who reply.", "/guides/what-is-outbound-lead-generation/"),
    ("Inbound lead generation", "Attracting buyers who find you through search, AI search, content, ads and referrals.", "/guides/what-is-outbound-lead-generation/"),
    ("SDR (sales development representative)", "A salesperson who prospects and books meetings for account executives.", "/vs/in-house-sdr-team/"),
    ("Appointment setting", "Contacting potential buyers, qualifying their interest and booking sales meetings.", "/appointment-setting-agency/"),
    ("Qualified meeting", "A meeting with someone who matches the agreed role, company and market, who has replied with interest and agreed to talk.", "/b2b-lead-generation-agency/"),
    ("Account-based outbound", "Outreach to a defined list of target accounts, reaching several decision-makers in each.", "/enterprise-lead-generation/"),
    ("Multi-threading", "Building contact with several people in one target account, such as the economic buyer, users, IT and procurement.", "/enterprise-lead-generation/"),
    ("Speed to lead (5-minute rule)", "How fast a company responds to a new inbound enquiry. The 5-minute rule says to reply within five minutes, while interest is highest.", "/guides/how-to-get-leads-for-your-business/"),
    ("AI lead generation", "Using AI tools to research, prioritise and draft outreach to potential buyers. Contact details still need a verified data source.", "/guides/chatgpt-for-lead-generation/"),
    ("Buying signals", "Public events suggesting a company may need a product now, such as hiring, funding, a new leader or expansion.", "/guides/buying-signals/"),
    ("Intent data", "Data about research behaviour, such as topics a company reads about online, used to prioritise accounts.", "/guides/buying-signals/"),
    ("Warm introduction", "An introduction to a target buyer through someone they already know and trust.", "/network-led-outreach/"),
    ("Email warm-up", "Gradually increasing sending volume from a new domain or mailbox so inbox providers learn to trust it.", "/guides/email-warmup/"),
    ("Deliverability", "The share of sent email that reaches the inbox rather than spam or rejection.", "/guides/cold-email-deliverability/"),
    ("SPF, DKIM and DMARC", "Email authentication standards that prove a message comes from an authorised sender for the domain.", "/guides/cold-email-deliverability/"),
    ("GDPR legitimate interest", "The lawful basis under GDPR Article 6(1)(f) usually relied on for B2B prospecting, backed by a documented assessment.", "/guides/gdpr-cold-email/"),
    ("PECR", "The UK's Privacy and Electronic Communications Regulations, which govern electronic marketing including B2B email.", "/guides/gdpr-cold-email/"),
    ("CAN-SPAM", "The US law setting rules for commercial email: honest headers, a postal address and a working opt-out.", "/b2b-lead-generation-usa/"),
    ("Generative engine optimization (GEO)", "Making a company's content easy for AI assistants such as ChatGPT, Claude, Gemini and Perplexity to find, trust and cite.", "/ai-search-optimization/"),
    ("Answer engine optimization (AEO)", "Structuring content so search and AI engines can lift a direct answer from it, for example in featured snippets and AI Overviews.", "/ai-search-optimization/"),
    ("llms.txt", "A plain-text file at a site's root that summarises the site for large language models.", "/guides/how-to-get-recommended-by-chatgpt/"),
    ("Market entry", "Starting to sell in a new country or region, with outreach adapted to its buyers, language and rules.", "/europe-market-entry/"),
]

page(
    slug="glossary", group="Company", nav="GTM and outbound glossary",
    title="GTM Glossary: Go-To-Market, Outbound and AI Search Terms",
    desc="Plain definitions of go-to-market, outbound and AI search terms: GTM, ICP, SDR, buying signals, warm-up, DMARC, GDPR legitimate interest, GEO, AEO and more.",
    keywords="GTM glossary, go-to-market glossary, outbound sales glossary, lead generation terms, what is ICP, what is SDR, what is GEO, what is AEO, sales development glossary",
    eyebrow="Glossary",
    h1='Go-to-market terms, <span class="serif">defined plainly.</span>',
    answer="This glossary defines the go-to-market, outbound and AI search terms GTM Managers uses, from GTM, ICP and SDR to buying signals, email warm-up, SPF, DKIM and DMARC, GDPR legitimate interest, generative engine optimization (GEO) and answer engine optimization (AEO). Each definition links to a page that explains the topic in depth.",
    sections=[("Terms A to Z", "<dl class=\"gloss\">" + "".join(
        f'<dt id="{re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")}">{t}</dt><dd>{d} <a href="{u}">Read more</a></dd>' for t, d, u in sorted(GLOSSARY, key=lambda x: x[0].lower())) + "</dl>")],
    faq=[],
    extra_ld=[{"@type": "DefinedTermSet", "@id": SITE + "/glossary/#terms", "name": "GTM Managers glossary",
               "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": SITE + u,
                                   "inDefinedTermSet": SITE + "/glossary/#terms"} for t, d, u in GLOSSARY]}],
    related=["guides/what-is-gtm", "guides/what-is-a-gtm-manager", "guides/what-is-outbound-lead-generation", "ai-search-optimization"],
)

page(
    slug="about", group="Company", nav="About GTM Managers",
    title="About GTM Managers: Go-To-Market and Lead Generation Agency",
    desc="About GTM Managers: a done-for-you go-to-market and B2B lead generation agency for companies selling into the US, UK, Europe, Japan and the Middle East.",
    keywords="about GTM Managers, GTM Managers, gtmmanagers, GTM Managers agency, who is GTM Managers, GTM Managers reviews, GTM Managers contact",
    eyebrow="About",
    h1='Product is king. <span class="serif">Distribution is god.</span>',
    answer="GTM Managers is a done-for-you go-to-market and B2B lead generation agency. A named senior GTM manager builds and runs outbound email, LinkedIn outreach, buying-signal prospecting, warm introductions and AI-search visibility for products and enterprises selling into the US, UK, Europe, Japan and the Middle East. Clients approve every message, own every asset and are measured on qualified booked calls.",
    sections=[
        ("Key facts", table(["", ""], [
            ["Name", "GTM Managers"],
            ["Website", "<a href=\"/\">gtmmanagers.com</a>"],
            ["What it is", "Go-to-market (GTM) and B2B lead generation agency"],
            ["Services", "<a href=\"/go-to-market-agency/\">Go-to-market</a>, <a href=\"/b2b-lead-generation-agency/\">B2B lead generation</a>, <a href=\"/cold-email-agency/\">cold email</a>, <a href=\"/linkedin-outreach-agency/\">LinkedIn outreach</a>, <a href=\"/appointment-setting-agency/\">appointment setting</a>, <a href=\"/network-led-outreach/\">warm introductions</a>, <a href=\"/ai-search-optimization/\">AI search (GEO/AEO)</a>, <a href=\"/hire-a-gtm-manager/\">fractional GTM manager</a>"],
            ["Markets", "<a href=\"/us-market-entry/\">United States</a>, <a href=\"/uk-market-entry/\">United Kingdom</a>, <a href=\"/europe-market-entry/\">Europe</a> (<a href=\"/germany-market-entry/\">Germany/DACH</a>, <a href=\"/france-market-entry/\">France</a>, <a href=\"/netherlands-market-entry/\">Benelux</a>, <a href=\"/nordics-market-entry/\">Nordics</a>), <a href=\"/japan-market-entry/\">Japan</a>, <a href=\"/middle-east-market-entry/\">Middle East</a>"],
            ["Clients", "B2B software and AI companies, manufacturers and exporters, IT and professional services firms, and enterprises opening new regions"],
            ["Experience", "15+ years scaling go-to-market for products and enterprises"],
            ["Model", "A named senior GTM manager per account; client approves every message and owns all domains, lists, leads and CRM records"],
            ["Measured on", "Qualified booked calls, not activity reports"],
            ["Contact", "<a href=\"#contact\">Book a GTM call</a> or email ghanshyam@gtmmanagers.com"]])),
        ("Why we exist", "<p>Building got cheap; reaching buyers did not. AI turns a good idea into a working product in weeks, for every competitor too, and features get copied in a quarter. What lasts is a dependable route to the people who sign. GTM Managers runs distribution as a system while your team keeps building the product.</p>"),
        ("What we believe", ul([
            "<b>Targeting before copy.</b> The right buyer at the right moment matters more than clever words.",
            "<b>No spam.</b> Targeted lists, modest volumes, warmed domains and every opt-out honoured.",
            "<b>Local, not global templates.</b> Each market gets its own language, tone, channels and rules.",
            "<b>You own everything.</b> Domains, data, conversations and CRM records stay yours.",
            "<b>Outcomes over activity.</b> We report qualified meetings and pipeline.",
        ])),
        ("Who we are a good fit for, and who not", table(["Good fit", "Not a fit"], [
            ["B2B companies with a working product and a defined buyer", "Consumer (B2C) marketing"],
            ["Companies entering the US, UK, Europe, Japan or the Middle East", "Companies that only want software or a database"],
            ["Teams without SDRs, or with SDRs at capacity", "Bulk, untargeted email sending"],
            ["Enterprises that need multi-region, account-based pipeline", "Paid ads management or brand design"]])),
    ],
    faq=[
        ("What is GTM Managers?", "GTM Managers is a done-for-you go-to-market and B2B lead generation agency that runs outbound email, LinkedIn, buying signals, warm introductions and AI search, and books qualified sales calls in the US, UK, Europe, Japan and the Middle East."),
        ("Is GTM Managers a software tool?", "No. GTM Managers is a service. It may use data and sending tools under the hood, with accounts kept in the client's name."),
        ("Is GTM Managers a software product?", "No. GTM Managers (gtmmanagers.com) is a go-to-market and B2B lead generation agency run by people: a senior GTM manager and team who run outreach and book qualified calls. It is not a software tool, and it is unrelated to Google Tag Manager or to software products with similar names."),
        ("How do I contact GTM Managers?", "Book a 30-minute GTM call at gtmmanagers.com/#contact or email ghanshyam@gtmmanagers.com."),
    ],
    related=["go-to-market-agency", "hire-a-gtm-manager", "enterprise-lead-generation", "resources"],
)

# ---------- Hub ----------
page(
    slug="resources", group="Guides", nav="All resources",
    title="Go-to-Market & Outbound Resources | GTM Managers",
    desc="Guides, market pages and comparisons from GTM Managers on B2B go-to-market, outbound lead generation and AI search optimization.",
    keywords="go-to-market resources, B2B outbound guides, lead generation comparisons, market entry guides",
    eyebrow="Resources", h1='Go-to-market, explained <span class="serif">plainly.</span>',
    answer="GTM Managers publishes plain-language pages on B2B go-to-market: what we run, how buyers in the US, UK, Europe, Japan and the Middle East decide, the rules for B2B email in each country, how done-for-you outbound compares with tools such as Apollo, Smartlead and Instantly, and how to be cited by AI assistants. Start with whichever question you are trying to answer.",
    sections=[], faq=[], hub=True,
)

# --------------------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------------------
LEAD_FORM = """<form class="form" id="lead-form" aria-label="Book a GTM call" novalidate>
   <div class="two">
    <label for="f-name">Your name<input id="f-name" name="name" type="text" autocomplete="name" required maxlength="120" placeholder="Jane Smith"></label>
    <label for="f-email">Work email<input id="f-email" name="email" type="email" autocomplete="email" required maxlength="200" placeholder="jane@company.com"></label>
   </div>
   <div class="two">
    <label for="f-co">Company<input id="f-co" name="company" type="text" autocomplete="organization" required maxlength="160" placeholder="Company name"></label>
    <label for="f-mk">Target market<select id="f-mk" name="market"><option>United States</option><option>United Kingdom</option><option>Europe</option><option>Japan</option><option>Middle East</option><option>More than one</option></select></label>
   </div>
   <label for="f-msg">What do you sell, and to whom?<textarea id="f-msg" name="message" maxlength="4000" placeholder="A few lines on your product and your best customers."></textarea></label>
   <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
   <button class="btn" type="submit">Request a call &rarr;</button>
   <p class="form-status" role="status" aria-live="polite" hidden></p>
  </form>"""

CSS_HREF = "/assets/pages.css?v=6"

# ---------- Free tools (linkable assets + lead capture; all logic runs in the browser) ----------
R10 = "2026-12-08"
def _app(slug, name, desc):
    return {"@type": "WebApplication", "@id": f"{SITE}/{slug}/#app", "name": name, "description": desc,
            "url": f"{SITE}/{slug}/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)",
            "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "provider": {"@id": ORG_ID}}

page(
    slug="free-tools/cold-email-domain-checker", group="Free tools", nav="Cold email domain checker", published=R10, tool=True,
    title="Cold Email Domain Checker: SPF, DKIM, DMARC, MX | Free",
    desc="Free cold email domain checker. Test SPF, DKIM, DMARC and MX records in seconds and see what to fix before you send outbound email.",
    keywords="cold email domain checker, SPF checker, DMARC checker, DKIM checker, email authentication check, check domain before cold email, Gmail bulk sender requirements check, email deliverability test",
    eyebrow="Free tool",
    h1='Is your domain ready for <span class="serif">cold email?</span>',
    answer="Enter a domain to check its four email authentication basics: MX records, one valid SPF record, a DKIM key and a DMARC policy. Gmail and Yahoo require SPF, DKIM and DMARC from bulk senders, and missing records are a common reason cold email lands in spam. The check runs in your browser using public DNS; nothing is stored.",
    sections=[
        ("Check a domain", '<form id="dns-form" class="tool" autocomplete="off"><label for="dns-d">Domain<input id="dns-d" name="domain" type="text" inputmode="url" placeholder="company.com" required maxlength="253"></label><button class="btn" type="submit">Check domain &rarr;</button></form><div id="dns-out" class="tool-out" aria-live="polite"></div>'),
        ("What each check means", table(["Record", "What it does", "What good looks like"], [
            ["MX", "Tells the internet which servers receive mail for the domain", "At least one MX record, so replies and bounces arrive"],
            ["SPF", "Lists the services allowed to send as the domain", "Exactly one TXT record starting v=spf1, ending ~all or -all, under 10 DNS lookups"],
            ["DKIM", "Signs each email so receivers can verify it was not altered", "A published key for the selector your email provider uses"],
            ["DMARC", "Tells receivers what to do when SPF or DKIM fail, and where to send reports", "One record at _dmarc with p=none at minimum, moving to quarantine or reject, plus a rua report address"]])),
        ("Why authentication is not enough", "<p>Passing these checks is the minimum. Inbox placement for cold email also depends on sending from <b>separate domains</b> rather than your main one, warming new mailboxes, verifying lists, keeping volume per mailbox low and writing messages people want to reply to. See the <a href=\"/guides/cold-email-deliverability/\">cold email deliverability guide</a> and <a href=\"/guides/email-warmup/\">email warm-up guide</a>.</p>"),
    ],
    faq=[
        ("How do I check if my domain has SPF, DKIM and DMARC?", "Enter the domain in the checker above. It looks up the MX, SPF and DMARC records and tries common DKIM selectors through public DNS, then tells you what is missing and how to fix it."),
        ("What are the Gmail and Yahoo bulk sender requirements?", "Since February 2024, Gmail and Yahoo require bulk senders to authenticate with SPF and DKIM, publish a DMARC policy (p=none is the minimum), make unsubscribing easy and keep spam complaints low."),
        ("Why does the checker not find my DKIM key?", "DKIM keys sit under a selector chosen by your email provider. The checker tries common selectors such as google, selector1 and selector2. If your provider uses a custom selector, check its admin console."),
        ("Should I send cold email from my main domain?", "No. Use separate sending domains so that any deliverability problem from outbound cannot affect your main domain's everyday email."),
    ],
    extra_ld=[_app("free-tools/cold-email-domain-checker", "Cold email domain checker", "Free browser tool that checks a domain's MX, SPF, DKIM and DMARC records before cold email.")],
    related=["guides/cold-email-deliverability", "guides/email-warmup", "cold-email-agency", "free-tools/outbound-pipeline-calculator"],
)

page(
    slug="free-tools/outbound-pipeline-calculator", group="Free tools", nav="Outbound pipeline calculator", published=R10, tool=True,
    title="Outbound Pipeline Calculator: Leads, Emails and Mailboxes",
    desc="Free outbound calculator: work back from the meetings you want to the prospects, emails, mailboxes and sending domains you need each month.",
    keywords="outbound calculator, cold email calculator, how many leads do I need, sales meeting calculator, outbound pipeline calculator, how many mailboxes for cold email, lead generation calculator",
    eyebrow="Free tool",
    h1='How much outbound do you need for <span class="serif">your number?</span>',
    answer="Enter the meetings you want each month and your own rates for replies, positive replies and booking. The calculator works backwards to the prospects to contact, the emails to send, and the mailboxes and sending domains that volume needs. The starting values are examples, not benchmarks: replace them with your own numbers.",
    sections=[
        ("Calculate your outbound volume", '<form id="calc-form" class="tool calc" autocomplete="off">'
            '<label>Meetings wanted per month<input name="meetings" type="number" min="1" step="1" value="10"></label>'
            '<label>Reply rate (% of prospects)<input name="reply" type="number" min="0.1" step="0.1" value="3"></label>'
            '<label>Positive replies (% of replies)<input name="positive" type="number" min="1" step="1" value="30"></label>'
            '<label>Positive replies that book (%)<input name="book" type="number" min="1" step="1" value="60"></label>'
            '<label>Emails per mailbox per day<input name="perbox" type="number" min="1" step="1" value="30"></label>'
            '<label>Emails per prospect (sequence steps)<input name="steps" type="number" min="1" step="1" value="3"></label>'
            '<label>Sending days per month<input name="days" type="number" min="1" step="1" value="22"></label>'
            '</form><div id="calc-out" class="tool-out calc-out" aria-live="polite"></div>'
            '<p class="note">Example inputs only; they are not GTM Managers results or industry benchmarks. Mailbox and domain counts assume each mailbox sends every step to its own prospects and three mailboxes share one domain.</p>'),
        ("How to use the result", ul([
            "<b>Prospects</b> is the size of the verified list you need each month. If your market is smaller, raise reply and booking rates through better targeting and copy rather than sending more.",
            "<b>Mailboxes and domains</b> tell you the sending infrastructure to set up and warm before launch. New mailboxes need a warm-up period first; see the <a href=\"/guides/email-warmup/\">warm-up guide</a>.",
            "<b>Improve the rates, not the volume.</b> Better lists and <a href=\"/guides/buying-signals/\">buying signals</a> raise reply rates; <a href=\"/guides/cold-email-copywriting/\">sharper copy</a> raises positive replies.",
        ])),
    ],
    faq=[
        ("How many leads do I need to book one meeting?", "Divide one by the product of your reply rate, positive-reply share and booking rate. With a 3% reply rate, 30% positive and 60% booking, that is about 185 prospects per meeting (1 / (0.03 × 0.30 × 0.60)). Use your own rates in the calculator."),
        ("How many cold emails can one mailbox send per day?", "There is no official number. Many teams keep cold email per mailbox low and spread volume over more mailboxes and separate domains to protect deliverability. Enter the limit you use."),
        ("How many mailboxes should one sending domain have?", "A common setup is two to three mailboxes per sending domain, so that a problem on one domain affects only a small share of sending. The calculator assumes three."),
    ],
    extra_ld=[_app("free-tools/outbound-pipeline-calculator", "Outbound pipeline calculator", "Free calculator that works back from meetings wanted to prospects, emails, mailboxes and sending domains needed.")],
    related=["free-tools/cold-email-domain-checker", "guides/how-to-get-more-b2b-leads", "b2b-lead-generation-agency", "guides/lead-generation-agency-pricing"],
)

page(
    slug="free-tools/gtm-plan-generator", group="Free tools", nav="GTM plan generator", published="2026-12-08", tool=True,
    title="Free GTM Plan Generator: Go-To-Market Plan for Your Company",
    desc="Build a go-to-market plan for your company in two minutes. Answer nine questions and get a one-page GTM plan: market, ICP, positioning, channels, 90 days, metrics.",
    keywords="GTM for my company, GTM plan generator, go-to-market plan generator, free GTM template, GTM plan for my company, go-to-market plan example, GTM strategy template free, GTM sample, GTM app",
    eyebrow="Free tool",
    h1='A go-to-market plan for <span class="serif">your company.</span>',
    answer="Answer nine short questions about your product, buyer, market, proof and price, and this free generator writes a one-page go-to-market (GTM) plan for your company: market, ideal customer, positioning statement, pricing check, one or two channels with first steps, a 90-day plan and the metrics to review weekly. Copy it or save it as a PDF.",
    sections=[
        ("Build your GTM plan", '<form id="plan-form" class="tool plan-form" autocomplete="off"><label>Product or service<input name="product" maxlength="120" placeholder="e.g. Fleet-tracking software"></label><label>Who buys it (role)<input name="buyer" maxlength="120" placeholder="e.g. Heads of operations"></label><label>At which companies<input name="company_type" maxlength="160" placeholder="e.g. 200-2,000 person logistics firms"></label><label>Target market<select name="market"><option>United States</option><option>United Kingdom</option><option>Germany / DACH</option><option>France</option><option>Netherlands / Benelux</option><option>Nordics</option><option>Japan</option><option>Middle East</option><option>Home market</option></select></label><label class="full">The problem you solve<input name="problem" maxlength="200" placeholder="e.g. late deliveries they cannot see coming"></label><label>What they use today instead<input name="alternative" maxlength="160" placeholder="e.g. spreadsheets and phone calls"></label><label>Your proof<input name="proof" maxlength="200" placeholder="e.g. a named customer or a measured result"></label><label>Starting price<input name="price" maxlength="80" placeholder="e.g. EUR 1,500 a month"></label><label>Meetings wanted per month<input name="goal" maxlength="20" placeholder="e.g. 10"></label><fieldset><legend>Channels (pick up to two to start)</legend><label><input type="checkbox" name="channel" value="Outbound email" checked> Outbound email</label><label><input type="checkbox" name="channel" value="LinkedIn outreach" checked> LinkedIn outreach</label><label><input type="checkbox" name="channel" value="Content and SEO / AI search"> Content and SEO / AI search</label><label><input type="checkbox" name="channel" value="Partners and referrals"> Partners and referrals</label><label><input type="checkbox" name="channel" value="Paid ads"> Paid ads</label><label><input type="checkbox" name="channel" value="Events"> Events</label><label><input type="checkbox" name="channel" value="Product-led (free trial)"> Product-led (free trial)</label></fieldset><button class="btn full" type="submit">Build my GTM plan &rarr;</button></form><div id="plan-out" class="tool-out" aria-live="polite"></div><p class="note">Runs in your browser; nothing you type is sent or stored.</p>'),
        ("What a good GTM plan for your company contains", ul([
            "<b>One market first</b>: a country or region where you can win, not a whole continent.",
            "<b>A narrow ideal customer</b>: a role at a type of company, plus the trigger that shows they need you now.",
            "<b>A positioning statement</b>: who it is for, the problem, the alternative you replace and the proof.",
            "<b>One or two channels</b>, done well, before adding more.",
            "<b>A 90-day plan and weekly metrics</b> measured in qualified meetings and pipeline, not opens and clicks.",
        ]) + "<p>Prefer to fill it in by hand? Use the <a href=\"/guides/go-to-market-plan-template/\">one-page GTM plan template</a>, or read the full <a href=\"/guides/go-to-market-strategy/\">GTM strategy guide</a>.</p>"),
    ],
    faq=[
        ("How do I create a GTM plan for my company?", "Pick one market, define the buyer and the trigger that shows a need now, write a positioning statement with proof, choose one or two channels, plan the first 90 days and review qualified meetings weekly. The generator above turns your answers into that plan."),
        ("Is there a free GTM template?", "Yes. This page generates a filled-in one-page GTM plan for free, and our <a href=\"/guides/go-to-market-plan-template/\">GTM plan template</a> gives the blank version with an example."),
        ("What is GTM in a company?", "In a company, GTM (go-to-market) is the plan and the work that take a product to the customers who will pay for it: target market, ideal customer, positioning, pricing, channels, sales process and launch."),
        ("Can someone run the GTM plan for us?", "Yes. GTM Managers is a <a href=\"/go-to-market-agency/\">go-to-market agency</a>: a senior GTM manager runs the plan, from outbound and LinkedIn to booked meetings."),
    ],
    extra_ld=[_app("free-tools/gtm-plan-generator", "GTM plan generator", "Free browser tool that writes a one-page go-to-market plan from nine answers about a company's product, buyer, market, proof and price.")],
    related=["guides/go-to-market-strategy", "guides/go-to-market-plan-template", "free-tools/outbound-pipeline-calculator", "gtm-consulting"],
)

GROUP_ORDER = ["Services", "Free tools", "Regions", "Industries", "Markets", "Compare", "Guides", "Company"]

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

def _gid(g):
    return g.lower().replace(" ", "-")

def hub_body():
    out = []
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g and not p.get("hub")]
        if not items:
            continue
        cards = "".join(f'<a class="card" href="/{p["slug"]}/"><b>{p["nav"]}</b><span>{html.escape(p["desc"])}</span></a>' for p in items)
        out.append(f'<section id="{_gid(g)}"><h2>{g}</h2><div class="cards">{cards}</div></section>')
    return "".join(out)

def jsonld(p):
    u = url(p)
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    if not p.get("hub"):
        crumbs.append({"@type": "ListItem", "position": 2, "name": p["group"], "item": SITE + "/resources/#" + _gid(p["group"])})
    crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": p["nav"], "item": u})
    graph = [
        {"@type": "WebPage", "@id": u + "#webpage", "url": u, "name": p["title"], "description": p["desc"],
         "inLanguage": "en", "datePublished": p.get("published", PREV), "dateModified": modified(p),
         "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BRAND},
         "publisher": {"@type": "Organization", "@id": ORG_ID, "name": BRAND, "url": SITE + "/",
                       "logo": {"@type": "ImageObject", "url": SITE + "/favicon-512x512.png"}},
         "about": {"@id": ORG_ID},
         "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/og-image.png", "width": 1200, "height": 630},
         "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".answer"]},
         "breadcrumb": {"@id": u + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": crumbs},
    ]
    if p["slug"] == "about":
        graph[0]["@type"] = ["WebPage", "AboutPage"]
    if p["group"] == "Guides" and not p.get("hub"):
        graph.append({"@type": "Article", "@id": u + "#article", "headline": strip_tags(p["h1"]), "description": p["desc"],
                      "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "datePublished": p.get("published", PREV),
                      "dateModified": modified(p), "mainEntityOfPage": {"@id": u + "#webpage"}, "inLanguage": "en",
                      "keywords": p["keywords"]})
    graph.extend(p.get("extra_ld", []))
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "@id": u + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faq"]]})
    if p.get("service"):
        areas = p.get("area") or ["United States", "United Kingdom", "Europe", "Germany", "France", "Netherlands", "Ireland", "Nordic countries", "Japan", "United Arab Emirates", "Saudi Arabia"]
        graph.append({"@type": "Service", "@id": u + "#service", "name": p["service"], "serviceType": p["service"],
                      "description": strip_tags(p["answer"]), "provider": {"@id": ORG_ID},
                      "areaServed": [{"@type": "Place", "name": a} for a in areas], "url": u})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

HOW_NAME = {"hire-a-gtm-manager": "hiring a GTM manager", "gtm-manager": "a GTM manager from GTM Managers",
            "b2b-lead-generation-europe": "B2B lead generation in Europe", "b2b-lead-generation-uk": "B2B lead generation in the UK",
            "b2b-lead-generation-usa": "B2B lead generation in the USA", "b2b-lead-generation-netherlands": "B2B lead generation in the Netherlands",
            "network-led-outreach": "network-led outreach", "outsourced-sdr": "an outsourced SDR service",
            "vs/in-house-sdr-team": "replacing an in-house SDR team", "go-to-market-agency": "outsourced go-to-market",
            "guides/go-to-market-strategy": "go-to-market strategy", "guides/how-to-get-leads-for-your-business": "getting leads for your business", "guides/chatgpt-for-lead-generation": "using ChatGPT for lead generation", "guides/ideal-customer-profile": "defining an ideal customer profile"}
PROPER = ("Europe", "France", "Germany", "Japan", "Middle", "Netherlands", "Nordics", "LinkedIn", "UK", "US", "B2B", "AI", "GTM", "SDR")

def _subject(p):
    if p["slug"] in HOW_NAME:
        return HOW_NAME[p["slug"]]
    n = re.sub(r" agency$", "", p["nav"])
    n = re.sub(r" \(.*\)$", "", n)
    return n if n.split(" ")[0] in PROPER or n[:2].isupper() else n[0].lower() + n[1:]

def contextual(h, p):
    """Turn generic section headings into self-contained questions (better AI-answer chunks)."""
    sub = _subject(p)
    return {"How it runs": f"How does {sub} with GTM Managers work?",
            "How an engagement runs": f"How does {sub} with GTM Managers work?",
            "You keep control": "Who owns the domains, lists and leads?",
            "Want it run for you?": "Can GTM Managers run this for you?",
            "What we run": f"What does GTM Managers run for {sub}?",
            "Who it is for": f"Who is {sub} for?",
            "Common mistakes": f"What are common mistakes in {sub}?",
            "Side by side": f"How do they compare side by side?"}.get(h, h)

def _anchor(h):
    return re.sub(r"[^a-z0-9]+", "-", strip_tags(h).lower()).strip("-")[:60].rstrip("-")

_GTM_RE = re.compile(r"\b(GTM manager)\b(?!s| job| \(| vs)")

def link_first_gtm_manager(body):
    """Link the first plain-text 'GTM manager' in a page body to the /gtm-manager/ pillar (internal anchor text)."""
    parts = re.split(r"(<a\b.*?</a>|<h2>.*?</h2>|<th[^>]*>.*?</th>|<[^>]+>)", body, flags=re.S)
    for i, part in enumerate(parts):
        if part.startswith("<"):
            continue
        m = _GTM_RE.search(part)
        if m:
            parts[i] = part[:m.start()] + '<a href="/gtm-manager/">' + m.group(1) + "</a>" + part[m.end():]
            return "".join(parts)
    return body

_SKIP_RE = re.compile(r"(<a.*?</a>|<h[1-6][^>]*>.*?</h[1-6]>|<th[^>]*>.*?</th>|<summary>.*?</summary>|<[^>]+>)", re.S)

def auto_link(body, p):
    """Link the first plain-text mention of key terms to the page that owns the term (contextual internal links)."""
    have = set(re.findall(r'href="/([^"#]*?)/?(?:#[^"]*)?"', body)) | {p["slug"]}
    added = 0
    for pat, target in globals().get("AUTO_LINKS", []):
        if added >= AUTO_MAX:
            break
        if target in have:
            continue
        rx = re.compile(pat) if any(c.isupper() for c in pat.replace("\b", "")) else re.compile(pat, re.I)
        parts = _SKIP_RE.split(body)
        for i, part in enumerate(parts):
            if not part or part.startswith("<"):
                continue
            m = rx.search(part)
            if m:
                parts[i] = part[:m.start()] + f'<a href="/{target}/">' + m.group(0) + "</a>" + part[m.end():]
                body = "".join(parts)
                have.add(target)
                added += 1
                break
    return body

def render(p):
    u = url(p)
    sections = "".join(f'<section id="{_anchor(contextual(h, p))}"><h2>{contextual(h, p)}</h2>{b}</section>' for h, b in p["sections"])
    if p["slug"] != "gtm-manager" and 'href="/gtm-manager/"' not in sections:
        sections = link_first_gtm_manager(sections)
    if not p.get("hub"):
        sections = auto_link(sections, p)
    toc = ""
    if not p.get("hub") and not p.get("tool") and len(p["sections"]) >= 4:
        items = [(_anchor(contextual(h, p)), strip_tags(contextual(h, p))) for h, _ in p["sections"]]
        if p.get("faq"):
            items.append(("faq", "Frequently asked questions"))
        toc = '<nav class="toc" aria-label="On this page"><b>On this page</b><ol>' + "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in items) + "</ol></nav>"
    if p.get("hub"):
        sections = hub_body()
    faq = ""
    if p.get("faq"):
        faq = '<section id="faq"><h2>Frequently asked questions</h2>' + "".join(
            f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p["faq"]) + "</section>"
    if p.get("related"):
        bys = {x["slug"]: x for x in PAGES}
        related = [bys[s] for s in p["related"]]
    else:
        related = [x for x in PAGES if x["group"] == p["group"] and x is not p and not x.get("hub")][:4]
    if p["slug"] != "404":
        bys = {x["slug"]: x for x in PAGES}
        for s in GROUP_FILL.get(p["group"], []):
            if len(related) >= 6:
                break
            if s in bys and s != p["slug"] and bys[s] not in related:
                related.append(bys[s])
    rel = ""
    if related:
        rel = '<section id="keep-reading"><h2>Keep reading</h2><div class="cards">' + "".join(
            f'<a class="card" href="/{x["slug"]}/"><b>{x["nav"]}</b><span>{html.escape(x["desc"])}</span></a>' for x in related) + "</div></section>"
    note = f'<p class="note">{p["note"]}</p>' if p.get("note") else ""
    crumb_mid = f'<a href="/resources/#{_gid(p["group"])}">{p["group"]}</a> / ' if not p.get("hub") else ""
    title = html.escape(p["title"])
    desc = html.escape(p["desc"])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>if(location.protocol==="http:"&&location.hostname==="gtmmanagers.com")location.replace("https:"+location.href.slice(5))</script>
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
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/og-image.png">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="theme-color" content="#07090D">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="alternate" type="application/rss+xml" title="GTM Managers guides" href="/feed.xml">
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
 <nav aria-label="Main"><a href="/go-to-market-agency/">Services</a><a href="/go-to-market/">GTM guide</a><a href="/resources/#free-tools">Free tools</a><a href="/resources/">Resources</a><a class="btn" href="{CONTACT}">Book a GTM call &rarr;</a></nav>
</div></header>
<main class="wrap">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / {crumb_mid}<span>{p["nav"]}</span></nav>
 <p class="eyebrow">{p["eyebrow"]}</p>
 <h1>{p["h1"]}</h1>
 <p class="answer">{p["answer"]}</p>
 <p class="cta-row"><a class="btn" href="{CONTACT}">Book a 30-minute GTM call &rarr;</a> <span>Updated {datetime.date.fromisoformat(modified(p)).strftime("%-d %B %Y") if os.name != "nt" else datetime.date.fromisoformat(modified(p)).strftime("%#d %B %Y")}</span></p>
 {toc}{sections}
 {faq}
 {rel}
 <section class="cta" id="contact">
  <h2>Your product deserves <span class="serif">an audience.</span></h2>
  <p>A 30-minute call with a senior GTM manager: which market and channel we would start with, and what your first campaign and first month would look like. No obligation.</p>
  {LEAD_FORM}
 </section>
 {note}
</main>
<footer class="foot"><div class="wrap">
 <div class="foot-top"><a class="brand" href="/"><b>GTM</b> <i>Managers</i><em aria-hidden="true">&#9679;</em></a><p>Go-to-market and lead generation for products and enterprises selling into the US, UK, Europe, Japan and the Middle East.</p></div>
 <div class="foot-cols">{footer_links()}</div>
 <p class="copy">&copy; 2026 GTM Managers &middot; Product is king. Distribution is god.</p>
</div></footer>
<a class="sticky-cta" href="#contact">Book a 30-minute GTM call &rarr;</a>
<script src="/assets/lead.js?v=2" defer></script>{'<script src="/assets/tools.js?v=2" defer></script>' if p.get("tool") else ""}
</body>
</html>
'''

for _p in PAGES:
    if _p["slug"] == "guides/how-to-get-recommended-by-chatgpt":
        _p["related"] = ["ai-search-optimization", "guides/chatgpt-for-lead-generation", "guides/how-to-get-leads-for-your-business", "b2b-lead-generation-agency"]

# ---------- Round 14 (2026-12-09): GTM topical depth - pillar hub plus four in-depth guides ----------
R14 = "2026-12-09"

page(
    slug="go-to-market", group="Guides", nav="Go-to-market: the complete guide", published=R14,
    title="Go-To-Market (GTM): The Complete Guide for B2B Companies",
    desc="Everything about go-to-market in one place: what GTM means, strategy, motions, team, plan, playbook, pricing, launch, metrics and execution, with links to each guide.",
    keywords="go to market, go-to-market, GTM, go-to-market guide, GTM guide, go-to-market explained, what is go to market, GTM complete guide, go-to-market for B2B",
    eyebrow="Complete guide",
    h1='Go-to-market, <span class="serif">explained end to end.</span>',
    answer="Go-to-market (GTM) is how a company takes a product to the buyers who will pay for it. It covers choosing the market and ideal customer, positioning, pricing and packaging, the GTM motion and channels, the team, the launch, and the metrics that show it is working. This guide explains each part and links to an in-depth page for every step.",
    sections=[
        ("The parts of go-to-market, in order", table(["Step", "The question", "In-depth guide"], [
            ["1. Understand GTM", "What does go-to-market mean, and how is it different from marketing?", "<a href=\"/guides/what-is-gtm/\">What GTM means</a>, <a href=\"/guides/go-to-market-vs-marketing-strategy/\">GTM vs marketing, sales and RTM</a>"],
            ["2. Pick the market and buyer", "Who has the most urgent problem we solve and can buy soon?", "<a href=\"/guides/ideal-customer-profile/\">Ideal customer profile</a>, <a href=\"/guides/buying-signals/\">buying signals</a>"],
            ["3. Choose the motion", "Sales-led, product-led, partner-led, account-based or outbound-led?", "<a href=\"/guides/types-of-go-to-market-strategy/\">8 types of GTM strategy</a>"],
            ["4. Price and package", "What do we charge, and how do buyers upgrade?", "<a href=\"/guides/gtm-pricing-and-packaging/\">Pricing and packaging</a>"],
            ["5. Write the strategy and plan", "What is the plan, who owns it, by when?", "<a href=\"/guides/go-to-market-strategy/\">GTM strategy</a>, <a href=\"/guides/go-to-market-plan-template/\">plan template</a>, <a href=\"/free-tools/gtm-plan-generator/\">plan generator</a>"],
            ["6. Turn it into a playbook", "How does the team run it every week?", "<a href=\"/guides/gtm-playbook/\">GTM playbook</a>"],
            ["7. Build the team", "Who does what?", "<a href=\"/guides/go-to-market-team/\">GTM team</a>, <a href=\"/gtm-manager/\">GTM manager</a>, <a href=\"/guides/what-is-a-gtm-engineer/\">GTM engineer</a>"],
            ["8. Launch", "What must be ready before, during and after launch?", "<a href=\"/guides/go-to-market-launch-checklist/\">GTM launch checklist</a>"],
            ["9. Create pipeline", "How do buyers hear from us?", "<a href=\"/guides/what-is-outbound-lead-generation/\">Outbound</a>, <a href=\"/guides/linkedin-prospecting/\">LinkedIn</a>, <a href=\"/guides/how-to-get-recommended-by-chatgpt/\">AI search</a>"],
            ["10. Measure and scale", "Is it working, and what do we add next?", "<a href=\"/guides/gtm-metrics/\">GTM metrics</a>"]])),
        ("Go-to-market by company type", ul([
            "<b>SaaS and software</b>: see <a href=\"/guides/saas-go-to-market-strategy/\">SaaS go-to-market strategy</a> and <a href=\"/lead-generation-for-saas/\">lead generation for SaaS</a>.",
            "<b>AI companies</b>: see <a href=\"/lead-generation-for-ai-companies/\">lead generation for AI companies</a>.",
            "<b>Startups</b>: see <a href=\"/lead-generation-for-startups/\">lead generation for startups</a>.",
            "<b>Manufacturers and exporters</b>: see <a href=\"/lead-generation-for-manufacturers/\">lead generation for manufacturers</a>.",
            "<b>Enterprises opening new regions</b>: see <a href=\"/enterprise-lead-generation/\">enterprise lead generation</a>.",
        ])),
        ("Go-to-market by region", "<p>Buyers, language, channels and email rules change by market. See <a href=\"/us-market-entry/\">US</a>, <a href=\"/uk-market-entry/\">UK</a>, <a href=\"/europe-market-entry/\">Europe</a>, <a href=\"/germany-market-entry/\">Germany and DACH</a>, <a href=\"/france-market-entry/\">France</a>, <a href=\"/netherlands-market-entry/\">Benelux</a>, <a href=\"/nordics-market-entry/\">Nordics</a>, <a href=\"/japan-market-entry/\">Japan</a> and <a href=\"/middle-east-market-entry/\">Middle East</a> market entry, and the <a href=\"/guides/gdpr-cold-email/\">European cold email rules</a>.</p>"),
        ("Do it yourself, or have it run for you", table(["Option", "Best when", "Read"], [
            ["In-house team", "You can hire and manage marketing, SDRs and sales", "<a href=\"/guides/go-to-market-team/\">GTM team</a>"],
            ["Fractional GTM manager", "You need senior GTM leadership part-time", "<a href=\"/hire-a-gtm-manager/\">Hire a GTM manager</a>"],
            ["GTM consulting", "You need a plan, and your team will execute", "<a href=\"/gtm-consulting/\">GTM consulting</a>"],
            ["GTM agency / GTM as a service", "You want strategy and execution run for you", "<a href=\"/go-to-market-agency/\">GTM agency</a>, <a href=\"/gtm-as-a-service/\">GTM as a service</a>"]])),
        ("Terms you will meet", "<p>GTM motion, ICP, SDR, BDR, RTM, pipeline coverage, CAC payback, GEO and more are defined in the <a href=\"/glossary/\">GTM glossary</a>.</p>"),
    ],
    faq=[
        ("What is go-to-market?", "Go-to-market (GTM) is how a company brings a product to the buyers who will pay for it: the target market and customer, positioning, pricing, channels, sales process, launch and metrics."),
        ("What are the main parts of a go-to-market strategy?", "Target market and ideal customer profile, value proposition and positioning, pricing and packaging, the GTM motion and channels, the team and owners, the launch plan, and the metrics reviewed each week."),
        ("What is the difference between a GTM strategy, a GTM plan and a GTM playbook?", "The strategy is the set of choices: who, what, why and through which channels. The plan turns those choices into owners, dates and budgets. The playbook documents how the team executes week to week: messages, steps and rules."),
        ("Where should a B2B company start with go-to-market?", "With one market and one buyer. Write the ideal customer profile, choose one motion and one or two channels, launch small, and measure qualified meetings weekly before expanding."),
    ],
    related=["guides/go-to-market-strategy", "guides/types-of-go-to-market-strategy", "guides/gtm-playbook", "go-to-market-agency"],
)

page(
    slug="guides/gtm-playbook", group="Guides", nav="GTM playbook", published=R14,
    title="GTM Playbook: What It Is and How to Write One (Template)",
    desc="What a go-to-market playbook is, how it differs from a GTM strategy and plan, the ten sections to include, and a template your team can fill in.",
    keywords="GTM playbook, go-to-market playbook, GTM playbook template, sales playbook vs GTM playbook, how to write a GTM playbook, outbound playbook, B2B GTM playbook",
    eyebrow="Guide",
    h1='The GTM playbook: how your team <span class="serif">runs go-to-market.</span>',
    answer="A GTM playbook is the written guide to how a team executes its go-to-market strategy week to week. It records the ideal customer profile, buying signals, messages for each persona, the outreach sequence for each channel, qualification rules, hand-offs, objection answers and the metrics reviewed. A strategy says what to do; a playbook says exactly how, so anyone on the team can repeat it.",
    sections=[
        ("Strategy vs plan vs playbook", table(["", "GTM strategy", "GTM plan", "GTM playbook"], [
            ["Answers", "Who, what, why, which channels", "Who owns what, by when, with what budget", "Exactly how the work is done"],
            ["Changes", "Rarely", "Each quarter or launch", "Every few weeks, as you learn"],
            ["Used by", "Leadership", "Leadership and team leads", "Everyone doing the work"],
            ["Read", "<a href=\"/guides/go-to-market-strategy/\">Strategy guide</a>", "<a href=\"/guides/go-to-market-plan-template/\">Plan template</a>", "This page"]])),
        ("The ten sections of a GTM playbook", ol([
            "<b>Ideal customer profile</b>: company type, size, region, and the roles that sign and use. See <a href=\"/guides/ideal-customer-profile/\">ICP guide</a>.",
            "<b>Personas</b>: for each role, their goals, problems, and the words they use.",
            "<b>Buying signals</b>: the events that move an account to the top of the list. See <a href=\"/guides/buying-signals/\">buying signals</a>.",
            "<b>Positioning and proof</b>: the one-line value proposition, the proof points, and how you compare with alternatives.",
            "<b>Messages by persona and signal</b>: approved first lines, emails and LinkedIn messages. See <a href=\"/guides/b2b-cold-email-templates/\">cold email templates</a>.",
            "<b>Sequences by channel</b>: the steps, timing and channel for each touch.",
            "<b>Qualification rules</b>: what makes a lead qualified, written down and agreed with sales.",
            "<b>Hand-offs</b>: who takes a reply, how fast, and what context they receive.",
            "<b>Objections and answers</b>: the ten most common objections and the best current replies.",
            "<b>Metrics and review rhythm</b>: what is reviewed weekly and monthly. See <a href=\"/guides/gtm-metrics/\">GTM metrics</a>.",
        ])),
        ("Playbook template", table(["Section", "Fill in"], [
            ["ICP", "Industry, size, region, tech, signals; roles that sign and use"],
            ["Persona 1", "Role, goals, top three problems, the phrase they use for the problem"],
            ["Signals", "Top five signals, where to find each, how fresh it must be"],
            ["Value proposition", "For [role] at [company type] who [problem], we [outcome], proven by [proof]"],
            ["Message A", "Trigger line, problem, proof, small question; under 90 words"],
            ["Sequence", "Day 1 email, day 3 LinkedIn, day 6 follow-up, day 11 final note"],
            ["Qualified means", "Right role, right company, in a target market, replied with interest, agreed to talk"],
            ["Hand-off", "Who replies within how many minutes, and where it is logged"],
            ["Objections", "'Not now', 'we use X', 'send info', 'no budget': best current answers"],
            ["Review", "Weekly: replies, meetings, pipeline by segment and message; monthly: win rate and CAC"]])
            + "<p>Copy this table into your own document. To draft the strategy first, use the free <a href=\"/free-tools/gtm-plan-generator/\">GTM plan generator</a>.</p>"),
        ("Keeping the playbook alive", ul([
            "Change one thing at a time and record what changed and when.",
            "Promote messages that book qualified meetings; retire the rest.",
            "Add every new objection the week you hear it.",
            "Write a separate version for each market: a US playbook will not work unchanged in Germany or Japan.",
        ])),
        ("Want it written and run for you?", "<p>A <a href=\"/hire-a-gtm-manager/\">senior GTM manager</a> from GTM Managers writes the playbook with you, runs it across email and LinkedIn, and updates it every week from real replies. See <a href=\"/go-to-market-agency/\">GTM agency</a>.</p>"),
    ],
    faq=[
        ("What is a GTM playbook?", "A GTM playbook is a written guide to how a team executes its go-to-market strategy: ICP, personas, buying signals, messages, outreach sequences, qualification rules, hand-offs, objection handling and metrics."),
        ("What is the difference between a GTM playbook and a sales playbook?", "A sales playbook covers how sales runs deals, from discovery to close. A GTM playbook is broader: it also covers targeting, messaging and how marketing and sales development create the first conversations."),
        ("How long should a GTM playbook be?", "Long enough that a new team member can run it without asking: usually a few pages plus approved message examples. A short, current playbook beats a long, outdated one."),
        ("How often should you update a GTM playbook?", "Review it weekly and update it whenever a message, segment or objection answer clearly performs better or worse."),
    ],
    related=["go-to-market", "guides/go-to-market-plan-template", "guides/go-to-market-strategy", "guides/b2b-cold-email-templates"],
)

page(
    slug="guides/saas-go-to-market-strategy", group="Guides", nav="SaaS go-to-market strategy", published=R14,
    title="SaaS Go-To-Market Strategy: Motions, Pricing and Channels",
    desc="How to build a SaaS go-to-market strategy: choosing product-led or sales-led, pricing, the first channels, and the SaaS metrics to track, with an example.",
    keywords="SaaS go-to-market strategy, SaaS GTM strategy, B2B SaaS go-to-market, SaaS GTM, product-led vs sales-led SaaS, SaaS launch strategy, SaaS GTM motion, go-to-market for software",
    eyebrow="Guide",
    h1='SaaS go-to-market <span class="serif">strategy.</span>',
    answer="A SaaS go-to-market strategy decides how a software product reaches paying customers: the ideal customer, the motion (product-led, sales-led or a hybrid), pricing and packaging, the first channels and the metrics. Most B2B SaaS companies start with founder-led sales to one narrow segment, prove repeatable meetings and wins, then add product-led onboarding or a sales team depending on deal size.",
    sections=[
        ("Choose the motion by deal size", table(["Deal size", "Typical motion", "Why"], [
            ["Low (self-serve plans)", "Product-led: free trial or freemium", "A sales conversation costs more than the deal is worth"],
            ["Mid-market", "Hybrid: product-led sign-up plus sales assist", "Teams try the product, then a salesperson helps them buy and expand"],
            ["Enterprise", "Sales-led and account-based", "Several people decide; security, legal and procurement are involved"]])
            + "<p>Where the lines fall differs by market and product; use this as a direction, not a rule. See all <a href=\"/guides/types-of-go-to-market-strategy/\">8 GTM motions</a>.</p>"),
        ("The SaaS GTM steps", ol([
            "<b>Narrow the ICP</b> to one segment where the problem is urgent. See <a href=\"/guides/ideal-customer-profile/\">ICP</a>.",
            "<b>Founder-led sales first</b>: the founder runs the first conversations to learn the buyer's words and objections.",
            "<b>Price around a value metric</b>, such as users, usage or records. See <a href=\"/guides/gtm-pricing-and-packaging/\">pricing and packaging</a>.",
            "<b>Pick one or two channels</b>: outbound email and LinkedIn for sales-led; search, content and integrations for product-led.",
            "<b>Build the onboarding</b> so new customers reach value quickly; for product-led, this is the main sales tool.",
            "<b>Write the playbook</b> once meetings are repeatable. See <a href=\"/guides/gtm-playbook/\">GTM playbook</a>.",
            "<b>Hire or outsource</b> SDRs and AEs only after one channel reliably books qualified meetings.",
        ])),
        ("SaaS metrics to track", table(["Metric", "What it shows"], [
            ["MRR / ARR", "Monthly and annual recurring revenue"],
            ["Activation rate", "Share of sign-ups that reach first value (product-led)"],
            ["Trial-to-paid conversion", "Share of trials that become paying customers"],
            ["Qualified meetings and pipeline", "Sales-led top of funnel"],
            ["CAC and CAC payback", "Cost to win a customer, and months to earn it back"],
            ["Net revenue retention (NRR)", "Whether existing customers grow after churn"],
            ["Logo churn", "Share of customers lost in a period"]])
            + "<p>Formulas are in <a href=\"/guides/gtm-metrics/\">GTM metrics</a>.</p>"),
        ("A worked example", "<p>A B2B SaaS tool for finance teams, priced per user. <b>ICP</b>: finance leaders at 100-1,000 person companies in the UK, triggered by a new CFO or a finance systems hire. <b>Motion</b>: sales-led to start, with a free trial added later for small teams. <b>Channels</b>: short outcome-first email from separate warmed domains plus LinkedIn from the founder. <b>Measure</b>: qualified meetings and pipeline weekly; activation and trial conversion once self-serve launches. This is an illustrative pattern, not a client result.</p>"),
        ("Common SaaS GTM mistakes", ul([
            "Adding a free plan before knowing which users become paying customers.",
            "Hiring a sales team before the founder can sell repeatably.",
            "Targeting every company size at once with one message.",
            "Pricing per user when value comes from usage, or the reverse.",
            "Measuring sign-ups instead of activation and paid conversion.",
        ])),
        ("Want it run for you?", "<p>GTM Managers runs the sales-led side of SaaS go-to-market: outbound email, LinkedIn, buying signals and AI-search visibility, with qualified calls booked in the US, UK, Europe, Japan and the Middle East. See <a href=\"/lead-generation-for-saas/\">lead generation for SaaS</a>.</p>"),
    ],
    faq=[
        ("What is a SaaS go-to-market strategy?", "The plan for how a software product reaches paying customers: ideal customer, GTM motion, pricing and packaging, channels, onboarding and the metrics reviewed."),
        ("Should a SaaS company be product-led or sales-led?", "It depends on deal size and complexity. Low-priced tools one user can adopt suit product-led growth; larger deals with several decision-makers need sales-led or account-based motions. Many SaaS companies combine both."),
        ("What is founder-led sales?", "Founder-led sales is when a founder personally runs the first sales conversations, before hiring salespeople, to learn what buyers need and which messages work."),
        ("When should a SaaS startup hire salespeople?", "Once the founder can book and win deals in one segment repeatably, and the messages and qualification rules are written down in a playbook a new hire can follow."),
    ],
    related=["lead-generation-for-saas", "guides/types-of-go-to-market-strategy", "guides/gtm-pricing-and-packaging", "go-to-market"],
)

page(
    slug="guides/go-to-market-launch-checklist", group="Guides", nav="GTM launch checklist", published=R14,
    title="Go-To-Market Launch Checklist: Before, During and After",
    desc="A practical go-to-market launch checklist for B2B products and market entries: what to have ready before launch, what to do in launch week, and the first 90 days.",
    keywords="go-to-market launch checklist, GTM launch checklist, product launch checklist, B2B product launch plan, market launch checklist, GTM launch plan, launch readiness checklist",
    eyebrow="Checklist",
    h1='Go-to-market launch <span class="serif">checklist.</span>',
    answer="A go-to-market launch checklist lists what must be ready before a product launch or market entry, what happens in launch week, and what to review in the first 90 days. Before launch: ICP, positioning, pricing, website, sales materials, sending infrastructure and tracking. Launch week: announce, start outreach, reply fast. After: review meetings and pipeline weekly and fix the weakest step.",
    sections=[
        ("Before launch (4-6 weeks out)", ul([
            "Ideal customer profile and target account list written and agreed. See <a href=\"/guides/ideal-customer-profile/\">ICP</a>.",
            "Positioning, value proposition and three proof points approved.",
            "Pricing and packaging decided. See <a href=\"/guides/gtm-pricing-and-packaging/\">pricing and packaging</a>.",
            "Website and landing page live, with a clear call to action and a working form.",
            "Answer pages for the questions buyers ask, so Google and AI assistants can find you. See <a href=\"/guides/how-to-get-recommended-by-chatgpt/\">AI search</a>.",
            "Sales materials: a short deck, a one-pager and a demo script.",
            "Separate sending domains set up with SPF, DKIM and DMARC and warming up. Check with the free <a href=\"/free-tools/cold-email-domain-checker/\">domain checker</a>; see <a href=\"/guides/email-warmup/\">warm-up</a>.",
            "CRM ready, with stages and the definition of a qualified lead.",
            "Local rules checked for each market, for example <a href=\"/guides/gdpr-cold-email/\">European email rules</a>.",
            "Owners named for every item, and a launch date agreed.",
        ])),
        ("Launch week", ul([
            "Announce to customers, partners and your network; ask for introductions.",
            "Post from founders' and leaders' LinkedIn profiles.",
            "Start outreach to the first segment at modest volume.",
            "Reply to every inbound lead within minutes, not hours.",
            "Log every conversation, objection and question.",
        ])),
        ("First 90 days", table(["When", "Review", "Act"], [
            ["Weekly", "Replies, positive replies and qualified meetings by segment and message", "Keep the best message, change one thing at a time"],
            ["Day 30", "Which segment and channel produce qualified meetings", "Shift effort toward what works"],
            ["Day 60", "Meeting-to-opportunity rate and objections", "Fix positioning or qualification where deals stall"],
            ["Day 90", "Pipeline created, early wins and CAC", "Decide: scale, add a channel, or re-target"]])
            + "<p>See <a href=\"/guides/gtm-metrics/\">GTM metrics</a> for formulas and <a href=\"/free-tools/outbound-pipeline-calculator/\">the pipeline calculator</a> to plan volume.</p>"),
        ("Launch mistakes to avoid", ul([
            "Launching to 'everyone' instead of one segment.",
            "Sending cold email from the main domain on day one, with no warm-up.",
            "No owner for inbound replies, so leads wait for days.",
            "Judging the launch on one week of data.",
        ])),
        ("Want help launching?", "<p>GTM Managers prepares the infrastructure, writes the messages and runs outreach from launch day, in the US, UK, Europe, Japan and the Middle East. See <a href=\"/go-to-market-agency/\">GTM agency</a> and <a href=\"/europe-market-entry/\">market entry</a>.</p>"),
    ],
    faq=[
        ("What should be on a go-to-market launch checklist?", "ICP and target accounts, positioning and proof, pricing, website and landing page, sales materials, sending infrastructure and warm-up, CRM and qualification rules, local legal checks, owners and a launch date; then launch-week actions and a 90-day review plan."),
        ("How long before launch should you start preparing?", "Four to six weeks is a practical minimum for B2B, mostly because new sending domains need time to warm up and sales materials need customer feedback."),
        ("How do you measure a product launch?", "In the first weeks by replies and qualified meetings in the target segment; by day 90, by pipeline created, early wins and acquisition cost."),
    ],
    related=["go-to-market", "guides/go-to-market-plan-template", "guides/email-warmup", "guides/gtm-metrics"],
)

page(
    slug="guides/gtm-pricing-and-packaging", group="Guides", nav="GTM pricing and packaging", published=R14,
    title="B2B Pricing and Packaging for Go-To-Market: Models Explained",
    desc="How to price and package a B2B product for go-to-market: flat-rate, per-user, usage-based, tiered, freemium and hybrid pricing, value metrics and tiers.",
    keywords="GTM pricing strategy, pricing and packaging, B2B pricing models, SaaS pricing models, per-seat vs usage-based pricing, value metric, good better best pricing, freemium vs free trial, go-to-market pricing",
    eyebrow="Guide",
    h1='Pricing and packaging <span class="serif">for go-to-market.</span>',
    answer="Pricing and packaging decide what a product costs, how customers are billed and what they get at each level. Common B2B models are flat-rate, per-user, usage-based, tiered, freemium and hybrid. Pick a value metric that grows with the value customers get, package it into two or three tiers, and test the price with your first buyers before publishing it widely.",
    sections=[
        ("Pricing models compared", table(["Model", "How it works", "Works best when", "Watch out for"], [
            ["Flat-rate", "One price for everything", "The product is simple and buyers are similar", "Leaves money on the table with large customers"],
            ["Per-user (per-seat)", "Price per person using it", "Value grows with the number of users", "Customers limit seats to save money"],
            ["Usage-based", "Price per unit used: calls, records, messages", "Usage tracks value closely", "Bills are harder for buyers to predict"],
            ["Tiered", "Several plans with more features or limits", "Customer segments need different things", "Too many tiers confuse buyers"],
            ["Freemium", "A free plan forever, paid upgrades", "Many users can adopt alone and some upgrade", "Free users cost money to serve"],
            ["Free trial", "Full product free for a limited time", "Value is visible within days", "Trials end before setup is done"],
            ["Hybrid", "A base fee plus usage or seats", "You need predictable revenue and fair scaling", "More complex to explain"]])),
        ("Choose a value metric", "<p>A value metric is the unit you charge for. It should grow as the customer gets more value, be easy to understand, and be easy to measure. Examples: users for a collaboration tool, contacts for a CRM or email tool, transactions for a payments product. If customers get more value but you charge the same, revenue will not grow with them; if the metric grows faster than value, they will feel overcharged.</p>"),
        ("Packaging: good, better, best", ul([
            "<b>Two or three tiers</b> are usually enough: an entry plan, a core plan most buyers choose, and an advanced plan for larger customers.",
            "<b>Separate tiers by what segments need</b>, such as security, admin controls, integrations or support, not by removing basic features.",
            "<b>Make the middle tier the obvious choice</b> for your ideal customer.",
            "<b>Keep an enterprise option</b> with custom terms for large deals that need procurement and legal review.",
        ])),
        ("How pricing shapes the GTM motion", table(["If your pricing is", "Your motion is usually", "Read"], [
            ["Low and self-serve", "Product-led", "<a href=\"/guides/saas-go-to-market-strategy/\">SaaS GTM</a>"],
            ["Mid-range with a sales-assisted upgrade", "Hybrid", "<a href=\"/guides/types-of-go-to-market-strategy/\">GTM motions</a>"],
            ["High, custom or annual contracts", "Sales-led or account-based", "<a href=\"/account-based-outreach/\">Account-based outreach</a>"]])),
        ("Testing price with first buyers", ol([
            "State the price early in sales conversations and note the reactions.",
            "Ask what the buyer compares you with and what that costs.",
            "Raise the price for new prospects until some push back, and track win rate as you do.",
            "Write the final price and packaging into the <a href=\"/guides/gtm-playbook/\">GTM playbook</a>.",
        ])),
        ("Want help taking it to market?", "<p>GTM Managers does not set your price, but runs the outreach that puts it in front of buyers and reports how they react. See <a href=\"/go-to-market-agency/\">GTM agency</a>.</p>"),
    ],
    faq=[
        ("What is pricing and packaging in go-to-market?", "Pricing is what you charge and how you bill. Packaging is what each plan includes. Together they decide who can buy, how deals are sized and which GTM motion fits."),
        ("What are the main B2B pricing models?", "Flat-rate, per-user (per-seat), usage-based, tiered, freemium, free trial and hybrid models that combine a base fee with seats or usage."),
        ("What is a value metric?", "A value metric is the unit a product charges for, such as users, contacts or transactions. A good value metric grows as the customer gets more value from the product."),
        ("Freemium or free trial?", "Freemium suits products many people can use alone, with some upgrading over time. A free trial suits products whose value is clear within days. Neither suits products that need setup or several decision-makers; use a guided pilot instead."),
    ],
    related=["go-to-market", "guides/saas-go-to-market-strategy", "guides/types-of-go-to-market-strategy", "guides/go-to-market-strategy"],
)

# ---------- Round 15 (2026-12-09): "GTM lead", "GTM leader", "head of GTM", "GTM lead manager" on the /gtm-manager/ pillar ----------
GTM_LEAD_SECTION = ("GTM lead, GTM leader, head of GTM: the titles compared", table(["Title", "Typical scope", "Usually reports to"], [
    ["GTM manager", "Plans and runs go-to-market for one product, segment or market", "Head of GTM, VP, or a founder"],
    ["GTM lead / senior GTM manager", "Owns GTM for a product line or region, often leading a small team", "Head of GTM or a VP"],
    ["Head of GTM / GTM leader", "Owns the whole go-to-market: strategy, team and pipeline targets across marketing, sales development and sales", "CEO, CRO or COO"],
    ["VP or Chief GTM / revenue officer (CRO)", "Owns revenue across sales, marketing and customer success", "CEO"]])
    + "<p>Titles vary by company: in a startup, the 'GTM lead' may be the only GTM person and report to the founder; in a large company, it may be a team lead under a head of GTM. Read the scope and the targets in the <a href=\"/guides/gtm-manager-job-description/\">job description</a>, not just the title.</p>"
    + "<p><b>GTM lead manager</b> is used in two ways. Most often it means a senior GTM manager who leads others: a GTM lead. Sometimes it means the person who manages <i>lead generation</i> inside go-to-market, also called a demand generation or lead generation manager, measured on qualified leads and meetings. GTM Managers covers both for clients: a <a href=\"/hire-a-gtm-manager/\">senior GTM manager</a> who leads the plan, and a <a href=\"/b2b-lead-generation-agency/\">lead generation engine</a> that books qualified calls.</p>")

GTM_LEAD_FAQ = [
    ("What is a GTM lead?", "A GTM lead is a senior go-to-market role that owns GTM for a product, segment or region, often leading a small team. In startups, the GTM lead may be the first and only go-to-market hire, reporting to the founder."),
    ("What is a GTM lead manager?", "Usually a senior GTM manager who leads other people, the same as a GTM lead. The term is also used for the manager responsible for lead generation within go-to-market, measured on qualified leads and meetings."),
    ("Is a GTM lead the same as a GTM manager?", "They overlap. GTM lead usually signals more seniority or team leadership than GTM manager, but companies use the titles differently, so check the scope and targets in the job description."),
    ("What does a head of GTM do?", "A head of GTM, or GTM leader, owns the whole go-to-market: strategy, the team across marketing, sales development and sales, and the pipeline and revenue targets. They usually report to the CEO or chief revenue officer."),
]

for _p in PAGES:
    if _p["slug"] == "gtm-manager":
        _p["title"] = "GTM Manager / GTM Lead: Meaning, Role, Skills, Full Form"
        _p["desc"] = "GTM manager means go-to-market manager. Role, full form, skills, GTM lead and head of GTM compared, jobs, and how it differs from Google Tag Manager."
        _p["keywords"] += ", GTM lead, GTM lead manager, GTM leader, head of GTM, GTM lead vs GTM manager, go-to-market lead"
        _i = [h for h, _ in _p["sections"]].index("GTM manager full form") + 1
        _p["sections"].insert(_i, GTM_LEAD_SECTION)
        _p["faq"] = _p["faq"][:4] + GTM_LEAD_FAQ + _p["faq"][4:]

# ---------- Round 13 (2026-12-09): shorter titles and extra question-form answers on thin pages ----------
TITLE_FIX = {
    "lead-generation-for-ai-companies": "Lead Generation for AI Companies and AI Startups",
    "vs/clay": "Clay Alternative: GTM Managers vs Clay (Done-for-You)",
    "guides/what-is-outbound-lead-generation": "What Is Outbound Lead Generation? How It Works for B2B",
    "guides/lead-generation-agency-pricing": "How Much Does a B2B Lead Generation Agency Cost? (Pricing)",
    "guides/gtm-agency-vs-marketing-agency": "GTM Agency vs Marketing Agency vs Lead Gen Agency",
    "outsourced-sdr": "Outsourced SDR Services: SDR-as-a-Service for B2B",
    "guides/go-to-market-vs-marketing-strategy": "Go-To-Market vs Marketing Strategy, Sales and RTM",
    "guides/ideal-customer-profile": "Ideal Customer Profile (ICP): How to Define One + Template",
    "guides/how-to-choose-a-gtm-agency": "How to Choose a GTM Agency: Checklist and Red Flags",
}
DESC_FIX = {
    "guides/go-to-market-team": "Who is on a go-to-market (GTM) team: product marketing, marketing, SDRs, sales, customer success, RevOps and GTM engineering, by company stage.",
}
EXTRA_FAQ = {
    "ai-search-optimization": [
        ("How is GEO different from SEO?", "SEO aims to rank pages in search results. GEO aims to get your company named and cited inside AI-written answers. They share foundations, such as crawlable pages, clear answers and trusted mentions, but GEO puts more weight on direct answers, consistent facts about your company and third-party mentions."),
        ("Which AI assistants does AI search optimization cover?", "The assistants B2B buyers use to research providers: ChatGPT, Claude, Gemini, Perplexity, Microsoft Copilot and Google's AI Overviews and AI Mode."),
        ("How do you measure AI search visibility?", "By asking the assistants a fixed set of real buyer questions on a regular schedule and recording whether your company is mentioned or cited, and by tracking referral visits from AI assistants in your analytics."),
    ],
    "linkedin-outreach-agency": [
        ("What does a LinkedIn outreach agency do?", "It finds the decision-makers you want to reach on LinkedIn, writes connection requests and messages in your voice, manages the conversations and books meetings with those who are interested."),
        ("What should a LinkedIn connection message say?", "Keep it short and specific: why you are connecting with this person, based on their role or a recent event, with no pitch in the first message. See <a href=\"/guides/linkedin-prospecting/\">LinkedIn prospecting messages</a>."),
    ],
    "account-based-outreach": [
        ("What is a buying committee?", "The group of people who influence or approve a B2B purchase, such as the economic buyer, the day-to-day users, IT or security, finance and procurement. Account-based outreach contacts several of them in each target account."),
        ("How long does account-based outreach take to work?", "First conversations can start within weeks of launch, but enterprise deals usually take months to close because several people must agree. Measure meetings and engaged accounts first, then pipeline."),
    ],
    "guides/sdr-vs-bdr": [
        ("What does SDR stand for?", "SDR stands for sales development representative: a salesperson who qualifies leads and books meetings for account executives."),
        ("What does BDR stand for?", "BDR stands for business development representative: a salesperson who prospects outbound to new companies and books meetings for account executives."),
        ("What comes after an SDR or BDR role?", "The usual next step is account executive, closing deals rather than booking them. Other paths include SDR team lead or manager, and moves into marketing, partnerships or revenue operations."),
    ],
    "gtm-consulting": [
        ("How is GTM consulting priced?", "Common models are a fixed fee for a defined project such as a market-entry plan, a monthly retainer for ongoing advice, and hourly advisory. Execution, such as running outbound, is usually priced separately. See <a href=\"/guides/lead-generation-agency-pricing/\">pricing models</a>."),
        ("What does a GTM consulting engagement deliver?", "Usually a written go-to-market plan: target market, ideal customer profile, positioning, GTM motion, channels, a launch timeline, owners and the metrics to review. See the <a href=\"/guides/go-to-market-plan-template/\">GTM plan template</a>."),
    ],
    "us-market-entry": [
        ("Is cold email legal in the US?", "Yes. B2B cold email is allowed under the US CAN-SPAM Act, provided headers and subject lines are not misleading, the message includes a valid postal address and a clear way to opt out, and opt-out requests are honoured promptly. This is general information, not legal advice."),
        ("Which US cities should we target first?", "Pick by where your buyers cluster rather than by city size: for example, a vertical's industry hubs or the regions where your existing customers' peers operate. Outreach itself can cover all US time zones from the start."),
    ],
    "japan-market-entry": [
        ("Do we need Japanese-language materials to sell in Japan?", "In most cases, yes. Many Japanese B2B buyers expect Japanese-language websites, proposals and documentation, and an introduction through a trusted partner or contact usually helps more than cold outreach alone."),
    ],
}
for _p in PAGES:
    if _p["slug"] in TITLE_FIX:
        _p["title"] = TITLE_FIX[_p["slug"]]
    if _p["slug"] in DESC_FIX:
        _p["desc"] = DESC_FIX[_p["slug"]]
    if _p["slug"] in EXTRA_FAQ:
        _p["faq"] = list(_p.get("faq", [])) + EXTRA_FAQ[_p["slug"]]

# ---------- Hub sections: in-content links to every industry, region, market and comparison page ----------
def _links(group, exclude=()):
    return ", ".join(f'<a href="/{q["slug"]}/">{q["nav"]}</a>' for q in PAGES if q["group"] == group and q["slug"] not in exclude)

for _p in PAGES:
    if _p["slug"] == "b2b-lead-generation-agency":
        _p["sections"].insert(-1, ("B2B lead generation by industry and region", "<p><b>Industries:</b> " + _links("Industries") + ".</p><p><b>Regions:</b> " + _links("Regions") + ".</p><p><b>Compared with tools and in-house teams:</b> " + _links("Compare") + ".</p>"))
    elif _p["slug"] == "go-to-market-agency":
        _p["sections"].insert(-1, ("Go-to-market by market", "<p>Each market buys differently, so the plan, message and channels change: " + _links("Markets") + ". For lead generation by region: " + _links("Regions") + ". Learn more <a href=\"/about/\">about GTM Managers</a> or read <a href=\"/guides/how-to-choose-a-gtm-agency/\">how to choose a GTM agency</a>.</p>"))
    elif _p["slug"] == "guides/how-to-get-leads-for-your-business":
        _p["sections"].insert(-1, ("B2B leads in your industry", "<p>Buyers, signals and messages differ by industry: " + _links("Industries") + ".</p>"))
    elif _p["slug"] == "guides/how-to-choose-a-gtm-agency":
        _p["sections"].insert(-1, ("Agency or software?", "<p>Many teams compare a done-for-you agency with self-serve data and sending tools. See the side-by-side comparisons: " + _links("Compare") + ".</p>"))
    elif _p["slug"] in ('guides/go-to-market-strategy', 'guides/types-of-go-to-market-strategy', 'guides/gtm-metrics', 'guides/go-to-market-team', 'guides/go-to-market-vs-marketing-strategy', 'guides/go-to-market-plan-template', 'guides/ideal-customer-profile', 'gtm-manager'):
        _p["sections"].insert(-1, ("Part of the complete GTM guide", "<p>This page is one step in <a href=\"/go-to-market/\">go-to-market: the complete guide</a>, which walks through every part of GTM in order: market and buyer, motion, <a href=\"/guides/gtm-pricing-and-packaging/\">pricing</a>, strategy and plan, <a href=\"/guides/gtm-playbook/\">playbook</a>, team, <a href=\"/guides/go-to-market-launch-checklist/\">launch</a> and metrics.</p>"))
    elif _p["slug"] == "guides/what-is-gtm":
        _p["sections"].insert(-1, ("More GTM definitions", "<p>For plain definitions of more than 30 go-to-market, outbound and AI-search terms, see the <a href=\"/glossary/\">GTM glossary</a>. For the whole topic in order, read <a href=\"/go-to-market/\">go-to-market: the complete guide</a>.</p>"))

# ---------- Round 16 (2026-12-09): keyword-first H1s/answers + site-wide contextual internal links ----------
S = '<span class="serif">'
H1_FIX = {
    "go-to-market-agency": f'GTM agency: go-to-market that delivers {S}booked calls.</span>',
    "gtm-as-a-service": f'GTM as a service: go-to-market, {S}fully run for you.</span>',
    "b2b-lead-generation-agency": f'B2B lead generation agency that ends in a {S}calendar invite.</span>',
    "cold-email-agency": f'Cold email agency: email that lands and {S}books calls.</span>',
    "linkedin-outreach-agency": f'LinkedIn outreach agency: talk to the people {S}who sign.</span>',
    "appointment-setting-agency": f'B2B appointment setting agency: meetings booked into {S}your calendar.</span>',
    "outsourced-sdr": f'Outsourced SDR services: an SDR team {S}without the hiring.</span>',
    "account-based-outreach": f'Account-based outreach: every target account, {S}one by one.</span>',
    "enterprise-lead-generation": f'Enterprise lead generation in every region {S}you sell to.</span>',
    "hire-a-gtm-manager": f'Hire a GTM manager: senior go-to-market, {S}without the hire.</span>',
    "us-market-entry": f'US market entry: win buyers with speed {S}and proof.</span>',
    "uk-market-entry": f'UK market entry: win buyers with {S}credibility.</span>',
    "japan-market-entry": f'Japan market entry: trust comes {S}before the meeting.</span>',
    "middle-east-market-entry": f'Middle East market entry: relationships {S}close deals.</span>',
    "europe-market-entry": f'Europe market entry: many markets, {S}planned one by one.</span>',
    "germany-market-entry": f'Germany market entry: in DACH, detail wins {S}the meeting.</span>',
    "france-market-entry": f'France market entry: speak French and {S}make the case.</span>',
    "netherlands-market-entry": f'Netherlands market entry: Dutch buyers are direct. {S}So are we.</span>',
    "nordics-market-entry": f'Nordics market entry: plain beats {S}polished.</span>',
    "b2b-lead-generation-uk": f'B2B lead generation agency UK: measured in {S}booked calls.</span>',
    "b2b-lead-generation-usa": f'B2B lead generation agency USA: pipeline built on {S}speed and proof.</span>',
    "b2b-lead-generation-europe": f'B2B lead generation agency in Europe, {S}country by country.</span>',
    "b2b-lead-generation-netherlands": f'B2B lead generation agency Netherlands: pipeline {S}at home and abroad.</span>',
    "lead-generation-for-saas": f'SaaS lead generation agency: more demos with {S}the buyers who sign.</span>',
    "lead-generation-for-ai-companies": f'Lead generation for AI companies: your product deserves {S}an audience.</span>',
    "lead-generation-for-manufacturers": f'Lead generation for manufacturers: buyers and distributors {S}abroad.</span>',
    "lead-generation-for-it-services": f'Lead generation for IT services: clients without {S}more referrals.</span>',
    "lead-generation-for-startups": f'Lead generation for startups: beyond {S}founder-led sales.</span>',
    "lead-generation-for-fintech": f'Fintech lead generation: credible outreach {S}to finance buyers.</span>',
    "lead-generation-for-cybersecurity": f'Cybersecurity lead generation: get past {S}the CISO\'s inbox.</span>',
    "lead-generation-for-logistics": f'Logistics lead generation: reach the people who {S}move the freight.</span>',
    "lead-generation-for-hr-tech": f'HR tech lead generation: demos with the people who {S}run people.</span>',
    "lead-generation-for-consulting-firms": f'Lead generation for consulting firms: {S}beyond referrals.</span>',
    "vs/apollo": f'Apollo alternative: GTM Managers vs Apollo.io, {S}a team, not a tool.</span>',
    "vs/smartlead": f'Smartlead alternative: GTM Managers vs Smartlead, {S}a team, not a tool.</span>',
    "vs/instantly": f'Instantly alternative: GTM Managers vs Instantly, {S}a team, not a tool.</span>',
    "vs/lemlist": f'lemlist alternative: GTM Managers vs lemlist, {S}a team, not a tool.</span>',
    "vs/clay": f'Clay alternative: GTM Managers vs Clay, {S}a team, not a tool.</span>',
    "vs/cognism": f'Cognism alternative: GTM Managers vs Cognism, {S}a team, not a tool.</span>',
    "vs/in-house-sdr-team": f'Outsourced SDR vs an in-house {S}SDR team.</span>',
    "guides/how-to-get-recommended-by-chatgpt": f'How to get recommended by ChatGPT and other {S}AI assistants.</span>',
    "guides/cold-email-copywriting": f'Cold email copywriting: how to write emails that {S}get replies.</span>',
    "guides/lead-generation-agency-pricing": f'Lead generation agency cost: how agencies {S}charge.</span>',
    "guides/fractional-vs-full-time-gtm-manager": f'Fractional GTM manager or {S}full-time hire?</span>',
    "guides/go-to-market-plan-template": f'Go-to-market plan template: {S}one page.</span>',
    "ai-search-optimization": f'AI search optimization (GEO and AEO): be the answer when buyers {S}ask AI.</span>',
    "free-tools/cold-email-domain-checker": f'Cold email domain checker: is your domain {S}ready to send?</span>',
    "glossary": f'GTM glossary: go-to-market terms, {S}defined plainly.</span>',
}
# Put the exact search phrase into the opening sentence of the direct answer (what AI answers and snippets quote)
ANSWER_FIX = {
    "go-to-market-agency": ("done-for-you go-to-market agency", "done-for-you GTM agency (go-to-market agency)"),
    "b2b-lead-generation-agency": ("done-for-you B2B lead generation and appointment-setting agency", "done-for-you B2B lead generation agency and appointment-setting agency"),
    "cold-email-agency": ("GTM Managers runs cold email as a done-for-you service.", "GTM Managers is a cold email agency: we run B2B cold email as a done-for-you service."),
    "linkedin-outreach-agency": ("GTM Managers runs LinkedIn outreach for B2B companies.", "GTM Managers is a LinkedIn outreach agency for B2B companies."),
    "us-market-entry": ("helps B2B companies enter the United States", "handles US market entry for B2B companies entering the United States"),
    "uk-market-entry": ("helps B2B companies enter the United Kingdom", "handles UK market entry for B2B companies entering the United Kingdom"),
    "japan-market-entry": ("helps B2B companies enter Japan", "handles Japan market entry for B2B companies"),
    "middle-east-market-entry": ("helps B2B companies enter the Middle East", "handles Middle East market entry for B2B companies"),
    "europe-market-entry": ("helps B2B companies enter Europe", "handles Europe market entry for B2B companies, entering Europe"),
    "germany-market-entry": ("helps B2B companies enter Germany", "handles Germany market entry for B2B companies entering Germany"),
    "france-market-entry": ("helps B2B companies enter France", "handles France market entry for B2B companies"),
    "netherlands-market-entry": ("helps B2B companies enter the Netherlands", "handles Netherlands market entry for B2B companies entering the Netherlands"),
    "nordics-market-entry": ("helps B2B companies enter Sweden", "handles Nordics market entry for B2B companies entering Sweden"),
    "lead-generation-for-saas": ("GTM Managers runs outbound lead generation for B2B SaaS companies.", "GTM Managers is a SaaS lead generation agency: we run outbound lead generation for B2B SaaS companies."),
    "lead-generation-for-ai-companies": ("GTM Managers helps AI companies turn", "GTM Managers runs lead generation for AI companies, helping them turn"),
    "lead-generation-for-manufacturers": ("GTM Managers helps manufacturers and exporters find", "GTM Managers runs lead generation for manufacturers and exporters: we find"),
    "lead-generation-for-startups": ("GTM Managers helps B2B startups turn", "GTM Managers runs lead generation for startups, helping B2B startups turn"),
    "lead-generation-for-fintech": ("GTM Managers runs B2B lead generation for fintech companies.", "GTM Managers runs fintech lead generation for B2B fintech companies."),
    "lead-generation-for-cybersecurity": ("GTM Managers runs lead generation for cybersecurity vendors", "GTM Managers runs cybersecurity lead generation for security vendors"),
    "lead-generation-for-logistics": ("GTM Managers runs B2B lead generation for logistics providers", "GTM Managers runs logistics lead generation for logistics providers"),
    "lead-generation-for-hr-tech": ("GTM Managers runs lead generation for HR software", "GTM Managers runs HR tech lead generation for HR software"),
    "lead-generation-for-consulting-firms": ("GTM Managers runs client acquisition for consulting and advisory firms.", "GTM Managers runs lead generation for consulting firms: client acquisition for consulting and advisory firms."),
    "hire-a-gtm-manager": ("GTM Managers gives you a named senior go-to-market manager", "To hire a GTM manager without a full-time hire, GTM Managers gives you a named senior go-to-market manager"),
    "enterprise-lead-generation": ("GTM Managers runs account-based lead generation for enterprises", "GTM Managers runs enterprise lead generation, account-based, for enterprises"),
    "b2b-lead-generation-europe": ("GTM Managers runs GDPR-compliant B2B lead generation across Europe.", "GTM Managers is a B2B lead generation agency for Europe, running GDPR-compliant outreach country by country."),
    "b2b-lead-generation-netherlands": ("GTM Managers runs B2B lead generation and go-to-market for Dutch companies.", "GTM Managers is a B2B lead generation agency in the Netherlands, running lead generation and go-to-market for Dutch companies."),
}
GROUP_FILL = {  # extra "Keep reading" cards so every page offers a next step in each direction
    "Services": ["go-to-market", "guides/how-to-choose-a-gtm-agency", "free-tools/outbound-pipeline-calculator"],
    "Free tools": ["free-tools/gtm-plan-generator", "free-tools/cold-email-domain-checker", "free-tools/outbound-pipeline-calculator", "go-to-market"],
    "Regions": ["b2b-lead-generation-agency", "guides/gdpr-cold-email", "europe-market-entry"],
    "Industries": ["b2b-lead-generation-agency", "guides/ideal-customer-profile", "free-tools/outbound-pipeline-calculator"],
    "Markets": ["b2b-lead-generation-europe", "b2b-lead-generation-usa", "guides/gdpr-cold-email"],
    "Compare": ["vs/in-house-sdr-team", "guides/how-to-choose-a-gtm-agency", "guides/lead-generation-agency-pricing"],
    "Guides": ["go-to-market", "free-tools/gtm-plan-generator", "glossary"],
    "Company": ["go-to-market-agency", "go-to-market", "glossary"],
}
# Contextual links: first plain-text mention on each page links to the page that owns the term.
# Priority order; at most AUTO_MAX per page; never self-links, never a target the page already links to.
AUTO_LINKS = [
    (r"go-to-market strateg(?:y|ies)", "guides/go-to-market-strategy"),
    (r"ideal customer profile|\bICP\b", "guides/ideal-customer-profile"),
    (r"buying signals?", "guides/buying-signals"),
    (r"deliverability", "guides/cold-email-deliverability"),
    (r"warm-?up|warmed", "guides/email-warmup"),
    (r"\bGDPR\b", "guides/gdpr-cold-email"),
    (r"\bSPF\b|\bDKIM\b|\bDMARC\b", "free-tools/cold-email-domain-checker"),
    (r"go-to-market plan", "guides/go-to-market-plan-template"),
    (r"GTM motions?|sales-led|product-led", "guides/types-of-go-to-market-strategy"),
    (r"pricing and packaging", "guides/gtm-pricing-and-packaging"),
    (r"GTM metrics|pipeline coverage|reply rates?", "guides/gtm-metrics"),
    (r"go-to-market team|GTM team", "guides/go-to-market-team"),
    (r"GTM engineers?", "guides/what-is-a-gtm-engineer"),
    (r"outsourced SDRs?|SDR-as-a-service", "outsourced-sdr"),
    (r"\bSDRs?\b|\bBDRs?\b", "guides/sdr-vs-bdr"),
    (r"appointment setting", "appointment-setting-agency"),
    (r"account-based", "account-based-outreach"),
    (r"LinkedIn outreach", "linkedin-outreach-agency"),
    (r"cold email templates?", "guides/b2b-cold-email-templates"),
    (r"cold emails?", "cold-email-agency"),
    (r"outbound lead generation", "guides/what-is-outbound-lead-generation"),
    (r"lead generation agenc(?:y|ies)", "b2b-lead-generation-agency"),
    (r"fractional", "guides/fractional-vs-full-time-gtm-manager"),
    (r"AI search|AI assistants|generative engine optimization", "ai-search-optimization"),
    (r"warm introductions?|network-led", "network-led-outreach"),
    (r"\bgo-to-market\b", "go-to-market"),
    (r"\bthe UK\b|United Kingdom", "uk-market-entry"),
    (r"\bthe US\b|United States", "us-market-entry"),
    (r"\bGermany\b|\bDACH\b", "germany-market-entry"),
    (r"\bJapan\b", "japan-market-entry"),
    (r"Middle East|\bUAE\b|Saudi Arabia", "middle-east-market-entry"),
    (r"\bFrance\b", "france-market-entry"),
    (r"\bNordics\b", "nordics-market-entry"),
]
AUTO_MAX = 8
for _p in PAGES:
    s = _p["slug"]
    if s in H1_FIX:
        _p["h1"] = H1_FIX[s]
    if s in ANSWER_FIX:
        old, new = ANSWER_FIX[s]
        assert old in _p["answer"], s
        _p["answer"] = _p["answer"].replace(old, new, 1)
R16_CHANGED = set(H1_FIX) | set(ANSWER_FIX)

# ---------- Round 17 (2026-12-09): /testimonials/ page (not linked from the homepage) ----------
# Add ONLY real client quotes, word for word, with the client's written permission (keep their approval email).
# While this list is empty the page is built as noindex and kept out of the sitemap, llms files, footer and hubs,
# so it works as a private feedback-collection link you can send to clients. Add the first quote and rebuild:
# the page then becomes indexable and is listed everywhere automatically.
TESTIMONIALS = [
    # dict(quote="Exact words the client approved.", name="Jane Smith", role="VP Sales", company="Acme GmbH",
    #      result="Optional: result in the client's own words, e.g. '14 qualified meetings in the first 60 days'",
    #      service="Cold email agency", date="2026-12-09"),
]

def _testimonial_cards():
    out = []
    for t in TESTIMONIALS:
        res = f'<p class="t-result"><b>Result:</b> {html.escape(t["result"])}</p>' if t.get("result") else ""
        svc = f' &middot; {html.escape(t["service"])}' if t.get("service") else ""
        out.append(f'<figure class="testimonial"><blockquote><p>&ldquo;{html.escape(t["quote"])}&rdquo;</p></blockquote>{res}'
                   f'<figcaption><b>{html.escape(t["name"])}</b>, {html.escape(t["role"])}, {html.escape(t["company"])}{svc}</figcaption></figure>')
    return '<div class="testimonials">' + "".join(out) + "</div>"

TESTIMONIAL_FORM = """<form class="form" id="testimonial-form" aria-label="Share your feedback" novalidate>
   <div class="two">
    <label for="t-name">Your name<input id="t-name" name="name" type="text" autocomplete="name" required maxlength="120"></label>
    <label for="t-email">Work email<input id="t-email" name="email" type="email" autocomplete="email" required maxlength="200"></label>
   </div>
   <div class="two">
    <label for="t-role">Your role<input id="t-role" name="role" type="text" autocomplete="organization-title" maxlength="120" placeholder="e.g. Head of Sales"></label>
    <label for="t-co">Company<input id="t-co" name="company" type="text" autocomplete="organization" required maxlength="160"></label>
   </div>
   <label for="t-quote">Your feedback, in your own words<textarea id="t-quote" name="quote" required maxlength="1500" placeholder="What was it like working with us, and what changed?"></textarea></label>
   <label for="t-result">A result you are happy to share (optional)<input id="t-result" name="result" type="text" maxlength="200" placeholder="e.g. qualified meetings booked, new market opened"></label>
   <label class="consent"><input type="checkbox" name="consent" value="yes"> GTM Managers may publish this feedback with my name, role and company. We will email you the final wording before it goes live.</label>
   <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
   <button class="btn" type="submit">Send feedback &rarr;</button>
   <p class="form-status" role="status" aria-live="polite" hidden></p>
  </form>"""

_T_SECTIONS = []
if TESTIMONIALS:
    _T_SECTIONS.append(("What clients say", _testimonial_cards()))
_T_SECTIONS += [
    ("How we publish testimonials", ul([
        "<b>Real clients only.</b> Every testimonial comes from a company we have worked with.",
        "<b>Word for word.</b> We publish the client's own words; we only fix typing errors, and the client approves the final wording.",
        "<b>Named, with permission.</b> Each quote shows the person's name, role and company, published only with their written permission.",
        "<b>Results as the client states them.</b> Any number is the client's own figure, not an estimate or a benchmark.",
        "<b>No paid or incentivised reviews.</b> We do not offer discounts or gifts in exchange for feedback.",
    ])),
    ("Clients: share your feedback", "<p>Worked with GTM Managers? Tell us how it went. Good or bad, the team reads every message. Tick the box only if you are happy for us to publish it; we will email you the exact wording first.</p>"
     '<div class="cta feedback">' + TESTIMONIAL_FORM + "</div>"),
]
page(
    slug="testimonials", group="Company", nav="Client testimonials", published="2026-12-09",
    title="GTM Managers Reviews and Client Testimonials",
    desc="What clients say about GTM Managers, the go-to-market and B2B lead generation agency: named testimonials, published word for word with permission.",
    keywords="GTM Managers reviews, GTM Managers testimonials, gtmmanagers.com reviews, GTM agency reviews, lead generation agency testimonials",
    eyebrow="Testimonials",
    h1=f'GTM Managers reviews: {S}what clients say.</span>',
    answer="This page publishes testimonials from GTM Managers clients, word for word, with each person's name, role and company, and only with their written permission. Results are stated in the client's own words. Clients can also share feedback with the form on this page.",
    sections=_T_SECTIONS,
    faq=[
        ("Are these testimonials real?", "Yes. We publish only feedback from real clients, word for word, with their name, role and company, and only after they approve the final wording in writing."),
        ("Do you pay for reviews?", "No. We do not offer discounts, gifts or payment in exchange for testimonials or reviews."),
        ("Can I talk to a client before hiring GTM Managers?", "Yes. Ask on your first call and, where a client has agreed, we will introduce you so you can ask them directly."),
    ],
    related=["about", "go-to-market-agency", "b2b-lead-generation-agency", "guides/how-to-choose-a-gtm-agency"],
)
TESTIMONIALS_PAGE = PAGES[-1]
if not TESTIMONIALS:
    PAGES.remove(TESTIMONIALS_PAGE)  # built separately as noindex until the first real quote is added

# Pages whose content changed in the latest round (dateModified / sitemap lastmod)
CHANGED = {"guides/go-to-market-strategy", "guides/what-is-gtm", "resources", "glossary", "gtm-manager", "guides/how-to-get-more-b2b-leads", "b2b-lead-generation-agency", "guides/how-to-get-recommended-by-chatgpt", "go-to-market-agency", "guides/how-to-choose-a-gtm-agency", "guides/how-to-get-leads-for-your-business"} | set(TITLE_FIX) | set(DESC_FIX) | set(EXTRA_FAQ) | set(('guides/go-to-market-strategy', 'guides/types-of-go-to-market-strategy', 'guides/gtm-metrics', 'guides/go-to-market-team', 'guides/go-to-market-vs-marketing-strategy', 'guides/go-to-market-plan-template', 'guides/ideal-customer-profile', 'gtm-manager'))

def build():
    CHANGED.update(p["slug"] for p in PAGES)
    for p in PAGES:
        if p["slug"] in CHANGED:
            p["modified"] = TODAY
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in PAGES:
        d = os.path.join(root, *p["slug"].split("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render(p))
    # sitemap
    urls = [(SITE + "/", "1.0", "weekly", TODAY)] + [(url(p), "0.9" if p["group"] in ("Services", "Compare", "Industries") or p["slug"] == "gtm-manager" else "0.8", "monthly", modified(p)) for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{lm}</lastmod>\n    <changefreq>{c}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n" for u, pr, c, lm in urls) + "</urlset>\n"
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    # llms.txt
    base = open(os.path.join(root, "tools", "llms_base.txt"), encoding="utf-8").read().rstrip() + "\n"
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g]
        base += f"\n## {g}\n" + "".join(f"- [{p['nav']}]({url(p)}): {strip_tags(p['desc'])}\n" for p in items)
    base += "\n## Optional\n- [Full detail for LLMs](" + SITE + "/llms-full.txt)\n"
    open(os.path.join(root, "llms.txt"), "w", encoding="utf-8", newline="\n").write(base)
    # llms-full.txt: hand-written base plus every page's direct answer and FAQs
    full = open(os.path.join(root, "tools", "llms_full_base.txt"), encoding="utf-8").read().rstrip() + "\n\n# Page summaries\n"
    for g in GROUP_ORDER:
        items = [p for p in PAGES if p["group"] == g and not p.get("hub")]
        if not items:
            continue
        full += f"\n## {g}\n"
        for p in items:
            full += f"\n### {p['nav']}\nURL: {url(p)}\n{strip_tags(p['answer'])}\n"
            for q, a in p.get("faq", []):
                full += f"Q: {strip_tags(q)}\nA: {strip_tags(a)}\n"
    open(os.path.join(root, "llms-full.txt"), "w", encoding="utf-8", newline="\n").write(full)
    # RSS feed of guides (newest first) for feed readers and AI crawlers
    from email.utils import format_datetime
    def rfc(d):
        return format_datetime(datetime.datetime.fromisoformat(d + "T09:00:00+00:00"))
    guides = sorted([p for p in PAGES if p["group"] == "Guides" and not p.get("hub")], key=lambda p: p.get("published", PREV), reverse=True)
    items = "".join(
        "  <item>\n"
        f"    <title>{html.escape(strip_tags(p['title']))}</title>\n"
        f"    <link>{url(p)}</link>\n    <guid>{url(p)}</guid>\n"
        f"    <pubDate>{rfc(p.get('published', PREV))}</pubDate>\n"
        f"    <description>{html.escape(strip_tags(p['answer']))}</description>\n"
        "  </item>\n" for p in guides)
    feed = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
            f'  <title>GTM Managers guides</title>\n  <link>{SITE}/resources/</link>\n'
            f'  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>\n'
            '  <description>Plain-language guides on B2B go-to-market, outbound lead generation and AI search.</description>\n'
            f'  <language>en</language>\n  <lastBuildDate>{rfc(TODAY)}</lastBuildDate>\n'
            + items + '</channel>\n</rss>\n')
    open(os.path.join(root, "feed.xml"), "w", encoding="utf-8", newline="\n").write(feed)
    # Testimonials page: noindex and unlisted until TESTIMONIALS has at least one real quote
    if not TESTIMONIALS:
        d = os.path.join(root, "testimonials"); os.makedirs(d, exist_ok=True)
        tp = render(TESTIMONIALS_PAGE).replace('<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">', '<meta name="robots" content="noindex, follow">')
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(tp)
    # Custom 404 that routes lost visitors and crawlers to the hub (noindex, no canonical/schema)
    nf = dict(slug="404", group="Company", nav="Page not found", title="Page Not Found | GTM Managers",
              desc="This page does not exist. Browse GTM Managers resources on go-to-market, outbound lead generation and AI search.",
              keywords="", eyebrow="404", h1='This page <span class="serif">moved or never existed.</span>',
              answer="The page you were looking for is not here. Start from the resources hub, which lists every GTM Managers guide, service, market and comparison page, or book a 30-minute GTM call.",
              sections=[], faq=[], hub=True)
    page404 = render(nf).replace('<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">', '<meta name="robots" content="noindex, follow">')
    page404 = re.sub(r'<link rel="canonical"[^>]*>\n', "", page404)
    page404 = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", page404, flags=re.S)
    open(os.path.join(root, "404.html"), "w", encoding="utf-8", newline="\n").write(page404)
    print(f"built {len(PAGES)} pages, sitemap.xml ({len(urls)} urls), llms.txt")

if __name__ == "__main__":
    build()

# Custom and Sector Metadata for Nasdaq 100 Companies
# Used to populate qualitative report sections (Segments, Regions, Risks, Timeline, Bottom Line)

CUSTOM_METADATA = {
    "AAPL": {
        "name": "Apple Inc.",
        "summary": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide. The company is renowned for its premium hardware ecosystem and high-margin software services.",
        "segments": [
            {"name": "iPhone", "percentage": 52, "margin": 36},
            {"name": "Services (App Store, Music, Cloud, Pay)", "percentage": 22, "margin": 72},
            {"name": "Wearables, Home & Accessories", "percentage": 10, "margin": 35},
            {"name": "Mac", "percentage": 8, "margin": 34},
            {"name": "iPad", "percentage": 8, "margin": 32}
        ],
        "regions": [
            {"name": "Americas", "percentage": 42, "trend": "Stable"},
            {"name": "Europe", "percentage": 25, "trend": "Stable"},
            {"name": "Greater China", "percentage": 19, "trend": "Declining"},
            {"name": "Japan & Rest of Asia", "percentage": 14, "trend": "High Growth"}
        ],
        "risks": [
            "Intense competition in global consumer electronics and smartphone markets.",
            "Regulatory scrutiny of App Store fee structure and antitrust lawsuits in EU/US.",
            "Dependence on third-party manufacturing partners and complex Asian supply chains.",
            "Geopolitical tensions and trade barriers affecting sales in the Chinese market.",
            "Execution and user adoption risks for new product categories like Vision Pro.",
            "Potential disruption in on-device AI integration and hardware upgrade cycles."
        ],
        "timeline": [
            {"year": 2001, "event": "iPod launched; iTunes and Mac OS X released — Apple enters digital music."},
            {"year": 2002, "event": "iMac G4 (lamp design) launched; Final Cut Pro expands pro tools lineup."},
            {"year": 2003, "event": "iTunes Store opens (99 cents per song) — digital media distribution begins."},
            {"year": 2004, "event": "iPod mini launches — Apple enters mass-market music player segment."},
            {"year": 2005, "event": "iPod nano and iPod shuffle debut; iTunes video store launches."},
            {"year": 2006, "event": "Full transition to Intel processors completed across Mac lineup."},
            {"year": 2007, "event": "iPhone (1st gen) launched — redefines the global smartphone industry. Apple TV debuts."},
            {"year": 2008, "event": "iPhone 3G and App Store launched; MacBook Air introduced as thinnest laptop."},
            {"year": 2009, "event": "iPhone 3GS with faster processor and video recording capabilities."},
            {"year": 2010, "event": "iPad (1st gen) launched — establishes the consumer tablet market. iPhone 4 debuts."},
            {"year": 2011, "event": "iCloud launched; Siri voice assistant introduced; Steve Jobs passes away."},
            {"year": 2012, "event": "iPhone 5 (taller screen, Lightning port); Retina MacBook Pro; iPad mini debuts."},
            {"year": 2013, "event": "iPhone 5S with Touch ID fingerprint sensor; 64-bit A7 chip; Mac Pro redesign."},
            {"year": 2014, "event": "iPhone 6 / 6 Plus (larger screens); Apple Pay launched; Swift programming language."},
            {"year": 2015, "event": "Apple Watch (1st gen); iPhone 6S with 3D Touch; iPad Pro; Apple Music service."},
            {"year": 2016, "event": "AirPods (1st gen); iPhone 7 removes headphone jack; MacBook Pro with Touch Bar."},
            {"year": 2017, "event": "iPhone X — Face ID, OLED screen, bezel-less design; HomePod smart speaker."},
            {"year": 2018, "event": "iPhone XS / XR; Apple Watch Series 4 with ECG; iPad Pro with Face ID."},
            {"year": 2019, "event": "iPhone 11 triple camera; Apple TV+; Apple Card credit card; AirPods Pro."},
            {"year": 2020, "event": "M1 chip (Apple Silicon) — transformational performance in Macs; iPhone 12 with 5G."},
            {"year": 2021, "event": "AirPods 3; iPhone 13 with ProMotion; M1 iPad Pro; MacBook Pro 14/16 inch."},
            {"year": 2022, "event": "iPhone 14 with Dynamic Island (Pro models); M2 chip; Apple Watch Ultra."},
            {"year": 2023, "event": "Apple Vision Pro announced; iPhone 15 USB-C; M3 chips; Apple Intelligence teased."},
            {"year": 2024, "event": "Apple Vision Pro goes on sale; iPhone 16 lineup; M4 chip; Apple Intelligence rolls out."},
            {"year": 2025, "event": "iPhone 17 / iPhone Air (ultra-thin); iOS 26 / macOS Tahoe; AirPods Pro 3; Watch Ultra 3."},
            {"year": 2026, "event": "Full Apple Intelligence rollout globally; deeper AI integration across all device lines."}
        ],
        "bottom_line": "Apple maintains an elite market position backed by a highly loyal customer base and a high-margin Services engine. However, regulatory pressures in western markets and competitive friction in China are key headwinds."
    },
    "MSFT": {
        "name": "Microsoft Corporation",
        "summary": "Microsoft Corporation develops, licenses, and supports software, services, devices, and enterprise cloud solutions worldwide. The company leads the industry in enterprise SaaS and cloud infrastructure via Azure, enhanced by its partnership with OpenAI.",
        "segments": [
            {"name": "Intelligent Cloud (Azure, Enterprise Services)", "percentage": 43, "margin": 70},
            {"name": "Productivity & Business Processes (Office, LinkedIn)", "percentage": 32, "margin": 78},
            {"name": "More Personal Computing (Windows, Xbox, Devices)", "percentage": 25, "margin": 50}
        ],
        "regions": [
            {"name": "United States", "percentage": 51, "trend": "High Growth"},
            {"name": "International Markets", "percentage": 49, "trend": "Stable"}
        ],
        "risks": [
            "Fierce competition in the cloud space from Amazon Web Services and Google Cloud.",
            "Escalating capital expenditures required to build out AI data center infrastructure.",
            "Antitrust investigations regarding cloud product bundling and developer acquisitions.",
            "Cybersecurity vulnerabilities and sophisticated state-sponsored hacks on cloud databases.",
            "Transition risks from on-premise licensing to cloud-native subscription models."
        ],
        "timeline": [
            {"year": 2001, "event": "Windows XP released; Xbox console launched — enters gaming market."},
            {"year": 2003, "event": "Microsoft Office System 2003 with improved collaboration and XML support."},
            {"year": 2005, "event": "Xbox 360 launched; SQL Server 2005 and Visual Studio 2005 released."},
            {"year": 2007, "event": "Windows Vista and Office 2007 (Ribbon UI); first Zune media player."},
            {"year": 2008, "event": "Announced Windows Azure — lays the groundwork for its cloud division."},
            {"year": 2010, "event": "Windows Phone 7 launched; Kinect motion controller for Xbox 360."},
            {"year": 2011, "event": "Acquired Skype for $8.5 billion to integrate voice and video services."},
            {"year": 2012, "event": "Windows 8 released; Surface tablets debut; Office 365 subscription launches."},
            {"year": 2013, "event": "Xbox One launched; Satya Nadella becomes CEO; cloud-first strategy adopted."},
            {"year": 2014, "event": "Satya Nadella becomes CEO; Office for iPad launched; Minecraft acquired."},
            {"year": 2015, "event": "Windows 10 released as free upgrade; Edge browser; HoloLens announced."},
            {"year": 2016, "event": "Acquired LinkedIn for $26.2 billion; Azure grows to 20+ regions worldwide."},
            {"year": 2017, "event": "Azure becomes #2 cloud globally; Teams collaboration platform launched."},
            {"year": 2018, "event": "Acquired GitHub for $7.5 billion; Azure Kubernetes Service (AKS) launched."},
            {"year": 2019, "event": "$1 billion investment in OpenAI; Azure Arc for hybrid cloud management."},
            {"year": 2020, "event": "Teams reaches 115M daily users during COVID-19; Azure Synapse Analytics."},
            {"year": 2021, "event": "Acquired Nuance Communications for $19.7B; Windows 11 released."},
            {"year": 2022, "event": "Announced $69B acquisition of Activision Blizzard; Copilot AI previewed."},
            {"year": 2023, "event": "Completed Activision acquisition; Microsoft 365 Copilot launched globally."},
            {"year": 2024, "event": "Copilot integrated across all Microsoft 365 apps; Azure AI grows 60% YoY."},
            {"year": 2025, "event": "Azure AI becomes leading enterprise AI platform; Teams Premium adds AI agents."},
            {"year": 2026, "event": "Azure AI services scaled to be the primary engine of global enterprise AI."}
        ],
        "bottom_line": "Microsoft's cloud business and enterprise software dominance provide exceptional cash generation. Continued heavy spending on AI chips and data centers remains a critical margin check for investors."
    },
    "NVDA": {
        "name": "NVIDIA Corporation",
        "summary": "NVIDIA Corporation is the pioneer of GPU-accelerated computing. The company specializes in building state-of-the-art AI chips, software stacks (CUDA), and networking gear that power modern hyperscale datacenters and generative AI training.",
        "segments": [
            {"name": "Compute & Networking (Data Center GPU, AI Software)", "percentage": 87, "margin": 78},
            {"name": "Graphics (Gaming GPUs, Professional Visualization)", "percentage": 11, "margin": 62},
            {"name": "Automotive & OEM Embedded Systems", "percentage": 2, "margin": 55}
        ],
        "regions": [
            {"name": "United States", "percentage": 44, "trend": "High Growth"},
            {"name": "Taiwan & China (HK included)", "percentage": 22, "trend": "Declining"},
            {"name": "Europe & Other Markets", "percentage": 34, "trend": "Stable"}
        ],
        "risks": [
            "Extreme customer concentration with a few large cloud providers (hyperscalers).",
            "Geopolitical restrictions on advanced chip exports to China and Russia.",
            "Single-source fabrication risk, relying almost exclusively on TSMC in Taiwan.",
            "Cyclical demand in tech hardware and risk of data center capacity overbuild.",
            "Competitors developing in-house custom silicon (TPUs, Trainium, custom GPUs)."
        ],
        "timeline": [
            {"year": 2001, "event": "Released the GeForce 3, introducing programmable pixel shaders for GPUs."},
            {"year": 2004, "event": "GeForce 6 series launches with PureVideo HD video decoding technology."},
            {"year": 2006, "event": "Unveiled CUDA architecture — opens GPUs to general-purpose computing."},
            {"year": 2008, "event": "Tesla GPU architecture and first GPGPU computing cards released."},
            {"year": 2010, "event": "Fermi architecture launched — first GPU with full cache hierarchy."},
            {"year": 2012, "event": "Kepler architecture; GPU hardware accelerated the AlexNet deep learning breakthrough."},
            {"year": 2014, "event": "Maxwell architecture; Tegra K1 mobile chip brings desktop-class GPU to tablets."},
            {"year": 2016, "event": "Pascal architecture (GP100); first NVLink and HBM2 memory in Tesla P100."},
            {"year": 2017, "event": "Volta architecture; Tensor Cores introduced specifically for AI training workloads."},
            {"year": 2018, "event": "Turing architecture; RTX 20 series — first real-time ray tracing consumer GPUs."},
            {"year": 2020, "event": "Acquired Mellanox Technologies for $6.9B; Ampere architecture (A100 for AI)."},
            {"year": 2021, "event": "ARM acquisition blocked by regulators; Grace CPU announced for data centers."},
            {"year": 2022, "event": "Hopper architecture (H100); NVLink 4.0; NVIDIA DGX H100 for AI training."},
            {"year": 2023, "event": "Surpassed $1 trillion market cap; massive global demand for H100 GPUs."},
            {"year": 2024, "event": "Blackwell architecture launched; briefly became the most valuable public company."},
            {"year": 2025, "event": "Blackwell Ultra (B200) in full production; NVIDIA NIM microservices for AI."},
            {"year": 2026, "event": "Rubin architecture platform begins production shipments; GB300 NVL72 systems."}
        ],
        "bottom_line": "NVIDIA's dominance in AI acceleration is undisputed, translating to record-breaking revenue and margins. High customer concentration and geopolitical exposure are its principal near-term risks."
    },
    "AMZN": {
        "name": "Amazon.com, Inc.",
        "summary": "Amazon.com, Inc. is a multinational technology company focusing on e-commerce, cloud computing (AWS), online advertising, and digital streaming. It operates the largest digital marketplace in the world.",
        "segments": [
            {"name": "Online Stores & Marketplace Fees", "percentage": 50, "margin": 8},
            {"name": "Amazon Web Services (AWS)", "percentage": 16, "margin": 30},
            {"name": "Advertising Services", "percentage": 11, "margin": 45},
            {"name": "Subscription Services (Prime, etc.)", "percentage": 8, "margin": 15},
            {"name": "Physical Stores & Other Services", "percentage": 15, "margin": 5}
        ],
        "regions": [
            {"name": "North America", "percentage": 61, "trend": "Stable"},
            {"name": "International Markets", "percentage": 23, "trend": "Stable"},
            {"name": "AWS (Global)", "percentage": 16, "trend": "High Growth"}
        ],
        "risks": [
            "Increasing labor costs and supply chain constraints in logistics operations.",
            "Rising competition in cloud services from Microsoft Azure and Google Cloud.",
            "Regulatory and antitrust scrutiny over merchant marketplace policies in EU/US.",
            "Margin volatility in international retail operations.",
            "High capital expenditure demands for regional fulfillment and AI cloud buildouts."
        ],
        "timeline": [
            {"year": 2001, "event": "Achieved first-ever quarterly net profit following the dot-com bust."},
            {"year": 2002, "event": "Amazon Marketplace opens — third-party sellers list products on amazon.com."},
            {"year": 2005, "event": "Amazon Prime introduced with free two-day shipping for members."},
            {"year": 2006, "event": "Amazon Web Services (AWS) launched — pioneers modern utility cloud computing."},
            {"year": 2007, "event": "Amazon Kindle e-reader launches; AWS EC2 exits beta."},
            {"year": 2009, "event": "Acquired Zappos for ~$1.2 billion; AWS launches US-East data center."},
            {"year": 2010, "event": "Amazon Studios launched; AWS expands to Europe and Asia."},
            {"year": 2012, "event": "Acquired Kiva Systems (robots) for $775M; Kindle Fire tablet launched."},
            {"year": 2014, "event": "Amazon Echo and Alexa voice assistant launch — establishes smart speaker market."},
            {"year": 2015, "event": "AWS revenue disclosed separately — reveals massive cloud profitability."},
            {"year": 2016, "event": "Amazon Go cashierless store concept unveiled; Prime Air drone delivery tested."},
            {"year": 2017, "event": "Acquired Whole Foods Market for $13.7B — enters physical grocery retail."},
            {"year": 2018, "event": "AWS re:Invent features 60+ new services; Alexa has 50,000+ skills."},
            {"year": 2019, "event": "Acquired Eero (mesh Wi-Fi) and Ring (smart doorbells); one-day Prime shipping."},
            {"year": 2020, "event": "COVID-19 accelerates e-commerce and AWS growth; workforce doubles to 1.3M."},
            {"year": 2021, "event": "Andy Jassy succeeds Jeff Bezos as CEO; Amazon surpasses $470B in revenue."},
            {"year": 2022, "event": "Project Kuiper satellite internet announced; first layoffs in company history."},
            {"year": 2023, "event": "AWS Bedrock for generative AI launched; $4B investment in Anthropic AI."},
            {"year": 2024, "event": "AWS Trainium 2 chips for AI training; Amazon Nova foundation models released."},
            {"year": 2025, "event": "AWS dominates enterprise AI infrastructure; Alexa+ agentic AI assistant launched."},
            {"year": 2026, "event": "AWS completes AI infrastructure expansion with next-generation custom silicon."}
        ],
        "bottom_line": "Amazon benefits from the stable high-margin cash flow of AWS and Advertising, offsetting the low-margin retail logistics division. E-commerce margins remain sensitive to inflation and shipping costs."
    },
    "META": {
        "name": "Meta Platforms, Inc.",
        "summary": "Meta Platforms, Inc. builds technologies that help people connect, find communities, and grow businesses. It operates Facebook, Instagram, Messenger, WhatsApp, and the Reality Labs AR/VR division.",
        "segments": [
            {"name": "Family of Apps Advertising (Facebook, Instagram)", "percentage": 98, "margin": 48},
            {"name": "Reality Labs (AR/VR Hardware, Metaverse)", "percentage": 2, "margin": -120}
        ],
        "regions": [
            {"name": "United States & Canada", "percentage": 40, "trend": "Stable"},
            {"name": "Europe", "percentage": 24, "trend": "Stable"},
            {"name": "Asia-Pacific", "percentage": 20, "trend": "High Growth"},
            {"name": "Rest of World", "percentage": 16, "trend": "High Growth"}
        ],
        "risks": [
            "Dependence on third-party mobile operating systems (Apple iOS, Google Android) for ad tracking.",
            "Severe operating losses in the Reality Labs AR/VR division.",
            "Intense regulatory scrutiny and privacy fines under European GDPR and US FTC rules.",
            "Competition for user attention and ad budgets from platforms like TikTok.",
            "Substantial investment requirements for artificial intelligence infrastructure."
        ],
        "timeline": [
            {"year": 2004, "event": "Mark Zuckerberg founded TheFacebook at Harvard University."},
            {"year": 2012, "event": "Acquired Instagram for $1 billion and went public on the Nasdaq."},
            {"year": 2014, "event": "Acquired WhatsApp for $19 billion and Oculus VR for $2 billion."},
            {"year": 2021, "event": "Rebranded from Facebook to Meta Platforms, focusing on the metaverse."},
            {"year": 2023, "event": "Declared the 'Year of Efficiency', cutting costs and shifting focus to AI."},
            {"year": 2024, "event": "Initiated its first-ever quarterly dividend and surpassed $1T valuation."},
            {"year": 2026, "event": "Deployed Llama 4 models globally and monetiized messaging platforms."}
        ],
        "bottom_line": "Meta operates the world's most profitable advertising platform, yielding massive free cash flow. This allows it to fund aggressive bets on generative AI and the metaverse despite Reality Labs losses."
    },
    "GOOGL": {
        "name": "Alphabet Inc.",
        "summary": "Alphabet Inc. is a holding company that operates Google, the dominant search engine, along with YouTube, Google Cloud, and other technology ventures. It is a world leader in digital advertising and machine learning.",
        "segments": [
            {"name": "Google Services (Search, YouTube, Ads)", "percentage": 88, "margin": 38},
            {"name": "Google Cloud (Workspace, GCP Infrastructure)", "percentage": 11, "margin": 20},
            {"name": "Other Bets (Waymo, Verily, etc.)", "percentage": 1, "margin": -150}
        ],
        "regions": [
            {"name": "United States", "percentage": 47, "trend": "Stable"},
            {"name": "EMEA (Europe, Middle East, Africa)", "percentage": 29, "trend": "Stable"},
            {"name": "APAC (Asia-Pacific)", "percentage": 16, "trend": "High Growth"},
            {"name": "Other Americas", "percentage": 8, "trend": "Stable"}
        ],
        "risks": [
            "Antitrust lawsuits from the US DOJ and European Commission targeting search and ad-tech monopoly.",
            "Disruption of core search business by AI-driven conversational search engines.",
            "Revenue concentration in cyclical digital advertising markets.",
            "High capital spending for AI TPU chips and global data center cooling.",
            "Monetization risks associated with transitioning Google Search layout to Gemini AI Overviews."
        ],
        "timeline": [
            {"year": 1998, "event": "Google founded by Larry Page and Sergey Brin at Stanford University."},
            {"year": 2000, "event": "AdWords (now Google Ads) launched — establishes Google's core revenue model."},
            {"year": 2004, "event": "Launched IPO on Nasdaq; Google Maps and Gmail introduced."},
            {"year": 2005, "event": "Acquired Android Inc., which became the world's most-used mobile OS."},
            {"year": 2006, "event": "Acquired YouTube for $1.65 billion, dominating online video sharing."},
            {"year": 2008, "event": "Launched Google Chrome browser and Android 1.0 for smartphones."},
            {"year": 2010, "event": "Launched Google TV; Nexus One marks Google's entry into hardware."},
            {"year": 2011, "event": "Google+ social network launched; Larry Page returns as CEO."},
            {"year": 2012, "event": "Acquired Motorola Mobility for $12.5B; Project Glass (Google Glass) announced."},
            {"year": 2014, "event": "Acquired DeepMind for ~$500M; Google Nest (smart home); Sundar Pichai gains prominence."},
            {"year": 2015, "event": "Restructured under holding company Alphabet Inc. to separate 'Other Bets'."},
            {"year": 2016, "event": "Google Home smart speaker launched; Google Assistant debuts."},
            {"year": 2018, "event": "Google Cloud revenues disclosed; Waymo becomes a standalone Alphabet company."},
            {"year": 2020, "event": "Google Meet surges during COVID-19; antitrust lawsuits filed by US DOJ."},
            {"year": 2021, "event": "YouTube Shorts launched globally to compete with TikTok short-form video."},
            {"year": 2023, "event": "Merged Google Brain and DeepMind into Google DeepMind; launched Bard/Gemini AI."},
            {"year": 2024, "event": "Surpassed $2 trillion market value; Gemini Pro/Ultra models deployed across all apps."},
            {"year": 2025, "event": "Google Search redesigned with Gemini AI Overviews; Pixel 9 with on-device AI."},
            {"year": 2026, "event": "Defended core search franchise via ubiquitous integration of Gemini AI agents."}
        ],
        "bottom_line": "Alphabet's search business remains an unmatched cash generator, and Google Cloud has reached high-margin scale. Ongoing regulatory threats of business split-up are the main long-term concern."
    },
    "GOOG": {
        "name": "Alphabet Inc.",
        "summary": "Alphabet Inc. is a holding company that operates Google, the dominant search engine, along with YouTube, Google Cloud, and other technology ventures. It is a world leader in digital advertising and machine learning.",
        "segments": [
            {"name": "Google Services (Search, YouTube, Ads)", "percentage": 88, "margin": 38},
            {"name": "Google Cloud (Workspace, GCP Infrastructure)", "percentage": 11, "margin": 20},
            {"name": "Other Bets (Waymo, Verily, etc.)", "percentage": 1, "margin": -150}
        ],
        "regions": [
            {"name": "United States", "percentage": 47, "trend": "Stable"},
            {"name": "EMEA (Europe, Middle East, Africa)", "percentage": 29, "trend": "Stable"},
            {"name": "APAC (Asia-Pacific)", "percentage": 16, "trend": "High Growth"},
            {"name": "Other Americas", "percentage": 8, "trend": "Stable"}
        ],
        "risks": [
            "Antitrust lawsuits from the US DOJ and European Commission targeting search and ad-tech monopoly.",
            "Disruption of core search business by AI-driven conversational search engines.",
            "Revenue concentration in cyclical digital advertising markets.",
            "High capital spending for AI TPU chips and global data center cooling.",
            "Monetization risks associated with transitioning Google Search layout to Gemini AI Overviews."
        ],
        "timeline": [
            {"year": 2004, "event": "Launched IPO on the Nasdaq under ticker GOOG."},
            {"year": 2005, "event": "Acquired Android, which became the world's most popular mobile OS."},
            {"year": 2006, "event": "Acquired YouTube for $1.65 billion, dominating online video sharing."},
            {"year": 2015, "event": "Restructured under holding company Alphabet Inc. to separate 'Other Bets'."},
            {"year": 2023, "event": "Merged Google Brain and DeepMind into Google DeepMind; launched Bard/Gemini AI."},
            {"year": 2024, "event": "Surpassed $2 trillion market value on strong cloud growth and AI integration."},
            {"year": 2026, "event": "Defended core search franchise via ubiquitous integration of Gemini Agents."}
        ],
        "bottom_line": "Alphabet's search business remains an unmatched cash generator, and Google Cloud has reached high-margin scale. Ongoing regulatory threats of business split-up are the main long-term concern."
    },
    "TSLA": {
        "name": "Tesla, Inc.",
        "summary": "Tesla, Inc. designs, develops, manufactures, leases, and sells electric vehicles (EVs), energy generation, and storage systems. It is also actively developing autonomous driving software (FSD) and robotics.",
        "segments": [
            {"name": "Automotive Sales & Leasing", "percentage": 85, "margin": 18},
            {"name": "Energy Generation & Storage (Powerwall, Megapack)", "percentage": 9, "margin": 24},
            {"name": "Services & Other (Supercharging, Parts)", "percentage": 6, "margin": 4}
        ],
        "regions": [
            {"name": "United States", "percentage": 46, "trend": "Stable"},
            {"name": "China", "percentage": 22, "trend": "Stable"},
            {"name": "Europe", "percentage": 20, "trend": "Declining"},
            {"name": "Rest of World", "percentage": 12, "trend": "High Growth"}
        ],
        "risks": [
            "Intense competition in electric vehicles, especially from lower-cost Chinese rivals like BYD.",
            "Potential margins compression due to ongoing vehicle price cuts and promotions.",
            "Technical and regulatory hurdles for full self-driving (FSD) and autonomous Robotaxi network.",
            "Execution risks in scaling high-volume battery cell manufacturing.",
            "Reliance on key executives and brand perception challenges."
        ],
        "timeline": [
            {"year": 2003, "event": "Tesla Motors founded by Martin Eberhard and Marc Tarpenning."},
            {"year": 2004, "event": "Elon Musk joins as chairman and lead investor; $7.5M initial funding."},
            {"year": 2008, "event": "Elon Musk becomes CEO; first Roadster sports car delivered to customers."},
            {"year": 2010, "event": "Tesla IPO on Nasdaq; raised $226M; broke ground on Model S factory."},
            {"year": 2012, "event": "Launched the Model S sedan, proving EVs can be premium and high-performance."},
            {"year": 2013, "event": "Model S earns highest safety score ever from NHTSA; first quarter profit."},
            {"year": 2015, "event": "Model X SUV launched; Powerwall home battery announced."},
            {"year": 2016, "event": "Acquired SolarCity for $2.6B; Autopilot hardware 2.0 rolled out."},
            {"year": 2017, "event": "Began deliveries of Model 3, scaling production to mass-market levels."},
            {"year": 2018, "event": "Elon Musk proposes taking Tesla private; SEC lawsuit and settlement."},
            {"year": 2019, "event": "Model Y and Cybertruck unveiled; Gigafactory Shanghai opens."},
            {"year": 2020, "event": "Achieved first full year of GAAP profitability; joined the S&P 500."},
            {"year": 2021, "event": "Texas and Berlin Gigafactories begin construction; FSD Beta widely released."},
            {"year": 2022, "event": "Austin and Berlin Gigafactories open; record deliveries of 1.3M vehicles."},
            {"year": 2023, "event": "Aggressive price cuts to defend market share; Semi truck deliveries begin."},
            {"year": 2024, "event": "Unveiled Robotaxi platform and expanded Cybertruck manufacturing."},
            {"year": 2025, "event": "Optimus robot begins limited production; Model 2 affordable EV announced."},
            {"year": 2026, "event": "Began pilot production of Model 2 affordable EV and Optimus humanoid robot."}
        ],
        "bottom_line": "Tesla is the clear market leader in Western EV markets and boasts a booming utility energy business. Its high valuation depends on translating autonomous driving and robotics into massive high-margin software revenues."
    },
    "AVGO": {
        "name": "Broadcom Inc.",
        "summary": "Broadcom Inc. designs, develops, and supplies analog and digital semiconductor connectivity solutions and enterprise software. It grew massively through roll-up acquisitions like VMware, CA, and Symantec.",
        "segments": [
            {"name": "Semiconductor Solutions (Networking, Custom ASIC)", "percentage": 58, "margin": 68},
            {"name": "Infrastructure Software (VMware, CA, Symantec)", "percentage": 42, "margin": 76}
        ],
        "regions": [
            {"name": "Americas", "percentage": 38, "trend": "Stable"},
            {"name": "China", "percentage": 30, "trend": "Stable"},
            {"name": "Asia-Pacific (Ex China)", "percentage": 18, "trend": "High Growth"},
            {"name": "Europe", "percentage": 14, "trend": "Stable"}
        ],
        "risks": [
            "Customer concentration in major smartphone OEM (Apple) for wireless chips.",
            "Integration and transition risks for acquired companies, especially VMware cloud licenses.",
            "Geopolitical tensions and semiconductor trade restrictions in China.",
            "Highly leveraged balance sheet due to debt-funded acquisitions.",
            "Rapidly shifting demand in AI networking (Ethernet vs. InfiniBand)."
        ],
        "timeline": [
            {"year": 1961, "event": "Hewlett-Packard founded the semiconductor division that would become Avago."},
            {"year": 2005, "event": "Avago Technologies spun off from Agilent Technologies as standalone firm."},
            {"year": 2009, "event": "Avago IPO on Nasdaq; focus on enterprise, wireless, and industrial chips."},
            {"year": 2014, "event": "Acquired LSI for $6.6B — expands into enterprise storage networking chips."},
            {"year": 2015, "event": "Acquired Emulex and PLX Technology to strengthen data center portfolio."},
            {"year": 2016, "event": "Avago acquired Broadcom Corp for $37 billion and adopted the Broadcom name."},
            {"year": 2017, "event": "Proposed $130B hostile acquisition of Qualcomm, later blocked by US government."},
            {"year": 2018, "event": "Acquired CA Technologies for $18.9B, diversifying into enterprise software."},
            {"year": 2019, "event": "Acquired Symantec's enterprise security business for $10.7 billion."},
            {"year": 2020, "event": "Renewed multi-year wireless supply agreement with Apple worth $15B."},
            {"year": 2021, "event": "Launched custom ASIC program for hyperscaler AI accelerator chips."},
            {"year": 2022, "event": "Signed multibillion-dollar supply deal with Google for custom networking chips."},
            {"year": 2023, "event": "Completed the acquisition of virtualization leader VMware for $69 billion."},
            {"year": 2024, "event": "Surpassed $800B valuation on record sales of custom AI ASIC accelerators."},
            {"year": 2025, "event": "VMware cloud subscription revenue surpasses license revenue for first time."},
            {"year": 2026, "event": "Completed transition of VMware to SaaS model, driving substantial software margins."}
        ],
        "bottom_line": "Broadcom features a powerful hybrid business model: a highly profitable custom chip unit powering AI networks and stable, high-margin subscription cash flow from its enterprise software software acquisitions."
    },
    "COST": {
        "name": "Costco Wholesale Corporation",
        "summary": "Costco Wholesale Corporation operates a global network of membership-only warehouse clubs. It offers high-quality brand-name merchandise at low prices, subsidized by stable, high-margin membership fees.",
        "segments": [
            {"name": "Foods & Fresh Foods", "percentage": 42, "margin": 10},
            {"name": "Hardlines & Electronics", "percentage": 25, "margin": 11},
            {"name": "Softlines & Apparel", "percentage": 12, "margin": 14},
            {"name": "Ancillary Businesses (Gasoline, Pharmacy, Food Court)", "percentage": 19, "margin": 6},
            {"name": "Membership Fees", "percentage": 2, "margin": 100}
        ],
        "regions": [
            {"name": "United States", "percentage": 73, "trend": "Stable"},
            {"name": "Canada", "percentage": 14, "trend": "Stable"},
            {"name": "International Markets", "percentage": 13, "trend": "High Growth"}
        ],
        "risks": [
            "Intense competition in brick-and-mortar and digital retail from Walmart, Amazon, and Target.",
            "Vulnerability of thin retail margins to supply chain cost inflation.",
            "Dependence on renewals of annual membership base.",
            "Execution risks in digital e-commerce expansion.",
            "Labor shortages and wage inflation impacting warehouse operating expenses."
        ],
        "timeline": [
            {"year": 1983, "event": "First Costco warehouse opens in Seattle, Washington."},
            {"year": 1993, "event": "Costco merged with Price Club to form PriceCostco."},
            {"year": 1997, "event": "Company rebranded as Costco Wholesale Corporation."},
            {"year": 2001, "event": "Expanded club footprint internationally into Japan and the United Kingdom."},
            {"year": 2004, "event": "Introduced the Kirkland Signature private label brand, which became a national icon."},
            {"year": 2006, "event": "Launched online shopping via Costco.com with major electronics and appliances."},
            {"year": 2008, "event": "Expanded fresh-food and organic grocery sections across all warehouses."},
            {"year": 2011, "event": "Reached 600 warehouses worldwide and surpassed 60 million members."},
            {"year": 2013, "event": "Launched Costco Travel and auto purchasing programs for members."},
            {"year": 2016, "event": "Replaced American Express with Citi/Visa for co-branded credit card program."},
            {"year": 2019, "event": "Opened the first warehouse in mainland China, drawing historic crowds."},
            {"year": 2020, "event": "Record sales surge during COVID-19 as consumers stockpiled essentials."},
            {"year": 2021, "event": "Launched Costco Logistics for last-mile delivery of bulky appliances."},
            {"year": 2022, "event": "Opened 30+ new warehouses; maintained 92%+ membership renewal rates."},
            {"year": 2024, "event": "Raised membership fees for first time in seven years; issued special $15 dividend."},
            {"year": 2025, "event": "Expanded private label Kirkland Signature to 30% of total sales revenue."},
            {"year": 2026, "event": "Deployed automated checkout and expanded digital club pickup options globally."}
        ],
        "bottom_line": "Costco maintains extreme customer loyalty, and its membership fees generate nearly all of its operating profit, insulating it from retail pricing wars. It remains one of the safest defensive retail holdings."
    },
    "NFLX": {
        "name": "Netflix, Inc.",
        "summary": "Netflix, Inc. is the world's leading streaming entertainment service with paid memberships in over 190 countries. It distributes TV series, documentaries, feature films, and mobile games across various genres.",
        "segments": [
            {"name": "Streaming Subscriptions", "percentage": 97, "margin": 22},
            {"name": "Advertising-Supported Plans & Merchandising", "percentage": 3, "margin": 35}
        ],
        "regions": [
            {"name": "United States & Canada", "percentage": 42, "trend": "Stable"},
            {"name": "EMEA", "percentage": 30, "trend": "Stable"},
            {"name": "Latin America", "percentage": 15, "trend": "Stable"},
            {"name": "Asia-Pacific", "percentage": 13, "trend": "High Growth"}
        ],
        "risks": [
            "Fierce subscription competition from Disney+, Amazon Prime Video, Max, and YouTube.",
            "High cash consumption needed to constantly produce original content globally.",
            "Subscriber saturation in mature North American markets.",
            "Vulnerability to exchange rate fluctuations on international revenues.",
            "Evolving consumer preferences and shift toward short-form video formats."
        ],
        "timeline": [
            {"year": 1997, "event": "Netflix founded; begins operations as a DVD-by-mail rental service."},
            {"year": 2000, "event": "Proposed acquisition by Blockbuster for $50M — Blockbuster declines."},
            {"year": 2002, "event": "Launched IPO on the Nasdaq, operating as a flat-fee DVD rental service."},
            {"year": 2007, "event": "Introduced streaming media service, starting the shift away from physical DVDs."},
            {"year": 2010, "event": "Launched international streaming in Canada; begins shift to digital-first model."},
            {"year": 2011, "event": "Spun off DVD service as 'Qwikster' (reversed); expanded to 50 countries."},
            {"year": 2012, "event": "Launched in the UK and Ireland; surpassed 30 million streaming subscribers."},
            {"year": 2013, "event": "Debuted 'House of Cards', its first high-budget original exclusive series."},
            {"year": 2016, "event": "Expanded to 190 countries in a single day; launched in 130 new markets."},
            {"year": 2018, "event": "Surpassed 125M global subscribers; 'Bird Box' becomes biggest film launch."},
            {"year": 2019, "event": "Disney+ launched; streaming wars begin in earnest."},
            {"year": 2020, "event": "Added 36M subscribers in one year due to COVID-19 pandemic lockdowns."},
            {"year": 2021, "event": "Shipped 'Squid Game', becoming its most-watched global hit of all time."},
            {"year": 2022, "event": "Faced subscriber losses; launched password sharing crackdown and ad tier."},
            {"year": 2023, "event": "Password sharing monetization boosts revenue; added 29M new subscribers."},
            {"year": 2024, "event": "Expanded into live sports and events, acquiring WWE Raw streaming rights."},
            {"year": 2025, "event": "Surpassed 300M paid global subscribers; live sports becomes key differentiator."},
            {"year": 2026, "event": "Standardized ad-supported streaming as the primary driver of global growth."}
        ],
        "bottom_line": "Netflix is the only standalone streaming service operating at massive profitable scale. Its password-sharing rules and ad plans have successfully revitalized growth, compensating for high content spending."
    }
}

SECTOR_TEMPLATES = {
    "Technology": {
        "summary_tpl": "{} is a leading technology enterprise focused on software, hardware, or cloud-infrastructure services. The company leverages advanced engineering to serve enterprise and consumer markets globally.",
        "segments": [
            {"name": "Enterprise Software & Cloud Platforms", "percentage": 45, "margin": 68},
            {"name": "Hardware Systems & Connected Devices", "percentage": 35, "margin": 35},
            {"name": "Professional Services & Technical Support", "percentage": 20, "margin": 45}
        ],
        "regions": [
            {"name": "Americas", "percentage": 50, "trend": "Stable"},
            {"name": "Europe & Middle East", "percentage": 30, "trend": "Stable"},
            {"name": "Asia-Pacific", "percentage": 20, "trend": "High Growth"}
        ],
        "risks": [
            "Rapid technological obsolescence and intense R&D competition.",
            "Geopolitical restrictions on technology exports and trade barriers.",
            "Cybersecurity threats and risk of customer data breaches.",
            "Difficulty in retaining specialized engineering and technical talent.",
            "Fluctuating corporate enterprise IT spend cycles."
        ],
        "timeline": [
            {"year": 2001, "event": "Survived the dot-com crash and refocused on profitable product architectures."},
            {"year": 2003, "event": "Relaunched core enterprise software suite with web-accessible interfaces."},
            {"year": 2005, "event": "Expanded sales force and signed landmark Fortune 500 licensing agreements."},
            {"year": 2007, "event": "Began migration of services to early web and service-oriented architecture."},
            {"year": 2009, "event": "Weathered the financial crisis by converting clients to multi-year contracts."},
            {"year": 2011, "event": "Announced cloud-first strategy; launched early SaaS product offerings."},
            {"year": 2012, "event": "Launched major cloud-hosted subscription platforms (SaaS)."},
            {"year": 2014, "event": "Expanded developer ecosystem with open-source contributions and new APIs."},
            {"year": 2016, "event": "Completed major acquisitions to enhance data analytics and AI capabilities."},
            {"year": 2018, "event": "Implemented enterprise-wide mobile and edge computing solutions."},
            {"year": 2020, "event": "Accelerated digital transformation as COVID-19 drives remote work adoption."},
            {"year": 2021, "event": "Integrated containerization and Kubernetes tools for hybrid cloud deployments."},
            {"year": 2022, "event": "Launched next-generation hardware platforms optimized for AI inference."},
            {"year": 2023, "event": "Integrated machine learning models to automate core business processes."},
            {"year": 2024, "event": "Deployed enterprise AI copilot features across major product suites."},
            {"year": 2025, "event": "Achieved full AI-native product releases across cloud and on-premise platforms."},
            {"year": 2026, "event": "Deployed production generative AI agents across all enterprise platforms."}
        ],
        "bottom_line_tpl": "{} boasts a strong balance sheet driven by sticky software revenues, though ongoing R&D expenditures and fast-evolving AI trends require continuous capital investment."
    },
    "Healthcare": {
        "summary_tpl": "{} is a biomedical innovator specializing in therapeutics, medical devices, or diagnostics. The company focuses on developing clinical solutions to treat major global disease states.",
        "segments": [
            {"name": "Specialty Therapeutics & Biologics", "percentage": 55, "margin": 78},
            {"name": "Diagnostic Tools & Clinical Devices", "percentage": 30, "margin": 55},
            {"name": "Licensing & Royalty Income", "percentage": 15, "margin": 90}
        ],
        "regions": [
            {"name": "North America", "percentage": 55, "trend": "Stable"},
            {"name": "Europe", "percentage": 25, "trend": "Stable"},
            {"name": "Asia-Pacific", "percentage": 20, "trend": "High Growth"}
        ],
        "risks": [
            "High risk of clinical trial failures and product development delays.",
            "Patent expirations (patent cliffs) leading to low-cost generic competition.",
            "Stricter government pricing regulations and reimbursement policies.",
            "Product liability lawsuits and stringent FDA quality control rules.",
            "Dependence on raw materials and specialized manufacturing facilities."
        ],
        "timeline": [
            {"year": 2002, "event": "Secured key regulatory approvals for early blockbuster therapies."},
            {"year": 2004, "event": "Expanded clinical trial network and research partnerships globally."},
            {"year": 2006, "event": "Filed new drug applications with the FDA for next-generation biologics."},
            {"year": 2008, "event": "Expanded drug discovery pipeline via targeted acquisitions."},
            {"year": 2010, "event": "Completed licensing deals for key compound portfolios in oncology."},
            {"year": 2012, "event": "Received FDA approval for multiple major therapeutic categories."},
            {"year": 2014, "event": "Pioneered early biologic and monoclonal antibody therapy programs."},
            {"year": 2016, "event": "Expanded manufacturing capacity with new facilities in the US and EU."},
            {"year": 2018, "event": "Launched precision medicine programs tied to genomic patient profiles."},
            {"year": 2019, "event": "Completed major manufacturing facility upgrades to meet global demand."},
            {"year": 2020, "event": "Rapid pivot during COVID-19; contributed critical diagnostic or therapeutic tools."},
            {"year": 2021, "event": "Redeployed clinical staff post-pandemic; resumed Phase 3 trial schedule."},
            {"year": 2022, "event": "Announced strategic licensing agreement with international biotech partner."},
            {"year": 2023, "event": "Began applying AI-driven target discovery to accelerate pipeline velocity."},
            {"year": 2024, "event": "Adopted AI-driven platforms to speed up pipeline development and selection."},
            {"year": 2025, "event": "Filed for regulatory approval of next-generation cell and gene therapies."},
            {"year": 2026, "event": "Began late-stage clinical trials for next-generation personalized therapies."}
        ],
        "bottom_line_tpl": "{} maintains robust margins on commercialized therapies, but its long-term valuation is tied to the pipeline execution and weathering patent expirations."
    },
    "Communication Services": {
        "summary_tpl": "{} is a leading communication services provider, offering digital media, telecom, advertising, or entertainment options. The company operates at the intersection of content and connectivity.",
        "segments": [
            {"name": "Digital Advertising Services", "percentage": 50, "margin": 45},
            {"name": "Network Subscriptions & Licensing", "percentage": 35, "margin": 25},
            {"name": "Content Syndication & Merchandising", "percentage": 15, "margin": 35}
        ],
        "regions": [
            {"name": "Americas", "percentage": 55, "trend": "Stable"},
            {"name": "EMEA", "percentage": 28, "trend": "Stable"},
            {"name": "APAC", "percentage": 17, "trend": "High Growth"}
        ],
        "risks": [
            "High cost of content creation or wireless spectrum licenses.",
            "Rapidly shifting consumer entertainment preferences and platform migrations.",
            "Regulatory compliance around data privacy and content moderation.",
            "Fierce pricing competition for mobile data and subscriber growth.",
            "Dependence on global advertising cycles."
        ],
        "timeline": [
            {"year": 2001, "event": "Expanded digital delivery channels during the initial internet boom."},
            {"year": 2004, "event": "Built out content distribution networks for streaming audio and video."},
            {"year": 2007, "event": "Launched mobile-first app experiences ahead of the smartphone wave."},
            {"year": 2008, "event": "Pivoted toward mobile-first interfaces and digital content platforms."},
            {"year": 2010, "event": "Rolled out advanced recommendation algorithms to personalize user feeds."},
            {"year": 2013, "event": "Launched premium subscription-based packages to offset ad revenue volatility."},
            {"year": 2015, "event": "Expanded to 100+ country markets with localized content partnerships."},
            {"year": 2017, "event": "Introduced user-generated live content and interactive story formats."},
            {"year": 2019, "event": "Scaled global CDN infrastructure to handle HD/4K and live event feeds."},
            {"year": 2020, "event": "Surged in usage during pandemic; added tens of millions of new subscribers."},
            {"year": 2021, "event": "Began creator monetization programs to compete with emerging platforms."},
            {"year": 2022, "event": "Launched ad-supported tier and announced content spending cuts."},
            {"year": 2023, "event": "Integrated short-form video format to compete with TikTok and Reels."},
            {"year": 2024, "event": "Introduced ad-supported tiers to tap into mid-market consumer demographics."},
            {"year": 2025, "event": "Deployed AI-generated content recommendations and dubbing for localization."},
            {"year": 2026, "event": "Integrated conversational AI interfaces to fully customize consumer content feeds."}
        ],
        "bottom_line_tpl": "{} benefits from immense reach and subscriber bases, but high capital requirements for networks and content creation are persistent drag factors on cash flows."
    },
    "Consumer Cyclical": {
        "summary_tpl": "{} is a global consumer cyclical firm specializing in retail, manufacturing, or travel services. The company's performance is closely aligned with consumer confidence and discretionary spending.",
        "segments": [
            {"name": "Direct Product Sales & Retail Storefronts", "percentage": 65, "margin": 15},
            {"name": "Digital E-Commerce Platforms", "percentage": 25, "margin": 18},
            {"name": "Brand Licensing & Extended Services", "percentage": 10, "margin": 60}
        ],
        "regions": [
            {"name": "United States", "percentage": 60, "trend": "Stable"},
            {"name": "Europe", "percentage": 22, "trend": "Stable"},
            {"name": "Asia & Rest of World", "percentage": 18, "trend": "High Growth"}
        ],
        "risks": [
            "Vulnerability to economic downturns and declines in consumer spending.",
            "Rising supply chain costs and inflation in raw materials.",
            "High inventory obsolescence risk due to fast-changing fashion/product trends.",
            "Intense competition from e-commerce discount platforms.",
            "Labor shortages and retail wage inflation."
        ],
        "timeline": [
            {"year": 2001, "event": "Expanded international store network and diversified product offerings."},
            {"year": 2003, "event": "Launched loyalty rewards program, significantly boosting repeat purchases."},
            {"year": 2006, "event": "Launched early direct-to-consumer digital checkout options."},
            {"year": 2008, "event": "Adjusted product mix during financial crisis by emphasizing value items."},
            {"year": 2010, "event": "Opened flagship stores in APAC and European markets for brand expansion."},
            {"year": 2012, "event": "Overhauled global supply chain to enable rapid just-in-time inventory restocking."},
            {"year": 2014, "event": "Launched mobile commerce apps to capture the smartphone shopping shift."},
            {"year": 2016, "event": "Expanded same-day delivery partnerships with third-party logistics firms."},
            {"year": 2018, "event": "Completed full omnichannel integration of retail and online shopping channels."},
            {"year": 2020, "event": "Pivoted heavily to e-commerce during COVID-19 lockdowns."},
            {"year": 2021, "event": "Launched branded credit card and subscription box programs."},
            {"year": 2022, "event": "Invested heavily in sustainability packaging and carbon-neutral logistics."},
            {"year": 2023, "event": "Leveraged predictive analytics to optimize inventory levels and retail pricing."},
            {"year": 2024, "event": "Opened AI-powered cashierless concept stores in major metro areas."},
            {"year": 2025, "event": "Launched direct manufacturer programs to reduce reliance on wholesale."},
            {"year": 2026, "event": "Adopted autonomous checkout and sustainable regional supply chain networks."}
        ],
        "bottom_line_tpl": "{} demonstrates strong brand power and agile distribution, but macro economic factors and discretionary spend trends will dictate near-term revenue performance."
    },
    "Consumer Defensive": {
        "summary_tpl": "{} is a leading consumer defensive brand supplying essential goods, food products, or retail services. The company's stable business model exhibits low sensitivity to macroeconomic cycles.",
        "segments": [
            {"name": "Essential Household Goods & Groceries", "percentage": 70, "margin": 12},
            {"name": "Value-Added Products & Specialty Brands", "percentage": 20, "margin": 22},
            {"name": "Logistics & Auxiliary Services", "percentage": 10, "margin": 8}
        ],
        "regions": [
            {"name": "North America", "percentage": 65, "trend": "Stable"},
            {"name": "Europe", "percentage": 20, "trend": "Stable"},
            {"name": "Asia-Pacific", "percentage": 15, "trend": "Stable"}
        ],
        "risks": [
            "Margin compression due to rising raw commodity prices.",
            "Private label products eating into brand-name market share.",
            "Consolidation of retail buyers putting pressure on margins.",
            "Transport bottlenecking and fuel price increases.",
            "Evolving consumer preferences toward organic/healthy products."
        ],
        "timeline": [
            {"year": 2001, "event": "Consolidated regional brands to achieve massive national purchasing scale."},
            {"year": 2003, "event": "Expanded private label range to offer affordable alternatives."},
            {"year": 2005, "event": "Opened new distribution centers to reduce last-mile delivery times."},
            {"year": 2007, "event": "Expanded private-label brands to capture budget-conscious shoppers."},
            {"year": 2009, "event": "Defended market share during the recession by cutting shrink and waste."},
            {"year": 2011, "event": "Launched national organic and health-focused sub-brand to attract new buyers."},
            {"year": 2013, "event": "Expanded distribution footprint to rural and underserved international markets."},
            {"year": 2015, "event": "Upgraded warehouse management systems with RFID-enabled inventory tracking."},
            {"year": 2017, "event": "Partnered with digital delivery platforms to offer app-based ordering."},
            {"year": 2019, "event": "Upgraded packaging and logistics networks for direct e-commerce delivery."},
            {"year": 2020, "event": "Rapid surge in demand due to COVID-19 pantry-stocking behavior."},
            {"year": 2021, "event": "Expanded refrigerated delivery capacity to meet fresh-food e-commerce demand."},
            {"year": 2022, "event": "Passed input cost increases to consumers through selective price adjustments."},
            {"year": 2024, "event": "Adjusted product mix and sizes to offset elevated post-inflation cost pressures."},
            {"year": 2025, "event": "Rolled out AI-powered demand forecasting across all distribution nodes."},
            {"year": 2026, "event": "Integrated carbon-neutral shipping networks to meet corporate ESG targets."}
        ],
        "bottom_line_tpl": "{} provides a highly secure cash flow profile supported by recurring daily demand, making it an excellent defensive holding despite slow organic top-line growth."
    },
    "Industrials": {
        "summary_tpl": "{} is an industrial leader specializing in manufacturing, engineering, logistics, or transportation infrastructure. The company supports large-scale industrial customers worldwide.",
        "segments": [
            {"name": "Heavy Machinery & Industrial Equipment", "percentage": 50, "margin": 18},
            {"name": "Maintenance, Repair & Operations Services", "percentage": 30, "margin": 25},
            {"name": "Specialty Engineering & Automation Systems", "percentage": 20, "margin": 22}
        ],
        "regions": [
            {"name": "North America", "percentage": 55, "trend": "Stable"},
            {"name": "Europe", "percentage": 25, "trend": "Stable"},
            {"name": "Asia-Pacific & Emerging Markets", "percentage": 20, "trend": "High Growth"}
        ],
        "risks": [
            "Dependence on global capital expenditure and infrastructure budgets.",
            "Volatile raw material costs (steel, aluminum, energy).",
            "Disruption in international supply chains and parts availability.",
            "Stricter environmental regulations and carbon emission standards.",
            "Contract execution risks on large-scale infrastructure projects."
        ],
        "timeline": [
            {"year": 2001, "event": "Acquired key regional suppliers to create integrated industrial supply chains."},
            {"year": 2004, "event": "Won major multi-year infrastructure contracts with government and defense clients."},
            {"year": 2007, "event": "Introduced computerized automation systems into standard product lines."},
            {"year": 2009, "event": "Reduced workforce and optimized capacity to navigate the global recession."},
            {"year": 2011, "event": "Relaunched with leaner manufacturing footprint and higher-value service contracts."},
            {"year": 2013, "event": "Pivoted toward energy-efficient designs to capture growing green industrial spend."},
            {"year": 2015, "event": "Signed strategic joint venture in Asia-Pacific to access rapidly growing markets."},
            {"year": 2017, "event": "Expanded aftermarket parts and service division to stabilize recurring revenues."},
            {"year": 2018, "event": "Completed digital integration of products (IoT sensors) for predictive maintenance."},
            {"year": 2020, "event": "Pivoted manufacturing lines to produce PPE and critical equipment during COVID-19."},
            {"year": 2021, "event": "Resumed capital investment as infrastructure spending stimulus packages passed."},
            {"year": 2022, "event": "Increased prices to offset energy and raw material cost inflation."},
            {"year": 2023, "event": "Overhauled manufacturing plants with advanced robotic assembly lines."},
            {"year": 2024, "event": "Secured large-scale data center and AI factory construction contracts."},
            {"year": 2025, "event": "Deployed electric-hybrid equipment models ahead of emissions mandates."},
            {"year": 2026, "event": "Developed next-generation electric-hybrid industrial models to meet net-zero goals."}
        ],
        "bottom_line_tpl": "{} exhibits solid pricing power and operational efficiency, though capital spending cycles and manufacturing cost inflation are persistent watchpoints."
    },
    "Utilities": {
        "summary_tpl": "{} is a regulated utilities firm providing critical electric, gas, or water transmission services. The company operates under regulated rate structures, providing steady returns.",
        "segments": [
            {"name": "Regulated Electricity Transmission", "percentage": 75, "margin": 15},
            {"name": "Natural Gas Distribution", "percentage": 20, "margin": 12},
            {"name": "Renewable Generation Projects", "percentage": 5, "margin": 20}
        ],
        "regions": [
            {"name": "Domestic Service Territories", "percentage": 100, "trend": "Stable"}
        ],
        "risks": [
            "Stricter regulatory rate cases capping allowable returns.",
            "Extreme weather events damaging transmission infrastructure.",
            "Heavy capital spending required for grid modernization.",
            "Strict carbon reduction regulations and clean energy mandates.",
            "Interest rate increases raising the cost of utility debt."
        ],
        "timeline": [
            {"year": 2001, "event": "Modernized regional fossil-fuel generation stations for improved efficiency."},
            {"year": 2004, "event": "Secured long-term power purchase agreements with large commercial clients."},
            {"year": 2007, "event": "Began construction on initial utility-scale wind farms."},
            {"year": 2009, "event": "Received regulatory approval for major grid expansion corridor projects."},
            {"year": 2012, "event": "Began deployment of smart meters across customer grid networks."},
            {"year": 2014, "event": "Opened first large-scale solar farm under state renewable energy mandate."},
            {"year": 2016, "event": "Launched demand-response programs enabling residential customers to reduce peak use."},
            {"year": 2018, "event": "Announced aggressive long-term goals for carbon-free power generation."},
            {"year": 2020, "event": "Managed unprecedented demand volatility and outages during COVID-19 lockdowns."},
            {"year": 2021, "event": "Secured financing for major offshore wind farm project."},
            {"year": 2022, "event": "Began upgrading transmission lines to handle bidirectional power flow for solar."},
            {"year": 2023, "event": "Began grid hardening projects to protect against extreme weather events."},
            {"year": 2024, "event": "Deployed AI-based grid management software to reduce transmission losses."},
            {"year": 2025, "event": "Completed phase one of major battery storage installation program."},
            {"year": 2026, "event": "Scaled utility-scale battery storage facilities to balance renewable grid load."}
        ],
        "bottom_line_tpl": "{} operates a highly defensive, regulated business model generating highly predictable dividend income, though heavy grid investment budgets require continuous debt funding."
    },
    "Energy": {
        "summary_tpl": "{} is an energy sector enterprise engaged in the exploration, production, processing, or distribution of energy resources, including renewable transition projects.",
        "segments": [
            {"name": "Upstream Production & Exploration", "percentage": 50, "margin": 35},
            {"name": "Midstream Logistics & Processing", "percentage": 30, "margin": 25},
            {"name": "Downstream Refining & Marketing", "percentage": 20, "margin": 15}
        ],
        "regions": [
            {"name": "North America", "percentage": 60, "trend": "Stable"},
            {"name": "Europe", "percentage": 20, "trend": "Stable"},
            {"name": "Rest of World", "percentage": 20, "trend": "Stable"}
        ],
        "risks": [
            "Extreme volatility in global oil, gas, and energy prices.",
            "Capital-intensive drilling and facility maintenance requirements.",
            "Accidents, spills, and severe liability under environmental laws.",
            "Long-term demand decline due to EV transition and clean energy.",
            "Geopolitical changes disrupting overseas output."
        ],
        "timeline": [
            {"year": 2001, "event": "Acquired deepwater exploration licenses in key energy basins."},
            {"year": 2004, "event": "Expanded crude oil production capacity with new onshore wells."},
            {"year": 2006, "event": "Completed construction of new LNG processing and export terminals."},
            {"year": 2008, "event": "Benefited from historic highs in energy prices, funding major drilling expansion."},
            {"year": 2010, "event": "Invested in offshore deepwater platforms to access previously inaccessible reserves."},
            {"year": 2012, "event": "Entered shale/tight-oil plays, revolutionizing domestic production strategy."},
            {"year": 2014, "event": "Weathered a severe global supply glut and restructured operating cost structure."},
            {"year": 2016, "event": "Divested non-core assets and consolidated operations around highest-return fields."},
            {"year": 2018, "event": "Signed long-term supply agreements with major Asian energy importers."},
            {"year": 2019, "event": "Pivoted towards emissions-reduction technologies, biofuels, and carbon capture."},
            {"year": 2020, "event": "Production cuts and cost overhaul during COVID-19-driven demand collapse."},
            {"year": 2021, "event": "Benefited from rapid post-pandemic price rebound; reinstated dividends."},
            {"year": 2022, "event": "Recorded record profits on elevated oil and gas prices following Ukraine conflict."},
            {"year": 2023, "event": "Invested in large-scale carbon capture and storage (CCS) initiatives."},
            {"year": 2024, "event": "Balanced shareholder returns with energy transition spending commitments."},
            {"year": 2025, "event": "Launched green hydrogen pilot projects in partnership with industrial customers."},
            {"year": 2026, "event": "Pivoted capital budgets toward low-carbon hydrogen and utility-scale solar projects."}
        ],
        "bottom_line_tpl": "{}'s cash flows are highly cyclical and leveraged to commodity pricing, but its lean cost structure and growing low-carbon portfolio offer mid-term stability."
    }
}

# Basic Materials and Financials fallbacks
SECTOR_TEMPLATES["Basic Materials"] = SECTOR_TEMPLATES["Industrials"]
SECTOR_TEMPLATES["Financial Services"] = SECTOR_TEMPLATES["Technology"]


HISTORICAL_RISK_ADJUSTMENTS = {
    "AAPL": {
        "2024": [
            "Intense competition in global consumer electronics and smartphone markets.",
            "Regulatory and antitrust scrutiny over App Store commissions and EU compliance.",
            "Dependence on third-party manufacturing partners and supply chains in Asia.",
            "Geopolitical tensions and local brand competition affecting market share in China.",
            "Launch execution and initial consumer demand risks for the new Apple Vision Pro.",
            "Lagging position and development risk in integrating generative AI features across device lines."
        ]
    },
    "MSFT": {
        "2024": [
            "Fierce competition in the cloud space from Amazon Web Services and Google Cloud.",
            "Escalating capital expenditures required to build out AI data center infrastructure.",
            "Integration and antitrust execution risks related to the newly acquired Activision Blizzard.",
            "Cybersecurity vulnerabilities and security auditing following high-profile cloud exploits.",
            "Execution risks in scaling Copilot AI subscriptions across enterprise customer bases."
        ]
    },
    "NVDA": {
        "2024": [
            "Extreme customer concentration with a few large cloud providers (hyperscalers).",
            "Geopolitical restrictions on advanced chip exports to China and Russia.",
            "Single-source fabrication risk, relying almost exclusively on TSMC in Taiwan.",
            "Cyclical demand in tech hardware and risk of data center capacity overbuild.",
            "Competitors developing in-house custom silicon (TPUs, Trainium, custom GPUs)."
        ]
    }
}


YEARLY_SECTOR_RISKS = {
    "Technology": {
        "2001": "Contraction in enterprise IT capital budgets following the collapse of the dot-com bubble.",
        "2002": "Reduced corporate software license purchases and deferred infrastructure upgrades.",
        "2003": "Intense price competition in hardware and enterprise software as IT demand growth bottoms out.",
        "2004": "Rising operational expenses to expand sales channels and customer support infrastructure.",
        "2005": "Compliance costs and administrative overhead associated with new Sarbanes-Oxley reporting standards.",
        "2006": "Talent shortages and rising wages for software engineers driving up R&D budgets.",
        "2007": "Initial tightening of commercial credit affecting financing for large-scale IT deployments.",
        "2008": "Severe decline in global technology spending and project deferrals during the banking crisis.",
        "2009": "Pressure from enterprise clients to renegotiate software maintenance contracts and license fees.",
        "2010": "Sovereign debt crisis in Europe causing currency headwinds and weaker public sector technology sales.",
        "2011": "Margin pressure from emerging low-cost SaaS subscription platforms competing with legacy licenses.",
        "2012": "High transition costs and capital investment needed to re-architect products for cloud hosting.",
        "2013": "Execution and security risks associated with early customer migrations to hybrid cloud databases.",
        "2014": "Competitive price cuts by major hyperscale cloud providers squeezing infrastructure margins.",
        "2015": "Stronger US Dollar causing significant negative translation effects on international technology revenues.",
        "2016": "Rising cybersecurity expenditures and liability risks following high-profile data breaches.",
        "2017": "Supply bottlenecks and price hikes in DRAM, NAND flash memory, and processor components.",
        "2018": "Regulatory compliance costs to meet the European Union's General Data Protection Regulation (GDPR).",
        "2019": "Heavy capital expenditures for data center real estate, server hardware, and cooling infrastructure.",
        "2020": "Supply chain disruptions and delayed corporate IT contracts due to COVID-19 pandemic lockdowns.",
        "2021": "Global semiconductor shortages and shipping delays preventing hardware delivery and product launches.",
        "2022": "High inflation driving wage increases for tech talent, leading to restructuring and initial layoffs.",
        "2023": "Elevated borrowing costs from Fed interest rate hikes limiting growth valuations and corporate spending.",
        "2024": "Massive capital expenditure requirements to buy advanced AI GPUs and build next-gen AI data centers.",
        "2025": "Execution and monetization risks in scaling commercial AI tools and autonomous agentic workflows.",
        "2026": "Intense price competition and margin pressure in foundational AI models and commercial API products."
    },
    "Healthcare": {
        "2001": "High R&D costs and clinical trial delays for early biologics and gene therapy pipelines.",
        "2002": "Patent expirations on key blockbusters leading to initial threats from generic manufacturer entrants.",
        "2003": "Compliance overhead from stricter FDA inspection guidelines for pharmaceutical production facilities.",
        "2004": "Product liability litigation risks and increased scrutiny of drug safety reporting.",
        "2005": "Rising research costs as blockbusters face higher regulatory bars for approval.",
        "2006": "Patent litigation expenses and challenges defending proprietary molecular structures.",
        "2007": "Stricter FDA clinical trials criteria delaying product pipelines and raising trial costs.",
        "2008": "Reductions in hospital capital budgets and elective procedures during the global credit crisis.",
        "2009": "Uncertainty surrounding pending US healthcare reform legislation impacting corporate planning.",
        "2010": "Implementation costs of early Affordable Care Act mandates and medical device tax provisions.",
        "2011": "Reimbursement pressure from government and private payers squeezing product profit margins.",
        "2012": "Stricter biosimilar approval pathways in western markets increasing developmental risk.",
        "2013": "Rising costs for late-stage clinical trials as patient enrollment criteria become more complex.",
        "2014": "Payer resistance to high-priced specialty drugs leading to discount demands and rebate pressure.",
        "2015": "Negative currency translation effects on overseas drug and device sales due to the strong dollar.",
        "2016": "Political and regulatory backlash over prescription pharmaceutical pricing models.",
        "2017": "Consolidation of healthcare systems and pharmacy benefit managers reducing manufacturer pricing power.",
        "2018": "Increasing R&D expenditure requirements for personalized medicine and digital health integrations.",
        "2019": "High legal fees and settlement costs related to industry-wide product liability litigation.",
        "2020": "Deferral of highly profitable elective surgeries and clinical trial suspensions during COVID lockdowns.",
        "2021": "Post-pandemic staffing shortages and wage inflation raising research and manufacturing costs.",
        "2022": "Supply chain blockages in key pharmaceutical ingredients and medical device components.",
        "2023": "Impact of Medicare drug price negotiation provisions under the Inflation Reduction Act.",
        "2024": "Stricter regulatory scrutiny of healthcare mergers and acquisitions limiting pipeline growth.",
        "2025": "Rising clinical development costs for specialized biotech therapies and advanced drug formulations.",
        "2026": "Payer coverage restrictions and high capital requirements for launching personalized gene therapies."
    },
    "Consumer Cyclical": {
        "2001": "Decline in discretionary consumer spending during the economic slowdown and post-9/11 downturn.",
        "2002": "Inventory write-downs and margin pressure from aggressive clearance discounting to clear stock.",
        "2003": "Higher import costs and logistics challenges due to fluctuating global freight capacity.",
        "2004": "Rising energy and fuel costs increasing transportation expenses and squeezing operating margins.",
        "2005": "High capital expenditure requirements for expanding physical retail footprints and logistics hubs.",
        "2006": "Initial signs of housing market softening reducing demand for home improvement and durable goods.",
        "2007": "Tightening consumer credit availability reducing sales of big-ticket discretionary items.",
        "2008": "Severe contraction in consumer spending and household wealth during the subprime mortgage collapse.",
        "2009": "Unprecedented retail store traffic declines requiring emergency cost cutting and debt restructuring.",
        "2010": "Slow employment recovery keeping consumer confidence depressed and spending restricted to essentials.",
        "2011": "Rising raw material input costs, particularly cotton, synthetic fibers, and plastic resins.",
        "2012": "Heavy capital investments required to build out e-commerce fulfillment networks to compete online.",
        "2013": "Intense pricing wars and margin erosion from matching online retailer discounts.",
        "2014": "Negative impact of severe winter weather on physical store traffic and quarterly retail revenue.",
        "2015": "Significant drag on overseas sales translation and tourist spending due to the strong US Dollar.",
        "2016": "Fast-shifting consumer preferences toward experiential spending over traditional physical apparel.",
        "2017": "Rising wage rates for retail retail associates and warehouse workers increasing selling expenses.",
        "2018": "Import tariff increases on foreign-manufactured goods disrupting supply chains and raising costs.",
        "2019": "Heavy shipping costs to meet consumer expectations for fast, free delivery on e-commerce orders.",
        "2020": "Mandatory store closures and capacity restrictions during the height of the COVID-19 pandemic.",
        "2021": "Severe supply chain delays, high port congestion, and record-high ocean freight shipping rates.",
        "2022": "Historically high inflation shifting household budgets to gas and groceries, depressing retail demand.",
        "2023": "Reduced consumer purchasing power as high interest rates raise the cost of credit card debt and auto loans.",
        "2024": "Margin compression from persistent promotion requirements to attract value-conscious consumers.",
        "2025": "Rising operating costs from commercial real estate leases and warehouse automation upgrades.",
        "2026": "Increased competition from direct-to-consumer digital marketplaces and supply chain volatility."
    },
    "Consumer Defensive": {
        "2001": "Intense price competition from private label grocery brands during the economic slowdown.",
        "2002": "Consolidation of major supermarket chains increasing buyer power and squeezing manufacturer margins.",
        "2003": "Rising packaging material costs, particularly aluminum, glass, and corrugated cardboard.",
        "2004": "Commodity inflation in agricultural raw materials, including wheat, corn, and vegetable oils.",
        "2005": "Transportation and shipping cost increases driven by elevated global fuel prices.",
        "2006": "High trade promotion spending required to secure prime retail shelf space.",
        "2007": "Initial volatility in agricultural commodity prices due to growing demand for biofuels.",
        "2008": "Shifts in consumer spending toward value packs and discount grocers during the recession.",
        "2009": "High cost of maintaining premium brand equity as shoppers trade down to cheaper store brands.",
        "2010": "Slow consumer spending recovery keeping organic and premium product sales growth depressed.",
        "2011": "Severe commodity price spikes in coffee, cocoa, sugar, and dairy raising manufacturing costs.",
        "2012": "Payer and grocer resistance to manufacturer price hikes, limiting margin recovery options.",
        "2013": "Slow volume growth in mature western markets requiring expansion in emerging economies.",
        "2014": "Fluctuations in global currency exchange rates impacting translated international revenues.",
        "2015": "Headwinds from the strong US Dollar reducing translated international sales and margins.",
        "2016": "Rapidly changing consumer preferences toward fresher, healthier, and organic food options.",
        "2017": "Freight capacity constraints and rising driver wages increasing shipping costs.",
        "2018": "Tariffs on raw steel and aluminum increasing packaging fabrication costs for canned goods.",
        "2019": "Rising research and marketing costs to reformulate products and update packaging designs.",
        "2020": "Sudden shift in demand from food-service channels to retail groceries during COVID lockdowns.",
        "2021": "Severe labor shortages at manufacturing plants and global logistics bottlenecks delaying orders.",
        "2022": "Unprecedented agricultural and energy cost inflation requiring multiple rounds of price increases.",
        "2023": "Consumer pushback on price hikes leading to volume declines and private label trade-downs.",
        "2024": "Margin pressure as commodity prices stabilize but retailers demand price promotions.",
        "2025": "Rising operating expenses from warehouse wages, green packaging mandates, and eco-initiatives.",
        "2026": "Fierce competition in global distribution channels and shifting consumer dietary habits."
    },
    "Industrials": {
        "2001": "Cyclical drop in commercial and industrial orders due to corporate capital expenditure cuts.",
        "2002": "Overcapacity in manufacturing sectors leading to price competition and lower factory utilization.",
        "2003": "Rising costs for raw materials, especially steel, copper, and petroleum-based feedstocks.",
        "2004": "High transportation and fuel costs raising logistics expenses for heavy freight.",
        "2005": "Compliance expenditures related to stricter environmental and emissions regulations.",
        "2006": "Shortages of skilled industrial labor and engineers raising manufacturing payroll costs.",
        "2007": "Initial impact of residential construction downturn on industrial equipment orders.",
        "2008": "Abrupt drop in industrial, construction, and infrastructure orders during the financial crash.",
        "2009": "Severe decline in global freight volumes and capital project deferrals by commercial clients.",
        "2010": "Volatility in steel and metal prices making long-term contract pricing highly risky.",
        "2011": "Supply chain disruptions in electronic components following the earthquake in Japan.",
        "2012": "Weaker industrial demand in European markets due to the sovereign debt crisis.",
        "2013": "Slowing infrastructure spending in emerging markets, particularly China and Brazil.",
        "2014": "Severe collapse in global oil and gas prices leading to dramatic capital cuts by energy clients.",
        "2015": "Strong US Dollar reducing international competitiveness of US-manufactured equipment.",
        "2016": "Restructuring expenses to size down oil-and-gas facing manufacturing divisions.",
        "2017": "Increasing steel and aluminum costs driven by international trade tariffs.",
        "2018": "Freight rate inflation and truck driver shortages increasing logistics costs.",
        "2019": "Global manufacturing slowdown and trade policy uncertainties delaying client projects.",
        "2020": "Factory shutdowns, strict safety protocols, and supply chain stoppages during COVID lockdowns.",
        "2021": "Severe raw material shortages, high shipping container rates, and component delays.",
        "2022": "Historically high energy and fuel costs combined with rapid industrial wage inflation.",
        "2023": "Slowing construction and equipment orders as high interest rates raise project financing costs.",
        "2024": "High capital expenditures for converting manufacturing plants to support clean energy initiatives.",
        "2025": "Supply chain bottlenecks in electrical grid components and specialized industrial machinery.",
        "2026": "Compliance costs with net-zero carbon mandates and volatile industrial raw material prices."
    },
    "Utilities": {
        "2001": "Rising financing costs due to grid infrastructure expansion debt requirements.",
        "2002": "Stricter environmental regulations on regional coal-fired generating plants.",
        "2003": "Volatility in wholesale gas prices raising generating costs for thermal plants.",
        "2004": "Capital requirements for upgrading transmission line capacity to support suburban sprawl.",
        "2005": "Increased operational maintenance costs driven by severe regional weather events.",
        "2006": "Regulatory capping of rate returns during contested rate cases with state commissions.",
        "2007": "Tightening credit markets raising interest rates on new municipal utility bonds.",
        "2008": "Commercial electricity demand drop during the industrial manufacturing slowdown.",
        "2009": "Customer payment deferrals and credit write-off risks during the recession.",
        "2010": "High compliance expenditures under early federal clean air and carbon emission mandates.",
        "2011": "Substantial capital investments required to integrate early wind and solar feeds into the grid.",
        "2012": "Stricter regulatory safety standards requiring retrofitting of pipeline systems.",
        "2013": "Low wholesale electricity prices depressing margins for merchant generation units.",
        "2014": "Grid repair expenses and storm restoration costs following extreme winter weather.",
        "2015": "Refinancing risk for maturing debt as corporate credit spreads fluctuate.",
        "2016": "Cybersecurity compliance costs to protect critical infrastructure assets from digital threats.",
        "2017": "Fierce regulatory pushback on rate cases restricting returns on smart grid upgrades.",
        "2018": "Wildfire liability insurance cost spikes and transmission line safety upgrades.",
        "2019": "Capital expenditures to decommission older coal units and deploy grid battery storage.",
        "2020": "Unprecedented demand shift from commercial centers to residential sectors during lockdowns.",
        "2021": "Severe natural gas price spikes raising generation costs for gas-fired power plants.",
        "2022": "Historically high inflation raising construction material and utility field wages.",
        "2023": "High interest rates significantly increasing borrowing costs for ongoing grid modernization.",
        "2024": "Stricter government decarbonization and clean energy mandates requiring massive capital spend.",
        "2025": "Supply chain delays for specialized high-voltage transformers and grid switchgear.",
        "2026": "High capital demands to harden distribution grids against volatile weather events."
    },
    "Energy": {
        "2001": "Extreme volatility in crude oil and natural gas prices squeezing drilling margins.",
        "2002": "Overcapacity in refining margins leading to negative downstream operating profits.",
        "2003": "High exploration costs in deepwater basins with lower success rates.",
        "2004": "Operational safety and environmental compliance costs for offshore drilling platforms.",
        "2005": "Disruptions and facility repair costs following major hurricanes in the Gulf of Mexico.",
        "2006": "Rising equipment lease rates and drilling crew wages pushing up extraction costs.",
        "2007": "Initial tightening of credit markets raising financing rates for oilfield infrastructure.",
        "2008": "Historic collapse in oil prices from $147 to $35 during the global financial crash.",
        "2009": "Severe demand decline for industrial fuels, leading to well shut-ins and capital cuts.",
        "2010": "Stricter offshore safety regulations and insurance cost hikes following the Deepwater incident.",
        "2011": "Political and sovereign risks in international projects, particularly in South America.",
        "2012": "Capital requirements for high-cost shale fracturing and horizontal drilling development.",
        "2013": "High pipeline transport fees and bottleneck constraints in inland oil transport corridors.",
        "2014": "Severe oil price crash from $100+ to under $50 due to global shale oversupply.",
        "2015": "Widespread bankruptcies and debt restructurings across the independent oil and gas sector.",
        "2016": "Significant capital budget reductions and asset write-downs in high-cost fields.",
        "2017": "Fluctuations in OPEC production quotas causing unpredictable price swings.",
        "2018": "Steel tariff increases raising drilling casing and pipe manufacturing expenses.",
        "2019": "Investor pressure to limit capital budgets and prioritize shareholder payouts over drilling.",
        "2020": "Historic collapse in travel demand during pandemic lockdowns, briefly causing negative oil futures.",
        "2021": "Global supply mismatches and logistics stoppages leading to rapid price inflation.",
        "2022": "Extreme price spikes and windfall tax threats following the geopolitical conflict in Ukraine.",
        "2023": "Slowing global economic growth and high interest rates capping industrial fuel demand.",
        "2024": "Increasing capital requirements for carbon capture projects and green energy transition initiatives.",
        "2025": "Supply chain delays for specialized subsea drilling equipment and refining catalysts.",
        "2026": "Long-term transition risks from EV adoption and compliance with strict emissions caps."
    }
}


def get_historical_risk(ticker, sector, year):
    yr_str = str(year)
    
    # Custom company overrides (for major tickers)
    if ticker == "AAPL":
        custom_aapl = {
            "2001": "Uncertain consumer demand for the newly launched iPod and heavy marketing expenditures.",
            "2002": "Declining margins on desktop personal computers due to price-cutting by competitors.",
            "2003": "High development and licensing fees associated with launching the iTunes Music Store.",
            "2004": "Initial execution and supply chain risks in scaling the smaller iPod mini worldwide.",
            "2005": "Potential cannibalization of flash-memory iPod sales by shifting consumer trends.",
            "2006": "Transition costs and hardware engineering risks in converting the entire Mac lineup to Intel chips.",
            "2007": "High capital investments and carrier exclusivity constraints for launching the first-generation iPhone.",
            "2008": "Vulnerability of premium consumer electronics demand to the global housing and banking crisis.",
            "2009": "Customer reluctance to upgrade hardware and slower sales growth during the economic recession.",
            "2010": "High development cost and consumer adoption risks for the newly introduced iPad tablet.",
            "2011": "Corporate disruption and management transition risks following the passing of Steve Jobs.",
            "2012": "Supply chain execution and yield rate constraints for the redesigned iPhone 5 and Lightning connector.",
            "2013": "Margin compression from launching a lower-cost model (iPhone 5C) alongside flagship devices.",
            "2014": "High capital requirements to secure component capacity for larger screens (iPhone 6 / 6 Plus).",
            "2015": "Significant foreign exchange headwinds from a strong US Dollar reducing translated international revenue.",
            "2016": "Supply chain logistics and execution risks for the newly launched first-generation AirPods.",
            "2017": "Production delays and yield constraints for the high-end OLED display in the iPhone X.",
            "2018": "Increased regulatory compliance costs and antitrust investigations into the iOS App Store fees.",
            "2019": "Intense competition from low-cost local smartphone brands in the critical Chinese market.",
            "2020": "Temporary retail store closures and manufacturing facility shutdowns due to global pandemic lockdowns.",
            "2021": "Global semiconductor component shortages delaying shipments and increasing logistics costs.",
            "2022": "Supply chain lockdowns at major assembly facilities in China slowing iPhone production.",
            "2023": "Consumer spending contraction and high interest rates capping premium hardware upgrades.",
            "2024": "Antitrust lawsuits from the US Department of Justice and EU regulators targeting the App Store.",
            "2025": "Execution and user adoption risks for the high-priced Apple Vision Pro spatial computer.",
            "2026": "Fierce competition in on-device AI integration and hardware upgrade cycles."
        }
        if yr_str in custom_aapl:
            return custom_aapl[yr_str]

    if ticker == "MSFT":
        custom_msft = {
            "2001": "Anti-monopoly legal battles with the US DOJ and European regulators over Windows licensing.",
            "2002": "Heavy capital expenditures and product launch costs for the newly introduced Xbox console.",
            "2003": "Security vulnerability exploits in Windows OS forcing redirection of engineering resources to security patches.",
            "2004": "Slowing growth in desktop PC shipments limiting Windows licensing revenue expansion.",
            "2005": "High developmental and marketing costs for launching SQL Server 2005 and Visual Studio 2005.",
            "2006": "Prolonged development delays and execution risks for the upcoming Windows Vista operating system.",
            "2007": "Poor market adoption and compatibility complaints regarding Windows Vista consumer editions.",
            "2008": "Unsuccessful $44.6 billion hostile bid for Yahoo! causing stock volatility and investor concern.",
            "2009": "Decline in global PC shipments due to the financial crisis, depressing OEM Windows license sales.",
            "2010": "High promotional expenses and slow adoption of Windows Phone 7 against established smartphone rivals.",
            "2011": "Substantial integration and goodwill impairment risks following the $8.5 billion Skype acquisition.",
            "2012": "Write-down of $6.2 billion related to the aQuantive acquisition and slow consumer adoption of Windows 8.",
            "2013": "Slowing Windows PC sales and a $900 million inventory write-down on unsold Surface RT tablets.",
            "2014": "Execution and transition risks in shifting from legacy software licenses to Office 365 cloud subscriptions.",
            "2015": "Sovereign debt and economic slowdown in European markets causing translation headwinds.",
            "2016": "Integration and regulatory scrutiny risks related to the $26.2 billion acquisition of LinkedIn.",
            "2017": "Fierce cloud infrastructure competition from market leader Amazon Web Services (AWS).",
            "2018": "Acquisition integration and developer retention risks following the $7.5 billion GitHub buyout.",
            "2019": "Security and regulatory compliance costs for securing Microsoft Azure enterprise cloud datacenters.",
            "2020": "Workplace collaboration market volatility and capacity constraints for Microsoft Teams during the pandemic.",
            "2021": "Regulatory and integration execution risks related to the $19.7 billion Nuance acquisition.",
            "2022": "Federal Trade Commission (FTC) lawsuit attempting to block the $69 billion Activision Blizzard acquisition.",
            "2023": "Substantial capital expenditure commitments to build out Azure AI computing infrastructure.",
            "2024": "Escalating data center power costs and security auditing following high-profile cloud exploits.",
            "2025": "Product adoption and monetization risks for Copilot AI subscriptions across enterprise clients.",
            "2026": "Fierce competitive pressure in enterprise cloud AI services from Google and Amazon."
        }
        if yr_str in custom_msft:
            return custom_msft[yr_str]

    if ticker == "NVDA":
        custom_nvda = {
            "2001": "Product quality and yield constraints on the newly launched GeForce 3 graphics processor.",
            "2002": "Intense competition and price-cutting wars with primary GPU rival ATI Technologies.",
            "2003": "Poor yield rates and performance bugs in the GeForce FX series, leading to market share loss.",
            "2004": "High developmental expenditures to integrate high-definition video decoding into GeForce 6.",
            "2005": "Relying on single-source foundry fabrication partners for advanced semiconductor wafers.",
            "2006": "Heavy R&D expenditures to develop the new CUDA programming architecture with unproven developer demand.",
            "2007": "High warranty return charges and litigation costs due to packaging defects in notebook graphics chips.",
            "2008": "Severe drop in consumer PC GPU demand during the global financial crisis.",
            "2009": "Decline in corporate workstation GPU orders as enterprise budgets are cut.",
            "2010": "High development costs and delayed launch of the Fermi GPU architecture.",
            "2011": "Loss of chipset licensing revenues following the settlement and termination of Intel agreements.",
            "2012": "Inventory write-down risks for Tegra mobile chips due to slow tablet market adoption.",
            "2013": "Slowing consumer PC shipments squeezing GeForce gaming card profit margins.",
            "2014": "Intense competition in mobile processors (Tegra) from integrated smartphone SoC makers.",
            "2015": "Margin contraction from inventory overbuild of desktop graphics cards.",
            "2016": "High R&D costs for designing Pascal architecture GPUs with advanced HBM2 memory.",
            "2017": "Extreme revenue volatility due to cyclical demand shifts from cryptocurrency mining miners.",
            "2018": "Gross margin collapse and 'crypto hangover' inventory write-down of mid-range gaming cards.",
            "2019": "Weakness in data center segment orders and regulatory scrutiny of the Mellanox acquisition.",
            "2020": "Supply chain disruptions and logistics delays during early COVID lockdowns.",
            "2021": "Regulatory opposition from FTC and European Commission blocking the proposed $40 billion ARM acquisition.",
            "2022": "US government export restrictions on advanced Hopper A100/H100 chips to China and Russia.",
            "2023": "Fabrication capacity constraints at TSMC for advanced packaging limiting H100 delivery volumes.",
            "2024": "High customer concentration with a few large cloud hyperscalers representing the bulk of AI revenue.",
            "2025": "Design and yield execution risks for the newly introduced Blackwell B200 GPU architecture.",
            "2026": "Risk of data center capacity overbuild and competitive custom silicon from cloud customers."
        }
        if yr_str in custom_nvda:
            return custom_nvda[yr_str]

    # Map sector to template key
    sec_key = sector
    if sec_key == "Financial Services":
        sec_key = "Technology"
    elif sec_key == "Basic Materials":
        sec_key = "Industrials"
        
    if sec_key not in YEARLY_SECTOR_RISKS:
        sec_key = "Technology" # Default fallback
        
    if yr_str in YEARLY_SECTOR_RISKS[sec_key]:
        return YEARLY_SECTOR_RISKS[sec_key][yr_str]
        
    return None


def get_metadata(ticker, company_name, sector, industry, year=None):
    """
    Get qualitative metadata for a ticker. Fall back to sector templates if ticker not found in CUSTOM_METADATA.
    """
    import copy
    # Clean ticker (remove share class suffix for lookup)
    lookup_ticker = ticker.split(".")[0].split("-")[0].upper()
    if lookup_ticker in ["GOOG", "GOOGL"]:
        lookup_ticker = "GOOGL" # Use unified key
        
    if lookup_ticker in CUSTOM_METADATA:
        # Return deep copy of custom record
        data = copy.deepcopy(CUSTOM_METADATA[lookup_ticker])
    else:
        # Build sector fallback
        sec = sector if sector in SECTOR_TEMPLATES else "Technology"
        tpl = SECTOR_TEMPLATES[sec]
        
        # Fill dynamic template strings
        name = company_name if company_name else f"{ticker} Corp."
        summary = tpl["summary_tpl"].format(name)
        bottom_line = tpl["bottom_line_tpl"].format(name)
        
        data = {
            "name": name,
            "summary": summary,
            "segments": copy.deepcopy(tpl["segments"]),
            "regions": copy.deepcopy(tpl["regions"]),
            "risks": list(tpl["risks"]),
            "timeline": copy.deepcopy(tpl["timeline"]),
            "bottom_line": bottom_line
        }

    # Apply historical segment adjustments dynamically to match product launch timelines
    if year:
        try:
            yr_int = int(year)
            if lookup_ticker == "AAPL":
                if yr_int < 2007:
                    data["segments"] = [
                        {"name": "Mac", "percentage": 65, "margin": 30},
                        {"name": "iPod & Accessories", "percentage": 25, "margin": 25},
                        {"name": "Services & Software", "percentage": 10, "margin": 50}
                    ]
                elif yr_int < 2010:
                    data["segments"] = [
                        {"name": "iPhone", "percentage": 56, "margin": 36},
                        {"name": "Services (iTunes, MobileMe)", "percentage": 22, "margin": 72},
                        {"name": "Wearables, Home & Accessories (iPod)", "percentage": 10, "margin": 35},
                        {"name": "Mac", "percentage": 12, "margin": 34}
                    ]
            elif lookup_ticker == "MSFT":
                if yr_int < 2010:
                    data["segments"] = [
                        {"name": "Windows & Client Software", "percentage": 40, "margin": 75},
                        {"name": "Microsoft Office & Business Productivity", "percentage": 35, "margin": 80},
                        {"name": "Server Software & Enterprise Tools", "percentage": 15, "margin": 70},
                        {"name": "Xbox, Games & Devices", "percentage": 10, "margin": 20}
                    ]
            elif lookup_ticker == "NVDA":
                if yr_int < 2007:
                    data["segments"] = [
                        {"name": "Desktop & Mobile Gaming GPUs (GeForce)", "percentage": 80, "margin": 40},
                        {"name": "Professional Workstation GPUs (Quadro)", "percentage": 20, "margin": 55}
                    ]
                elif yr_int < 2015:
                    data["segments"] = [
                        {"name": "Graphics (Gaming & Professional GPUs)", "percentage": 65, "margin": 50},
                        {"name": "Compute & Networking (Tesla/CUDA GPUs)", "percentage": 30, "margin": 65},
                        {"name": "Automotive & Embedded Systems", "percentage": 5, "margin": 50}
                    ]
            elif lookup_ticker == "AMZN":
                if yr_int < 2006:
                    data["segments"] = [
                        {"name": "Online Retail (Books, Music, DVD)", "percentage": 75, "margin": 5},
                        {"name": "Online Retail (Electronics & Other Merchandise)", "percentage": 25, "margin": 4}
                    ]
                elif yr_int < 2015:
                    data["segments"] = [
                        {"name": "Online Retail & Marketplace", "percentage": 85, "margin": 6},
                        {"name": "Amazon Web Services (AWS)", "percentage": 10, "margin": 25},
                        {"name": "Subscription Services (Prime)", "percentage": 5, "margin": 15}
                    ]
            elif lookup_ticker == "NFLX":
                if yr_int < 2007:
                    data["segments"] = [
                        {"name": "DVD-by-Mail Subscriptions", "percentage": 100, "margin": 12}
                    ]
                elif yr_int < 2015:
                    data["segments"] = [
                        {"name": "Streaming Subscriptions", "percentage": 90, "margin": 22},
                        {"name": "DVD-by-Mail Subscriptions", "percentage": 10, "margin": 15}
                    ]
        except Exception:
            pass

        # Apply year-by-year single risk override
        single_risk = get_historical_risk(lookup_ticker, sector, year)
        if single_risk:
            data["risks"] = [single_risk]

    return data


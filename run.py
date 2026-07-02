# Impact Career Radar - Felipe Caballero
# Principle: structured sources first. LinkedIn is covered manually through alerts, not scraping.
# priority: 1 = daily, 2 = several times/week, 3 = signals/manual/newsletters
# ats: auto tries common public ATS endpoints using slug candidates.

profile:
  target_locations:
    - Colombia
    - Bogota
    - Bogotá
    - Latin America
    - LATAM
    - Remote
    - Americas
  positive_keywords:
    portfolio: 10
    venture: 9
    ventures: 9
    acceleration: 9
    accelerator: 8
    incubation: 8
    entrepreneurship: 8
    entrepreneur: 8
    enterprise support: 9
    enterprise development: 9
    business advisory: 8
    technical assistance: 8
    investment readiness: 10
    due diligence: 8
    impact investment: 10
    blended finance: 8
    social enterprise: 10
    impact measurement: 8
    climate: 8
    bioeconomy: 10
    agri-food: 10
    agrifood: 10
    agro-industrial: 9
    food systems: 9
    circular economy: 8
    regenerative: 7
    ecosystem: 6
    ecosystem building: 8
    program officer: 7
    program manager: 6
    portfolio associate: 10
    venture associate: 9
    innovation manager: 6
    business advisor: 8
    livelihoods: 7
    economic inclusion: 8
    msmes: 7
    sme: 6
  negative_keywords:
    sales: -10
    sdr: -10
    account executive: -9
    customer success: -8
    recruiter: -10
    talent acquisition: -10
    software engineer: -10
    developer: -10
    data engineer: -8
    product designer: -8
    fundraising officer: -6
    call center: -10
    intern: -5
    unpaid: -8
  minimum_score: 20

organizations:
  # Aggregators / networks that matter for this profile
  - name: ANDE - Aspen Network of Development Entrepreneurs
    priority: 1
    source_type: job_board
    url: https://andeglobal.org/careers/
    sectors: [entrepreneurship, sme, emerging markets, impact]
    notes: "Critical network for organizations supporting entrepreneurs in emerging markets. Review job board and events."

  - name: Latimpacto
    priority: 1
    source_type: job_board
    url: https://www.latimpacto.org/
    sectors: [impact investment, latam, philanthropy, colombia]
    notes: "LATAM impact investment network based in Bogotá. Monitor jobs, events, and ecosystem signals."

  - name: Impactpool
    priority: 1
    source_type: job_board
    url: https://www.impactpool.org/jobs
    sectors: [multilateral, development, social impact]
    notes: "Use for UN, FAO, IFAD, IFC-like roles instead of scraping hostile portals."

  - name: Devex
    priority: 1
    source_type: job_board
    url: https://www.devex.com/jobs
    sectors: [development, consulting, multilaterals, grants]
    notes: "Use for USAID contractors, multilaterals, NGOs, foundations."

  - name: Climatebase
    priority: 1
    source_type: job_board
    url: https://climatebase.org/jobs
    sectors: [climate, sustainability]

  - name: B Work
    priority: 2
    source_type: job_board
    url: https://www.bwork.com/
    sectors: [b corp, social enterprise, sustainability]

  - name: Idealist
    priority: 2
    source_type: job_board
    url: https://www.idealist.org/en/jobs
    sectors: [nonprofit, social impact]

  # Tier 1 direct organizations
  - name: NESsT
    priority: 1
    source_type: ats
    ats: auto
    slugs: [nesst]
    careers_url: https://www.nesst.org/careers
    sectors: [impact investment, social enterprise, colombia, bioeconomy, food systems]

  - name: Village Capital
    priority: 1
    source_type: ats
    ats: auto
    slugs: [villagecapital, village-capital, vilcap]
    careers_url: https://vilcap.com/careers
    sectors: [venture acceleration, impact investment, latam, fintech, climate]

  - name: Acumen
    priority: 1
    source_type: ats
    ats: auto
    slugs: [acumen, acumenfund]
    careers_url: https://acumen.org/careers/
    sectors: [impact investment, social enterprise, poverty]

  - name: Root Capital
    priority: 1
    source_type: ats
    ats: auto
    slugs: [rootcapital, root-capital]
    careers_url: https://rootcapital.org/about-us/careers/
    sectors: [agriculture, finance, livelihoods, climate]

  - name: TechnoServe
    priority: 1
    source_type: ats
    ats: auto
    slugs: [technoserve, techno-serve]
    careers_url: https://www.technoserve.org/careers/
    sectors: [enterprise development, agriculture, economic inclusion]

  - name: Yunus Social Business
    priority: 1
    source_type: ats
    ats: auto
    slugs: [yunussocialbusiness, yunus-social-business, ysb]
    careers_url: https://www.yunussb.com/careers
    sectors: [social enterprise, venture philanthropy, impact investment]

  - name: Ashoka
    priority: 1
    source_type: ats
    ats: auto
    slugs: [ashoka, ashokaorg]
    careers_url: https://www.ashoka.org/en-us/careers
    sectors: [social entrepreneurship, fellows, ecosystem]

  - name: Endeavor
    priority: 1
    source_type: ats
    ats: auto
    slugs: [endeavor, endeavor-global, endeavorglobal]
    careers_url: https://endeavor.org/careers/
    sectors: [entrepreneurship, scaleups, ecosystem]

  - name: New Ventures
    priority: 1
    source_type: ats
    ats: auto
    slugs: [newventures, new-ventures]
    careers_url: https://nvgroup.org/
    sectors: [impact investment, mexico, latam, acceleration]

  - name: Sistema B
    priority: 1
    source_type: ats
    ats: auto
    slugs: [sistemab, sistema-b]
    careers_url: https://www.sistemab.org/
    sectors: [b corp, sustainability, latam]

  - name: BID Lab
    priority: 1
    source_type: job_board
    url: https://www.iadb.org/en/who-we-are/careers
    sectors: [innovation, development, latam, entrepreneurship]
    notes: "Usually not direct ATS-friendly; cover via alerts, IDB careers, Devex, Impactpool."

  - name: Mercy Corps Ventures
    priority: 1
    source_type: ats
    ats: auto
    slugs: [mercycorps, mercy-corps, mercycorpsventures]
    careers_url: https://www.mercycorps.org/careers
    sectors: [venture, resilience, climate, fintech, emerging markets]

  # Conservation / nature / climate
  - name: WWF
    priority: 2
    source_type: ats
    ats: auto
    slugs: [wwf, worldwildlife, world-wildlife-fund]
    careers_url: https://www.worldwildlife.org/about/careers
    sectors: [conservation, climate, nature]

  - name: The Nature Conservancy
    priority: 2
    source_type: ats
    ats: auto
    slugs: [natureconservancy, the-nature-conservancy, tnc]
    careers_url: https://www.nature.org/en-us/about-us/careers/
    sectors: [conservation, climate, nature-based solutions]

  - name: Conservation International
    priority: 2
    source_type: ats
    ats: auto
    slugs: [conservationinternational, conservation-international]
    careers_url: https://www.conservation.org/about/careers
    sectors: [conservation, biodiversity, climate]

  - name: Rainforest Alliance
    priority: 2
    source_type: ats
    ats: auto
    slugs: [rainforestalliance, rainforest-alliance]
    careers_url: https://www.rainforest-alliance.org/careers/
    sectors: [agriculture, forests, climate, certification]

  - name: WCS - Wildlife Conservation Society
    priority: 2
    source_type: ats
    ats: auto
    slugs: [wcs, wildlife-conservation-society]
    careers_url: https://www.wcs.org/about-us/careers
    sectors: [conservation, biodiversity, territories]

  - name: Alliance Bioversity International and CIAT
    priority: 2
    source_type: ats
    ats: auto
    slugs: [alliancebioversityciat, alliance-bioversity-ciat, bioversityciat]
    careers_url: https://alliancebioversityciat.org/careers
    sectors: [agriculture, food systems, biodiversity, colombia]

  - name: CGIAR
    priority: 2
    source_type: ats
    ats: auto
    slugs: [cgiar]
    careers_url: https://www.cgiar.org/work-with-us/careers/
    sectors: [food systems, agriculture, research, climate]

  # Development contractors / enterprise development
  - name: Palladium
    priority: 2
    source_type: ats
    ats: auto
    slugs: [palladium, palladiumgroup]
    careers_url: https://thepalladiumgroup.com/careers
    sectors: [development, consulting, economic inclusion]

  - name: DAI
    priority: 2
    source_type: ats
    ats: auto
    slugs: [dai, daiglobal]
    careers_url: https://www.dai.com/careers
    sectors: [development, consulting, agriculture, enterprise]

  - name: Chemonics
    priority: 2
    source_type: ats
    ats: auto
    slugs: [chemonics, chemonicsinternational]
    careers_url: https://chemonics.com/jobs/
    sectors: [development, USAID, economic growth]

  - name: FHI 360
    priority: 2
    source_type: ats
    ats: auto
    slugs: [fhi360, fhi-360]
    careers_url: https://www.fhi360.org/careers/
    sectors: [development, economic participation, livelihoods]

  - name: SNV
    priority: 2
    source_type: ats
    ats: auto
    slugs: [snv, snvworld]
    careers_url: https://www.snv.org/careers
    sectors: [agriculture, energy, water, development]

  - name: Solidaridad Network
    priority: 2
    source_type: ats
    ats: auto
    slugs: [solidaridadnetwork, solidaridad-network]
    careers_url: https://www.solidaridadnetwork.org/careers/
    sectors: [supply chains, agriculture, sustainability]

  - name: Swisscontact
    priority: 2
    source_type: ats
    ats: auto
    slugs: [swisscontact]
    careers_url: https://www.swisscontact.org/en/careers
    sectors: [skills, enterprise development, livelihoods]

  - name: Fundación Capital
    priority: 2
    source_type: ats
    ats: auto
    slugs: [fundacioncapital, fundacion-capital]
    careers_url: https://fundacioncapital.org/
    sectors: [economic inclusion, livelihoods, digital inclusion, territories]

  # Foundations / philanthropy / impact capital
  - name: AVINA Foundation
    priority: 3
    source_type: job_board
    url: https://www.avina.net/
    sectors: [latam, sustainability, democracy, climate]

  - name: Skoll Foundation
    priority: 3
    source_type: ats
    ats: auto
    slugs: [skollfoundation, skoll-foundation]
    careers_url: https://skoll.org/about/careers/
    sectors: [social entrepreneurship, philanthropy]

  - name: Rockefeller Foundation
    priority: 3
    source_type: ats
    ats: auto
    slugs: [rockefellerfoundation, rockefeller-foundation]
    careers_url: https://www.rockefellerfoundation.org/careers/
    sectors: [philanthropy, climate, food, health]

  - name: Ford Foundation
    priority: 3
    source_type: ats
    ats: auto
    slugs: [fordfoundation, ford-foundation]
    careers_url: https://www.fordfoundation.org/careers/
    sectors: [philanthropy, social justice, livelihoods]

  - name: IKEA Foundation
    priority: 3
    source_type: job_board
    url: https://ikeafoundation.org/
    sectors: [climate, livelihoods, philanthropy]

  - name: Mastercard Foundation
    priority: 3
    source_type: ats
    ats: auto
    slugs: [mastercardfoundation, mastercard-foundation]
    careers_url: https://mastercardfdn.org/careers/
    sectors: [youth employment, agriculture, entrepreneurship]

  - name: Fundación Corona
    priority: 3
    source_type: job_board
    url: https://www.fundacioncorona.org/
    sectors: [employment, education, social innovation, colombia]

  - name: Fundación Bolívar Davivienda
    priority: 3
    source_type: job_board
    url: https://www.fundacionbolivardavivienda.org/
    sectors: [social innovation, entrepreneurship, colombia]

  - name: Fundación Santo Domingo
    priority: 3
    source_type: job_board
    url: https://www.fundacionsantodomingo.org/
    sectors: [social development, entrepreneurship, colombia]

  # Climate tech / acceleration
  - name: Elemental Excelerator
    priority: 2
    source_type: ats
    ats: auto
    slugs: [elementalexcelerator, elemental-excelerator]
    careers_url: https://elementalexcelerator.com/careers/
    sectors: [climate tech, venture, acceleration]

  - name: Third Derivative
    priority: 2
    source_type: ats
    ats: auto
    slugs: [thirdderivative, third-derivative, rmi]
    careers_url: https://www.third-derivative.org/careers
    sectors: [climate tech, accelerator, venture]

  - name: Breakthrough Energy
    priority: 2
    source_type: ats
    ats: auto
    slugs: [breakthroughenergy, breakthrough-energy]
    careers_url: https://breakthroughenergy.org/careers/
    sectors: [climate, innovation, energy]

  - name: Cleantech Group
    priority: 3
    source_type: ats
    ats: auto
    slugs: [cleantechgroup, cleantech-group]
    careers_url: https://www.cleantech.com/careers/
    sectors: [cleantech, innovation, climate]

  # Colombia/local ecosystem: do not scrape aggressively; use alerts/manual review
  - name: Connect Bogotá Región
    priority: 3
    source_type: manual
    url: https://connectbogota.org/
    sectors: [innovation, entrepreneurship, colombia]

  - name: Biointropic
    priority: 3
    source_type: manual
    url: https://biointropic.com/
    sectors: [bioeconomy, colombia, innovation]

  - name: iNNpulsa Colombia
    priority: 3
    source_type: manual
    url: https://www.innpulsacolombia.com/
    sectors: [entrepreneurship, innovation, colombia]

  - name: Cámara de Comercio de Bogotá
    priority: 3
    source_type: manual
    url: https://www.ccb.org.co/
    sectors: [entrepreneurship, colombia, business development]

  - name: Ruta N
    priority: 3
    source_type: manual
    url: https://www.rutanmedellin.org/
    sectors: [innovation, medellin, entrepreneurship]

  - name: ProColombia
    priority: 3
    source_type: manual
    url: https://procolombia.co/
    sectors: [exports, investment, colombia]

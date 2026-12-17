// Everything personal about the site lives here, so you can edit it in one place.
export const SITE = {
  name: 'Rayene Knani',
  handle: 'Rayene9052',
  title: 'Rayene Knani · Security Engineer & CTF Player',
  description:
    'CTF writeups, security research and engineering projects by Rayene Knani, Networks & Telecom engineering student at INSAT, CRTP, CTF player at PixelPioneers25.',
  tagline: 'AppSec · Red team (CRTP) · DevOps · Cloud',
  team: 'PixelPioneers25',
  school: 'INSAT',
  location: 'Sousse, Tunisia',
  lookingFor: 'Final Year Project (FYP) in cybersecurity or DevOps',
  avatar: '/images/avatar.jpg',
  github: 'https://github.com/Rayene9052',
  linkedin: 'https://www.linkedin.com/in/rayene-knani-539620268',
  hackthebox: 'https://profile.hackthebox.com/profile/019d3d3e-c84b-722f-9038-ac0234111210',
  tryhackme: 'https://tryhackme.com/p/Rayene9052',
  thmRank: 'Top 1%',
  htbRank: 'Professional',
  email: 'rayene.knani@insat.ucar.tn', // leave empty to hide the mail button
};

// Certifications ("ninja licenses"), newest first.
export const CERTS = [
  {
    name: 'Certified Red Team Professional',
    short: 'CRTP',
    issuer: 'Altered Security',
    detail: 'Attacking & Defending Active Directory lab',
    date: 'Oct 2026',
    color: 'var(--red)',
    review: '/reviews/crtp/',
  },
  {
    name: 'Certified Cyber Security Analyst',
    short: 'C3SA',
    issuer: 'CyberWarFare Labs',
    detail: 'Hands-on cyber security analyst certification',
    date: 'Oct 2026',
    color: 'var(--purple)',
  },
  {
    name: 'AWS Certified Solutions Architect – Associate',
    short: 'SAA-C03',
    issuer: 'Amazon Web Services',
    detail: 'Designing resilient, secure and cost-optimized AWS architectures',
    date: 'Nov 2026',
    color: 'var(--gold)',
  },
  {
    name: 'AWS Certified Cloud Practitioner',
    short: 'CLF-C02',
    issuer: 'Amazon Web Services',
    detail: 'Cloud concepts, security, billing and core AWS services',
    date: 'Sep 2026',
    color: 'var(--orange)',
  },
  {
    name: 'CCNA: Enterprise Networking, Security & Automation',
    short: 'ENSA',
    issuer: 'Cisco Networking Academy',
    detail: 'CCNA course 3',
    color: 'var(--water)',
  },
  {
    name: 'CCNA: Switching, Routing & Wireless Essentials',
    short: 'SRWE',
    issuer: 'Cisco Networking Academy',
    detail: 'CCNA course 2',
    date: 'Jun 2024',
    color: 'var(--water)',
  },
  {
    name: 'CCNA: Introduction to Networks',
    short: 'ITN',
    issuer: 'Cisco Networking Academy',
    detail: 'CCNA course 1',
    date: 'Jun 2024',
    color: 'var(--water)',
  },
];

export const EXPERIENCE = [
  {
    company: 'No Breach',
    role: 'Application Security Engineer · Intern',
    date: 'Jul – Aug 2026',
    place: 'Tunis',
    points: [
      'Built an internal AppSec platform for vulnerability detection and secure code validation in web apps and APIs.',
      'Designed custom DAST rules and implemented SAST checks for common vulnerability classes.',
      'Implemented OWASP Top 10 assessment workflows with evidence collection and remediation validation.',
    ],
    link: '/projects/nobreach-appsec-rulesmith/',
  },
  {
    company: 'ContinuousNet',
    role: 'DevOps · Intern',
    date: 'Jul – Sep 2025',
    place: 'Sousse',
    points: [
      'Set up a GitLab CI/CD pipeline for a React Native mobile application.',
      'Automated build and continuous integration with GitLab CI/CD.',
    ],
  },
  {
    company: 'OneTech Business Solutions',
    role: 'Network & Security Administrator · Intern',
    date: 'Jul – Aug 2024',
    place: 'Charguia 2, Tunis',
    points: [
      'Configured and optimized FortiGate equipment.',
      'Implemented secure interconnections between datacenter and campus architectures.',
    ],
  },
];

export const EDUCATION = [
  {
    school: 'National Institute of Applied Sciences and Technology (INSAT)',
    degree: 'Engineering degree, Networks & Telecommunications (RT)',
    date: '2022 – present',
  },
  {
    school: 'Ali Bourguiba High School, Kalaa Kebira',
    degree: 'Scientific Baccalaureate, Mathematics',
    date: '2022',
  },
];

// The "jutsu arsenal" on the home and profile pages. Each one maps to a chakra nature.
export const JUTSU = [
  {
    nature: 'Fire',
    kanji: '火',
    name: 'Web Exploitation & AppSec',
    color: 'var(--fire)',
    items: ['OWASP Top 10', 'SAST / DAST', 'Burp Suite', 'SSTI', 'SQLi / NoSQLi', 'SSRF', 'Race conditions'],
  },
  {
    nature: 'Lightning',
    kanji: '雷',
    name: 'Red Team & Offensive',
    color: 'var(--lightning)',
    items: ['Active Directory (CRTP)', 'Windows security', 'Metasploit', 'CTF crypto', 'Reverse engineering'],
  },
  {
    nature: 'Wind',
    kanji: '風',
    name: 'Blue Team & Detection',
    color: 'var(--wind)',
    items: ['SIEM (ELK)', 'Sigma rules', 'Sysmon', 'EDR', 'Wireshark'],
  },
  {
    nature: 'Water',
    kanji: '水',
    name: 'DevOps',
    color: 'var(--water)',
    items: ['Docker', 'Kubernetes', 'GitLab CI/CD', 'Grafana', 'Git', 'Linux'],
  },
  {
    nature: 'Earth',
    kanji: '土',
    name: 'Cloud & Networking',
    color: 'var(--earth)',
    items: ['AWS (SAA-C03)', 'Serverless', 'FortiGate', 'CCNA', 'GNS3 / EVE-NG', 'Packet Tracer'],
  },
  {
    nature: 'Yin–Yang',
    kanji: '陰陽',
    name: 'Engineering',
    color: 'var(--yinyang)',
    items: ['Python', 'C / C++', 'Java', 'React / Next.js', 'Node.js / NestJS', 'Angular', 'Spring Boot', 'Symfony', 'MySQL / PostgreSQL'],
  },
];

// CTF results ("Bingo Book"), newest first. `rank` is the team placement; leave it out for events I organized.
// Years for older events are approximate (from LinkedIn post dates).
export const CTF_RESULTS = [
  { event: 'MENA Securinets CTF Finals', year: 2026, pending: true, team: 'PixelPioneers25', organizer: 'Securinets', note: 'Result to come' },
  { event: 'MENA Securinets CTF Quals', year: 2026, rank: 11, team: 'PixelPioneers25', organizer: 'Securinets', note: 'Qualified for the finals' },
  { event: 'UNINTENDED CTF 2.0', year: 2026, rank: 2, team: 'PixelPioneers25' },
  { event: 'Click2Trace CTF', year: 2026, rank: 2, team: 'PixelPioneers25', points: 24840, organizer: '0TR4C3 × 0_clicks' },
  { event: 'Securicon CTF Finals', year: 2026, rank: 1, team: '0_2_H (Zero to Hero)', organizer: 'Securinets ISI × Securinets ISET Zaghouan', note: 'Scenario-based finals, after also winning the Jeopardy qualifiers' },
  { event: 'CyberSummit 4.0 CTF', year: 2026, rank: 2, team: 'PixelPioneers25', points: 18592, organizer: 'CyberTrace ISSATSo × CyberTrace ESPITA', note: 'Mainly web, plus crypto and misc' },
  { event: 'Pioneers25 CTF', year: 2026, team: 'PixelPioneers25', organizer: 'PixelPioneers25 × SecuriNets ISTIC', note: 'Organized: 346 players, 173 teams, 73 challenges. I wrote the web category', link: '/writeups/pioneers25-web-challenges/' },
  { event: 'Mangekyo Local CTF', year: 2026, team: 'PixelPioneers25', organizer: 'SecuriNets ISTIC', note: 'Challenge author: I wrote the web category, 11 challenges from warmup to SSRF', link: '/writeups/mangekyo-local-ctf/' },
  { event: 'DarkNets CTF 3.0', year: 2025, rank: 3, team: 'PixelPioneers25', organizer: 'SecuriNets ENSIT' },
  { event: 'Unbreaking News Hackathon 2025', year: 2025, rank: 2, team: 'PixelPioneers25', organizer: 'Securinets × INSAT Press Club', note: 'Built Histified, a media verification platform', link: '/projects/histified/' },
  { event: 'Cat The Flag CTF', year: 2025, rank: 1, team: 'PixelPioneers25', organizer: 'Securinets ENIT' },
  { event: 'OSINT CTF', year: 2025, rank: 2, team: 'PixelPioneers25', organizer: 'Securinets ISET Zaghouan' },
  { event: 'CyberSphere Congress · Advanced CTF', year: 2025, rank: 7, team: 'PixelPioneers25', organizer: 'Securinets × Engineers Spark ISET\'COM', note: 'Also played the HackBack' },
  { event: 'FL1TZ CTF', year: 2025, rank: 2, team: 'PixelPioneers25', points: 14497, organizer: 'Securinets', note: 'Out of 117 teams. As captain I scored 6,464 points in crypto, web, pwn and misc', link: '/writeups/fl1tz-ctf/' },
  { event: 'DarkNets CTF 2.0', year: 2025, rank: 1, team: 'PixelPioneers25', points: 30820, organizer: 'SecuriNets ENSIT', note: '74 challenges solved. As captain I focused on web, stego, forensics and crypto' },
  { event: 'SparkCTF 2025', year: 2025, rank: 10, team: 'PixelPioneers25', points: 5054, organizer: 'Engineers Spark Community' },
  { event: 'Darkest Hour CTF 2.0', year: 2025, team: 'PixelPioneers25', organizer: 'Securinets', note: 'Published team writeups across six categories', link: '/writeups/darkest-hour-ctf/' },
  { event: 'Securinets ISET Zaghouan CTF', year: 2025, rank: 2, team: 'PixelPioneers25', points: 14030, organizer: 'Securinets ISET Zaghouan' },
  { event: 'Securinets INSAT Local CTF', year: 2025, rank: 3, team: 'PixelPioneers25', points: 5785, organizer: 'Securinets INSAT' },
  { event: 'Friendly Beginner CTF', year: 2025, rank: 8, team: 'PixelPioneers25', points: 6100, organizer: 'SecuriNets ISI' },
];

// Hack The Box machines I've owned (from my LinkedIn posts), newest first.
export const HTB_MACHINES = [
  'Stream', 'Touch', 'Cohort', 'Bedside', 'Paperwork', 'MakeSense', 'Enigma', 'Checkpoint', 'Connected', 'DevHub', 'DevArea',
];

export const COMMUNITY = [
  { title: 'Organizer & web author · Pioneers25 CTF', text: 'Built our team\'s CTF from scratch with SecuriNets ISTIC: challenges, platform and media.' },
  { title: 'Web author · Mangekyo Local CTF', text: 'Wrote the web category for SecuriNets ISTIC\'s Naruto-themed on-site CTF.' },
  { title: 'Organizing committee · Securinets CyberCamp 5.0', text: 'Two-day AWS cloud security bootcamp at INSAT, covering blue team and red team tactics.' },
  { title: 'Captain · PixelPioneers25', text: 'Leading the team through CTFs across Tunisia.' },
];

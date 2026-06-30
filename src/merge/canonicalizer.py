COMPANY_MAP = {

    # Google
    "google": "Google",
    "google llc": "Google",
    "google india": "Google",
    "google india pvt. ltd.": "Google",

    # Microsoft
    "microsoft": "Microsoft",
    "microsoft corporation": "Microsoft",
    "microsoft india": "Microsoft",
    "microsoft india pvt. ltd.": "Microsoft",
    "msft": "Microsoft",

    # Amazon
    "amazon": "Amazon",
    "amazon web services": "Amazon",
    "amazon india": "Amazon",
    "aws": "Amazon",

    # IBM
    "ibm": "IBM",
    "ibm india": "IBM",
    "international business machines": "IBM",

    # Tata Consultancy Services
    "tcs": "TCS",
    "tata consultancy services": "TCS",
    "tcs ltd.": "TCS",

    # Infosys
    "infosys": "Infosys",
    "infosys ltd.": "Infosys",

    # Wipro
    "wipro": "Wipro",
    "wipro ltd.": "Wipro",

    # HCL
    "hcl": "HCLTech",
    "hcl technologies": "HCLTech",

    # Tech Mahindra
    "tech mahindra": "Tech Mahindra",
    "tech mahindra ltd": "Tech Mahindra",

    # Accenture
    "accenture": "Accenture",
    "accenture india": "Accenture",

    # Cognizant
    "cognizant": "Cognizant",
    "cts": "Cognizant",

    # Capgemini
    "capgemini": "Capgemini",

    # Deloitte
    "deloitte": "Deloitte",

    # Oracle
    "oracle": "Oracle",

    # SAP
    "sap": "SAP"
}


TITLE_MAP = {

    "sw engineer": "Software Engineer",
    "software engg": "Software Engineer",
    "software engineer": "Software Engineer",

    "sr. sw engineer": "Senior Software Engineer",
    "sr sw engineer": "Senior Software Engineer",
    "sr software engineer": "Senior Software Engineer",
    "senior software engineer": "Senior Software Engineer",

    "lead developer": "Lead Developer",

    "frontend developer": "Frontend Engineer",
    "backend developer": "Backend Engineer",

    "full stack developer": "Full Stack Developer",

    "software developer": "Software Developer",

    "developer": "Software Developer",

    "sde": "Software Engineer",
    "sde i": "Software Engineer I",
    "sde ii": "Software Engineer II",
    "sde iii": "Software Engineer III",

    "tech lead": "Technical Lead",
    "technical lead": "Technical Lead",

    "engineering manager": "Engineering Manager",

    "architect": "Software Architect"
}


def canonical_company(name):

    if not name:
        return None

    key = name.strip().lower()

    return COMPANY_MAP.get(key, name.strip())


def canonical_title(title):

    if not title:
        return None

    key = title.strip().lower()

    return TITLE_MAP.get(key, title.strip())
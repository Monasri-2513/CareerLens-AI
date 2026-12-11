
import re


# Each skill has one standard name and possible alternative names.
# This helps identify skills even when resumes use different wording.

SKILL_DATABASE = {
    # Programming and development
    "Python": ["Python"],
    "Java": ["Java"],
    "C": ["C"],
    "C++": ["C++"],
    "C#": ["C#"],
    "JavaScript": ["JavaScript", "JS"],
    "TypeScript": ["TypeScript"],
    "HTML": ["HTML"],
    "CSS": ["CSS"],
    "React": ["React", "React.js"],
    "Node.js": ["Node.js", "Node"],
    "Express.js": ["Express.js", "Express"],
    "MongoDB": ["MongoDB"],
    "MySQL": ["MySQL"],
    "PostgreSQL": ["PostgreSQL"],
    "SQL": ["SQL"],
    "Flask": ["Flask"],
    "Django": ["Django"],
    "FastAPI": ["FastAPI"],

    # AI and data
    "Machine Learning": ["Machine Learning", "ML"],
    "Deep Learning": ["Deep Learning"],
    "Natural Language Processing": ["Natural Language Processing", "NLP"],
    "Generative AI": ["Generative AI", "GenAI"],
    "Large Language Models": ["Large Language Models", "LLM", "LLMs"],
    "Prompt Engineering": ["Prompt Engineering"],
    "TensorFlow": ["TensorFlow"],
    "PyTorch": ["PyTorch"],
    "Scikit-learn": ["Scikit-learn", "Sklearn"],
    "Pandas": ["Pandas"],
    "NumPy": ["NumPy"],
    "Data Structures": ["Data Structures"],
    "Algorithms": ["Algorithms"],
    "Data Analysis": ["Data Analysis", "Data Analytics"],
    "Power BI": ["Power BI"],
    "Tableau": ["Tableau"],

    # Cloud and tools
    "AWS": ["AWS", "Amazon Web Services"],
    "Azure": ["Azure", "Microsoft Azure"],
    "Google Cloud": ["Google Cloud", "GCP"],
    "Docker": ["Docker"],
    "Kubernetes": ["Kubernetes"],
    "Git": ["Git"],
    "GitHub": ["GitHub"],
    "REST API": ["REST API", "REST APIs", "RESTful API"],
    "Postman": ["Postman"],
    "Linux": ["Linux"],
    "OOP": ["OOP", "Object Oriented Programming"],
    "Cybersecurity": ["Cybersecurity"],
    "Software Testing": ["Software Testing"],
    "Selenium": ["Selenium"],
    "Agile": ["Agile"],

    # CRM and customer success
    "Customer Success": ["Customer Success"],
    "Customer Relationship Management": ["Customer Relationship Management", "CRM"],
    "Salesforce": ["Salesforce"],
    "HubSpot": ["HubSpot"],
    "NetSuite": ["NetSuite"],
    "Gainsight": ["Gainsight"],
    "Totango": ["Totango"],
    "Zendesk": ["Zendesk"],
    "Intercom": ["Intercom"],
    "Mailchimp": ["Mailchimp"],
    "SimilarWeb": ["SimilarWeb"],

    # Business and account management
    "Account Management": ["Account Management", "Account Manager"],
    "Relationship Management": ["Relationship Management"],
    "Customer Retention": ["Customer Retention", "Client Retention"],
    "Customer Onboarding": ["Customer Onboarding", "Client Onboarding"],
    "Customer Engagement": ["Customer Engagement"],
    "Customer Experience": ["Customer Experience", "CX"],
    "Client Communication": ["Client Communication"],
    "Stakeholder Management": ["Stakeholder Management"],
    "Renewals": ["Renewals", "Contract Renewals"],
    "Upselling": ["Upselling", "Up-selling"],
    "Cross-selling": ["Cross-selling", "Cross Selling"],
    "Negotiation": ["Negotiation", "Negotiations"],
    "Presentation": ["Presentation", "Presentations"],
    "Communication": ["Communication", "Communications"],
    "Research": ["Research"],
    "Problem Solving": ["Problem Solving"],
    "Project Management": ["Project Management"],
    "Cross-functional Collaboration": ["Cross-functional Collaboration", "Cross Functional Collaboration"],

    # SaaS and marketing analytics
    "SaaS": ["SaaS", "Software as a Service"],
    "ARR": ["ARR", "Annual Recurring Revenue"],
    "MRR": ["MRR", "Monthly Recurring Revenue"],
    "GRR": ["GRR", "Gross Revenue Retention"],
    "NRR": ["NRR", "Net Revenue Retention"],
    "CLV": ["CLV", "Customer Lifetime Value", "LTV"],
    "CAC": ["CAC", "Customer Acquisition Cost"],
    "Churn Analysis": ["Churn Analysis", "Churn Management"],
    "Google Analytics 4": ["Google Analytics 4", "GA4"],
    "Jira": ["Jira"],
    "Excel": ["Excel", "Microsoft Excel", "MS Excel"],
    "SEO": ["SEO", "Search Engine Optimization"],
    "Google Ads": ["Google Ads"],
    "Meta Ads": ["Meta Ads", "Facebook Ads"],
}


def extract_skills(text):
    """
    Identify technical, business, and customer-success skills.
    Returns standard skill names without duplicate entries.
    """

    if not text or not text.strip():
        return []

    found_skills = set()

    for standard_name, aliases in SKILL_DATABASE.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text, re.IGNORECASE):
                found_skills.add(standard_name)
                break

    return sorted(found_skills, key=str.lower)


# --------------------------------------------------
# CareerLens AI - Personalized Learning Roadmap
# --------------------------------------------------


# Priority levels:
# 1 = High
# 2 = Medium
# 3 = Low

SKILL_PRIORITY = {

    # Core customer success skills
    "Account Management": 1,
    "Customer Onboarding": 1,
    "Customer Engagement": 1,
    "Communication": 1,
    "Relationship Management": 1,
    "Renewals": 1,
    "Upselling": 1,
    "Cross-selling": 1,
    "Project Management": 1,

    # SaaS business knowledge
    "SaaS": 2,
    "ARR": 2,
    "MRR": 2,
    "NRR": 2,
    "GRR": 2,
    "CAC": 2,
    "CLV": 2,

    # Data and analytics
    "Data Analysis": 2,
    "Excel": 2,
    "SQL": 2,
    "Power BI": 2,
    "Tableau": 2,
    "Google Analytics 4": 2,

    # Platforms and technologies
    "Gainsight": 3,
    "Totango": 3,
    "Zendesk": 3,
    "Intercom": 3,
    "Jira": 3,
    "REST API": 3,
    "AWS": 3
}


# Skill-specific learning recommendations

SKILL_DETAILS = {

    "Account Management": {
        "objective": "Understand account planning, stakeholder management, and enterprise client relationships.",
        "practice": "Create an account plan for a fictional enterprise customer, including goals, risks, and communication schedules.",
        "project": "Build a sample account management dashboard showing customer details, account health, and renewal dates."
    },

    "AWS": {
        "objective": "Understand cloud computing, AWS services, storage, and basic cloud infrastructure.",
        "practice": "Explore AWS concepts such as EC2, S3, and IAM. Practise with AWS documentation or its free learning resources.",
        "project": "Design a simple cloud architecture for hosting a customer management application."
    },

    "CAC": {
        "objective": "Understand Customer Acquisition Cost and how businesses calculate customer acquisition expenses.",
        "practice": "Calculate CAC using sample marketing and sales expenses and the number of acquired customers.",
        "project": "Create a spreadsheet that calculates CAC for multiple marketing campaigns."
    },

    "CLV": {
        "objective": "Understand Customer Lifetime Value and its relationship with customer retention and revenue.",
        "practice": "Calculate customer lifetime value using sample customer spending, gross margin, and retention data.",
        "project": "Build a customer lifetime value calculator using Python or Excel."
    },

    "Communication": {
        "objective": "Develop professional written, verbal, and client-facing communication skills.",
        "practice": "Practise writing customer follow-up emails and explaining a product solution in a short presentation.",
        "project": "Prepare a sample customer communication and escalation-handling portfolio."
    },

    "Cross-selling": {
        "objective": "Understand how to identify opportunities to recommend complementary products or services.",
        "practice": "Study fictional customer profiles and identify relevant complementary products.",
        "project": "Create a cross-selling recommendation plan for three different customer profiles."
    },

    "Customer Engagement": {
        "objective": "Understand customer engagement strategies, adoption, satisfaction, and interaction tracking.",
        "practice": "Create an engagement plan for a customer who has stopped using a SaaS product.",
        "project": "Design a customer engagement tracker with activity and follow-up records."
    },

    "Data Analysis": {
        "objective": "Learn how to organize, interpret, and communicate insights from business data.",
        "practice": "Analyze a sample customer dataset and identify retention and engagement trends.",
        "project": "Create a customer performance analysis report using a sample dataset."
    },

    "Customer Onboarding": {
        "objective": "Understand customer onboarding, implementation planning, and product adoption.",
        "practice": "Prepare a step-by-step onboarding checklist for a new SaaS customer.",
        "project": "Design a customer onboarding tracker with milestones and completion status."
    },

    "Excel": {
        "objective": "Learn spreadsheets, formulas, sorting, filtering, pivot tables, and charts.",
        "practice": "Use sample customer data to calculate revenue and summarize customer activity.",
        "project": "Build an Excel dashboard showing customer retention and monthly revenue."
    },

    "Gainsight": {
        "objective": "Understand customer success platforms, customer health scores, and churn-risk monitoring.",
        "practice": "Study customer health scoring concepts and design sample health indicators.",
        "project": "Create a mock customer health scorecard using spreadsheet data."
    },

    "Google Analytics 4": {
        "objective": "Understand website analytics, events, user engagement, and traffic reports.",
        "practice": "Explore GA4 learning materials and practise interpreting sample analytics reports.",
        "project": "Prepare a website performance report using sample traffic and engagement data."
    },

    "GRR": {
        "objective": "Understand Gross Revenue Retention and how it measures recurring revenue retained without expansion.",
        "practice": "Calculate GRR using sample starting revenue, churn, and contraction figures.",
        "project": "Build a GRR calculator and compare retention across multiple customer segments."
    },

    "Intercom": {
        "objective": "Understand customer messaging, support conversations, and automated customer communication.",
        "practice": "Design sample customer support conversations for onboarding and issue resolution.",
        "project": "Create a mock customer support workflow with conversation categories and response templates."
    },

    "Jira": {
        "objective": "Understand project tracking, issue management, workflows, and task organization.",
        "practice": "Create sample tasks and organize them into a project workflow.",
        "project": "Design a customer issue-tracking workflow for a SaaS support team."
    },

    "MRR": {
        "objective": "Understand Monthly Recurring Revenue and how subscription businesses track predictable revenue.",
        "practice": "Calculate MRR using sample subscription plans, new customers, upgrades, and cancellations.",
        "project": "Build an MRR tracking dashboard using Python or Excel."
    },

    "Power BI": {
        "objective": "Learn data visualization, data transformation, and interactive business dashboards.",
        "practice": "Import a sample customer dataset and create charts showing revenue and retention.",
        "project": "Build an interactive customer success dashboard in Power BI."
    },

    "Project Management": {
        "objective": "Understand project planning, task allocation, timelines, and progress monitoring.",
        "practice": "Prepare a project timeline for implementing a new SaaS product for a customer.",
        "project": "Create a project tracker with tasks, deadlines, owners, and progress status."
    },

    "Relationship Management": {
        "objective": "Learn stakeholder communication, relationship building, and customer trust management.",
        "practice": "Prepare a stakeholder communication plan for a fictional enterprise customer.",
        "project": "Create a stakeholder relationship map with communication and follow-up plans."
    },

    "Renewals": {
        "objective": "Understand subscription renewals, renewal forecasting, and churn prevention.",
        "practice": "Review sample customer accounts and identify renewal risks and retention opportunities.",
        "project": "Build a renewal tracking dashboard with contract dates and risk indicators."
    },

    "REST API": {
        "objective": "Understand HTTP methods, API endpoints, requests, responses, and JSON data.",
        "practice": "Use Postman to send GET and POST requests to a public practice API.",
        "project": "Build a small REST API for managing customer records."
    },

    "SaaS": {
        "objective": "Understand Software as a Service, subscription models, recurring revenue, and customer lifecycle.",
        "practice": "Study how a SaaS business acquires, onboards, retains, and grows customers.",
        "project": "Design a simple SaaS business model with subscription plans and customer lifecycle stages."
    },

    "SQL": {
        "objective": "Learn relational databases, SELECT queries, filtering, joins, grouping, and aggregation.",
        "practice": "Write SQL queries to retrieve customer records and calculate customer activity statistics.",
        "project": "Create a customer database and write queries to analyze customer retention and revenue."
    },

    "Tableau": {
        "objective": "Learn data visualization, charts, dashboards, and business reporting.",
        "practice": "Explore a sample dataset and create visualizations for customer and revenue trends.",
        "project": "Build a customer success dashboard in Tableau."
    },

    "Totango": {
        "objective": "Understand customer success automation, customer journeys, and health monitoring.",
        "practice": "Study customer segmentation and design a sample customer success journey.",
        "project": "Create a mock customer success journey with onboarding and retention milestones."
    },

    "Upselling": {
        "objective": "Learn how to identify customer expansion opportunities and recommend higher-value solutions.",
        "practice": "Analyze sample customer usage patterns and identify suitable upgrade opportunities.",
        "project": "Prepare an upselling strategy for three fictional SaaS customers."
    },

    "Zendesk": {
        "objective": "Understand customer support ticketing, ticket prioritization, and service workflows.",
        "practice": "Create sample support tickets and categorize them based on urgency and issue type.",
        "project": "Design a customer support ticket management workflow."
    }
}


# --------------------------------------------------
# Priority helper
# --------------------------------------------------

def get_priority(skill):

    priority_number = SKILL_PRIORITY.get(skill, 3)

    if priority_number == 1:
        return "High"

    elif priority_number == 2:
        return "Medium"

    return "Low"


# --------------------------------------------------
# Main roadmap generator
# --------------------------------------------------

def generate_learning_roadmap(missing_skills):

    if not missing_skills:

        return [
            {
                "week": "Ongoing Development",
                "skills": [],
                "priority": "Maintenance",
                "learning_objectives": [
                    "Continue improving existing skills and stay updated with industry developments."
                ],
                "practice_tasks": [
                    "Solve practical problems and review your existing project work."
                ],
                "mini_projects": [
                    "Build an advanced project combining multiple skills already present in your resume."
                ],
                "task": "No major skill gaps identified. Focus on strengthening your existing skills."
            }
        ]

    # Remove duplicate skill names.
    unique_skills = list(dict.fromkeys(missing_skills))

    # Sort skills according to priority.
    unique_skills.sort(
        key=lambda skill: (
            SKILL_PRIORITY.get(skill, 3),
            skill.lower()
        )
    )

    roadmap = []

    # Group two skills into each week.
    for index in range(0, len(unique_skills), 2):

        weekly_skills = unique_skills[index:index + 2]

        week_number = (index // 2) + 1

        learning_objectives = []
        practice_tasks = []
        mini_projects = []

        priority_numbers = []

        for skill in weekly_skills:

            details = SKILL_DETAILS.get(
                skill,
                {
                    "objective": f"Understand the fundamentals and important concepts of {skill}.",
                    "practice": f"Study practical examples and complete exercises related to {skill}.",
                    "project": f"Build a small practical project demonstrating your understanding of {skill}."
                }
            )

            learning_objectives.append(
                f"{skill}: {details['objective']}"
            )

            practice_tasks.append(
                f"{skill}: {details['practice']}"
            )

            mini_projects.append(
                f"{skill}: {details['project']}"
            )

            priority_numbers.append(
                SKILL_PRIORITY.get(skill, 3)
            )

        # Determine the overall weekly priority.
        highest_priority = min(priority_numbers)

        if highest_priority == 1:
            weekly_priority = "High"

        elif highest_priority == 2:
            weekly_priority = "Medium"

        else:
            weekly_priority = "Low"

        roadmap.append(
            {
                "week": f"Week {week_number}",
                "skills": weekly_skills,
                "priority": weekly_priority,
                "learning_objectives": learning_objectives,
                "practice_tasks": practice_tasks,
                "mini_projects": mini_projects,
                "task": "Study the objectives, complete the exercises, and build the suggested mini-projects."
            }
        )

    return roadmap

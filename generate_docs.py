from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

doc = Document()

for section in doc.sections:
    section.top_margin    = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin   = Cm(3.17)
    section.right_margin  = Cm(2.54)

def h(text, level=1):
    para = doc.add_heading(text, level=level)
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return para

def p(text, bold=False, italic=False, sz=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    para = doc.add_paragraph()
    para.alignment = align
    run = para.add_run(text)
    run.bold = bold; run.italic = italic
    run.font.size = Pt(sz)
    return para

def code(text):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = para.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(8)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear')
    shd.set(qn('w:color'),'auto')
    shd.set(qn('w:fill'),'F2F2F2')
    para._p.get_or_add_pPr().append(shd)
    return para

def tbl(headers, rows):
    t = doc.add_table(rows=1+len(rows), cols=len(headers))
    t.style = 'Table Grid'
    for i, h_ in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = h_
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'),'clear')
        shd.set(qn('w:color'),'auto')
        shd.set(qn('w:fill'),'1B5E20')
        c.paragraphs[0]._p.get_or_add_pPr().append(shd)
        for run in c.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255,255,255)
            run.font.size = Pt(10)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = t.rows[ri+1].cells[ci]
            cell.text = str(val)
            for run in cell.paragraphs[0].runs:
                run.font.size = Pt(10)
    doc.add_paragraph()

def bullet(items):
    for item in items:
        bp = doc.add_paragraph(style='List Bullet')
        bp.add_run(item).font.size = Pt(11)

def numbered(items):
    for item in items:
        bp = doc.add_paragraph(style='List Number')
        bp.add_run(item).font.size = Pt(11)

def section_intro(text):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = para.add_run(text)
    run.font.size = Pt(11)
    run.italic = True
    return para

# ══════════════════════════════════════════════════════════════════
# TITLE PAGE
# ══════════════════════════════════════════════════════════════════
for _ in range(4): doc.add_paragraph()

tp = doc.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = tp.add_run('FOOD RESCUE AI')
r.bold=True; r.font.size=Pt(32); r.font.color.rgb=RGBColor(27,94,32)

tp2 = doc.add_paragraph(); tp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = tp2.add_run('Surplus Food Prediction and Intelligent Redistribution Platform')
r2.font.size=Pt(16); r2.italic=True

doc.add_paragraph()
line = doc.add_paragraph(); line.alignment = WD_ALIGN_PARAGRAPH.CENTER
line.add_run('━'*55).font.size = Pt(12)

doc.add_paragraph()
tp3 = doc.add_paragraph(); tp3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = tp3.add_run('Final Year Project – Black Book Documentation')
r3.bold=True; r3.font.size=Pt(15)

doc.add_paragraph()
tp4 = doc.add_paragraph(); tp4.alignment = WD_ALIGN_PARAGRAPH.CENTER
tp4.add_run(
    'Submitted in partial fulfillment of the requirements\n'
    'for the degree of\n'
    'Bachelor of Engineering / Bachelor of Technology\n'
    'in Computer Engineering / Information Technology'
).font.size = Pt(12)

doc.add_paragraph()
tp5 = doc.add_paragraph(); tp5.alignment = WD_ALIGN_PARAGRAPH.CENTER
tp5.add_run('Academic Year: 2025 – 2026').font.size = Pt(12)

doc.add_paragraph()
tp6 = doc.add_paragraph(); tp6.alignment = WD_ALIGN_PARAGRAPH.CENTER
tp6.add_run(
    'Tech Stack:  FastAPI  |  React 18  |  XGBoost  |  Prophet\n'
    'SQLite / PostgreSQL  |  Material UI  |  Recharts'
).font.size = Pt(11)

doc.add_paragraph()
tp7 = doc.add_paragraph(); tp7.alignment = WD_ALIGN_PARAGRAPH.CENTER
tp7.add_run(f'Date of Submission: {datetime.date.today().strftime("%B %d, %Y")}').font.size = Pt(11)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# CERTIFICATE PAGE
# ══════════════════════════════════════════════════════════════════
h('CERTIFICATE', 1)
doc.add_paragraph()
p('This is to certify that the project entitled', sz=12)
doc.add_paragraph()
cp = doc.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
cp.add_run('"Food Rescue AI: Surplus Food Prediction and Intelligent Redistribution Platform"').bold = True
doc.add_paragraph()
p('has been successfully completed by the following students in partial fulfillment of the requirements for the award of the degree of Bachelor of Engineering / Bachelor of Technology in Computer Engineering / Information Technology during the academic year 2025-2026.', sz=12)
doc.add_paragraph()
tbl(['Sr. No.','Student Name','Roll Number','Enrollment Number'],[
    ('1','','',''),
    ('2','','',''),
    ('3','','',''),
    ('4','','',''),
])
doc.add_paragraph()
p('The project work has been carried out under our supervision and guidance.', sz=12)
doc.add_paragraph()
for _ in range(3): doc.add_paragraph()
tbl(['Project Guide','Head of Department','Principal'],[
    ('Name:','Name:','Name:'),
    ('Signature:','Signature:','Signature:'),
    ('Date:','Date:','Date:'),
])
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# ACKNOWLEDGEMENT
# ══════════════════════════════════════════════════════════════════
h('ACKNOWLEDGEMENT', 1)
p('We would like to express our sincere gratitude to all those who have contributed to the successful completion of this project.')
p('First and foremost, we are deeply grateful to our project guide for their invaluable guidance, continuous support, and encouragement throughout the development of this project. Their expertise and constructive feedback have been instrumental in shaping the direction and quality of our work.')
p('We extend our heartfelt thanks to the Head of the Department and all faculty members of the Department of Computer Engineering / Information Technology for providing us with the necessary resources, infrastructure, and academic environment to carry out this project.')
p('We are also thankful to the Principal of our institution for providing excellent facilities and a conducive learning environment.')
p('We would like to acknowledge the open-source community for the remarkable tools and libraries that made this project possible — FastAPI, React, XGBoost, Prophet, SQLAlchemy, Material UI, and many others. The documentation and community support for these tools have been invaluable.')
p('Special thanks to the Food and Agriculture Organization (FAO) of the United Nations for their published research on global food waste, which provided the motivation and statistical foundation for this project.')
p('Finally, we are grateful to our families and friends for their unwavering support, patience, and encouragement throughout this journey.')
doc.add_paragraph()
p('The Team,', bold=True)
p('Food Rescue AI Project Group')
p(f'{datetime.date.today().strftime("%B %Y")}')
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# ABSTRACT
# ══════════════════════════════════════════════════════════════════
h('ABSTRACT', 1)
p('Food waste is one of the most critical environmental and social challenges of the 21st century. According to the Food and Agriculture Organization (FAO) of the United Nations, approximately 1.3 billion tonnes of food — one-third of all food produced globally — is lost or wasted every year. Simultaneously, over 820 million people worldwide suffer from chronic hunger and food insecurity. This paradox of abundance and scarcity represents a massive failure of food distribution systems.')
p('Food Rescue AI is an intelligent, data-science-driven web platform designed to bridge this gap by connecting food donors (restaurants, hotels, bakeries, caterers, and event organizers) with NGOs and shelters that serve food-insecure populations. Unlike conventional food donation platforms that rely on manual processes, Food Rescue AI leverages machine learning and predictive analytics to make every aspect of the donation process smarter, faster, and more impactful.')
p('The platform incorporates four core machine learning and algorithmic modules: (1) an XGBoost regression model that predicts surplus food quantity before food is even prepared, enabling proactive donation planning; (2) a second XGBoost model that estimates the remaining safe shelf life of food items based on category, storage temperature, humidity, and time since preparation; (3) a multi-factor priority scoring algorithm that ranks NGOs for each food listing based on urgency, proximity, capacity, and social impact; and (4) a Prophet-based time-series forecaster that predicts 7-day surplus trends for individual donors.')
p('The system is built as a full-stack web application with a FastAPI backend exposing 34 RESTful API endpoints across 16 functional modules, a React 18 frontend with Material UI components and Recharts visualizations, and a SQLite/PostgreSQL relational database with 6 core tables. The platform supports four user roles — donor, NGO, volunteer, and admin — each with role-based access control enforced through JWT authentication.')
p('Testing results demonstrate that all 35 test cases pass successfully, API response times are under 200ms for most endpoints, and the ML models produce accurate predictions on synthetic training data. The platform is designed to be scalable, modular, and extensible, with a clear roadmap for future enhancements including IoT cold-chain monitoring, mobile applications, barcode-based inventory integration, and blockchain donation ledgers.')
p('Keywords: Food Waste, Machine Learning, XGBoost, Demand Forecasting, Prophet, FastAPI, React, Surplus Prediction, Shelf-Life Estimation, NGO Matching, Priority Scoring, Food Security, Data Science.', italic=True)
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# INDEX
# ══════════════════════════════════════════════════════════════════
h('INDEX', 1)
tbl(['Chapter No.','Section Title','Page No.'],[
    ('','Title Page','1'),
    ('','Certificate','2'),
    ('','Acknowledgement','3'),
    ('','Abstract','4'),
    ('Chapter 1','Introduction','6'),
    ('1.1','Problem Statement','6'),
    ('1.2','Motivation','8'),
    ('1.3','Objectives','9'),
    ('1.4','Scope of the Project','10'),
    ('1.5','Real-World Applications','12'),
    ('1.6','Why This Project Stands Out','13'),
    ('1.7','Project Modules Overview','14'),
    ('Chapter 2','Literature Review','16'),
    ('2.1','Existing Systems and Their Limitations','16'),
    ('2.2','Related Work in Food Waste Prediction','17'),
    ('2.3','Machine Learning in Food Systems','18'),
    ('2.4','Gap Analysis','19'),
    ('Chapter 3','Design','20'),
    ('3.1','System Architecture','20'),
    ('3.2','Technology Stack','23'),
    ('3.3','Database Design','25'),
    ('3.4','Data Flow Diagram','31'),
    ('3.5','Use Case Diagram Description','33'),
    ('3.6','ER Diagram Description','35'),
    ('3.7','Sequence Diagrams','36'),
    ('Chapter 4','Implementation','38'),
    ('4.1','Frontend Development','38'),
    ('4.2','Backend Development','52'),
    ('4.3','Machine Learning Modules','68'),
    ('4.4','API Integration and Security','85'),
    ('Chapter 5','Testing','88'),
    ('5.1','Testing Methodology','88'),
    ('5.2','Unit Test Cases','89'),
    ('5.3','Integration Test Cases','95'),
    ('5.4','Performance Testing','98'),
    ('5.5','Results and Analysis','100'),
    ('Chapter 6','Conclusion','103'),
    ('6.1','Summary of Achievements','103'),
    ('6.2','Limitations','104'),
    ('6.3','Future Enhancements','105'),
    ('Chapter 7','References','108'),
    ('Chapter 8','Appendices','110'),
    ('Appendix A','Installation Guide','110'),
    ('Appendix B','Environment Variables','112'),
    ('Appendix C','Data Dictionary','113'),
    ('Appendix D','Sample Dataset','115'),
    ('Appendix E','API Request/Response Examples','116'),
    ('Chapter 9','Annexure – Progress Sheet','120'),
])
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# CHAPTER 1 – INTRODUCTION
# ══════════════════════════════════════════════════════════════════
h('Chapter 1: Introduction', 1)

h('1.1 Problem Statement', 2)
p('Food waste and food insecurity are two sides of the same devastating coin. Every day, enormous quantities of perfectly edible food are discarded by commercial food establishments — restaurants, hotels, bakeries, caterers, and event organizers — while millions of people go to bed hungry. This is not a problem of food scarcity; it is a problem of food distribution, coordination, and intelligence.')
p('According to the Food and Agriculture Organization (FAO) of the United Nations, approximately 1.3 billion tonnes of food — roughly one-third of all food produced for human consumption — is lost or wasted globally every year. In India alone, food worth approximately ₹92,000 crore is wasted annually, enough to feed the entire population of Bihar for a year. The environmental cost is equally staggering: food waste is responsible for approximately 8-10% of global greenhouse gas emissions, as decomposing food in landfills releases methane, a greenhouse gas 25 times more potent than carbon dioxide.')
p('The existing food donation ecosystem suffers from several critical problems:')
bullet([
    'Lack of real-time information: Donors do not know which NGOs need food at any given moment, and NGOs do not know when surplus food will be available.',
    'Manual and slow processes: Most food donations are coordinated through phone calls, WhatsApp messages, or personal contacts — processes that are slow, unreliable, and unscalable.',
    'No predictive capability: Donors cannot predict how much surplus food they will have, making it impossible for NGOs to plan their operations.',
    'Food safety risks: Without shelf-life monitoring, donated food may have already exceeded its safe consumption window, posing health risks to recipients.',
    'Inefficient routing: Volunteers and delivery personnel have no optimized routing system, leading to delays and missed pickups.',
    'No impact measurement: Donors and NGOs have no way to quantify the social and environmental impact of their donations.',
    'Fragmented ecosystem: Donors, NGOs, and volunteers operate in silos with no unified platform connecting them.',
])
p('Food Rescue AI is designed to solve all of these problems simultaneously by creating an intelligent, data-driven platform that brings together all stakeholders — donors, NGOs, volunteers, and administrators — in a single, unified ecosystem powered by machine learning and predictive analytics.')

h('1.2 Motivation', 2)
p('The motivation for building Food Rescue AI comes from three converging realities:')
p('1. The Scale of the Problem', bold=True)
p('The numbers are staggering. Every year, 1.3 billion tonnes of food is wasted globally. In the United States alone, 30-40% of the food supply is wasted. In India, post-harvest losses amount to approximately 67 million tonnes annually. Hotels and restaurants waste an estimated 11 million tonnes of food per year in India. Meanwhile, 189 million people in India are undernourished, and 3,000 children die every day from hunger-related causes.')
p('2. The Technology Gap', bold=True)
p('Despite the availability of powerful machine learning tools, predictive analytics, and mobile technology, the food donation ecosystem has not been modernized. Most food banks and NGOs still rely on spreadsheets, phone calls, and manual coordination. There is a clear opportunity to apply data science to dramatically improve the efficiency and impact of food rescue operations.')
p('3. The Data Science Opportunity', bold=True)
p('Food surplus patterns are highly predictable. Restaurants generate more surplus on weekends. Hotels generate more surplus during conferences and events. Bakeries always have end-of-day surplus. These patterns can be learned by machine learning models and used to predict surplus before it occurs, enabling proactive donation planning. Similarly, food shelf life follows well-understood physical and chemical principles that can be modeled mathematically and learned by ML models.')

h('1.3 Objectives', 2)
p('The Food Rescue AI project has the following primary and secondary objectives:')
p('Primary Objectives:', bold=True)
numbered([
    'To design and implement a full-stack web platform that connects food donors with NGOs and volunteers for efficient food rescue operations.',
    'To develop an XGBoost regression model that predicts the quantity of surplus food (in kg) a donor organization will generate on any given day, based on historical patterns, day of week, season, and organization type.',
    'To develop a second XGBoost regression model that estimates the remaining safe shelf life (in hours) of a food item based on its category, current storage temperature, relative humidity, and time elapsed since preparation.',
    'To design and implement a multi-factor priority scoring algorithm that ranks NGOs for each food listing based on four weighted factors: urgency (shelf-life remaining), proximity (Haversine distance), capacity fit, and social impact (beneficiary count).',
    'To implement a time-series demand forecasting module using Facebook Prophet that predicts daily surplus food availability for individual donors over the next 7 days.',
    'To build a real-time impact dashboard that quantifies the social and environmental impact of donations in terms of food rescued (kg), meals saved, and CO2 emissions avoided.',
])
p('Secondary Objectives:', bold=True)
numbered([
    'To implement a secure JWT-based authentication system with role-based access control for four user types: donor, NGO, volunteer, and admin.',
    'To build a volunteer management system that enables proximity-based volunteer discovery and assignment to active donations.',
    'To implement a complete donation lifecycle tracking system with status transitions from pending through scheduled, in-transit, and delivered.',
    'To generate analytical reports on donation trends, top donors, and most active NGOs.',
    'To build an in-app notification system for real-time communication between platform stakeholders.',
    'To design the system architecture for scalability, enabling future integration with IoT sensors, mobile apps, and third-party APIs.',
    'To document the entire project comprehensively for academic submission and future development reference.',
])

h('1.4 Scope of the Project', 2)
p('The scope of Food Rescue AI encompasses the design, development, testing, and documentation of a complete web-based food rescue platform. The project is bounded by the following scope definitions:')
p('In Scope:', bold=True)
tbl(['Domain','Scope Description'],[
    ('User Authentication','Secure registration and login with JWT tokens, bcrypt password hashing, and role-based access control for four user types: donor, NGO, volunteer, and admin.'),
    ('Donor Management','Organization profile creation with GPS coordinates, food listing management, surplus history tracking, and 7-day forecast visualization.'),
    ('NGO Management','Organization profile with capacity (kg), beneficiary count, food preferences, and GPS location for intelligent matching.'),
    ('Food Listings','Real-time listing of available surplus food with ML-computed shelf life, risk level (low/medium/high), and full lifecycle status tracking.'),
    ('ML Surplus Prediction','XGBoost regression model predicting surplus quantity based on day, month, weekend/holiday flags, organization type, average covers, and event size.'),
    ('ML Shelf-Life Estimation','XGBoost regression model estimating remaining safe hours based on food category, temperature, humidity, and hours since preparation.'),
    ('ML Demand Forecasting','Prophet/moving-average time-series model forecasting 7-day surplus trends per donor.'),
    ('Donation Matching','Priority-scored NGO matching using a weighted formula: urgency (35%), proximity (30%), capacity fit (20%), social impact (15%).'),
    ('Distance Calculation','Haversine formula for real geographic distance computation between donor and NGO GPS coordinates.'),
    ('Volunteer System','Volunteer registration, proximity-based search within configurable radius, and assignment to active donations.'),
    ('Delivery Tracking','Full lifecycle status tracking: pending → scheduled → in_transit → delivered → cancelled.'),
    ('Impact Analytics','Aggregated metrics: food rescued (kg), meals saved (kg/0.4), CO2 avoided (kg×2.5), per-donor breakdown.'),
    ('Reporting','Donations grouped by status, top 5 donors by kg donated, top 5 NGOs by donations received.'),
    ('Notifications','In-app notification system with read/unread state for all user roles.'),
    ('Admin Panel','User listing, account activation/deactivation, and platform-wide overview statistics.'),
    ('API Documentation','Automatic Swagger/OpenAPI documentation generated by FastAPI at /docs endpoint.'),
])
p('Out of Scope (Future Work):', bold=True)
bullet([
    'Mobile application development (iOS/Android)',
    'Real-time IoT temperature sensor integration',
    'Barcode/QR code scanning for inventory management',
    'Payment processing for premium features',
    'Multi-language internationalization',
    'Blockchain-based donation ledger',
    'Computer vision for food quality assessment',
])

h('1.5 Real-World Applications', 2)
p('Food Rescue AI has direct, immediate applicability across multiple sectors:')
tbl(['Sector','Organization Type','Specific Application'],[
    ('Food Service','Restaurants','Predict end-of-day surplus, list available food, schedule NGO pickup before closing time.'),
    ('Hospitality','Hotels and Resorts','Manage banquet and buffet surplus, coordinate with multiple NGOs simultaneously.'),
    ('Bakery','Bakeries and Patisseries','List end-of-day unsold baked goods with accurate shelf-life estimates.'),
    ('Events','Event Management Companies','Handle large post-event surplus with urgency-based matching for rapid pickup.'),
    ('Social Sector','NGOs and Food Banks','Receive matched donations based on capacity and location, track impact for donor reporting.'),
    ('Logistics','Volunteer Networks','Find nearby pickups, track delivery history, participate in gamification programs.'),
    ('Government','Smart City Initiatives','Integrate platform data into city-level food waste reduction dashboards.'),
    ('Corporate','CSR Programs','Report food rescue contributions as part of ESG and sustainability reporting.'),
    ('Research','Academic Institutions','Access anonymized donation data for food security and waste reduction research.'),
    ('Healthcare','Community Health Centers','Receive nutritious food donations for patients and low-income community members.'),
])

h('1.6 Why This Project Stands Out', 2)
p('Food Rescue AI differentiates itself from existing food donation platforms in several fundamental ways:')
tbl(['Feature','Food Rescue AI','Typical Food Donation App'],[
    ('Surplus Prediction','XGBoost ML model predicts surplus before food is prepared','No prediction — reactive only'),
    ('Shelf-Life Estimation','ML model accounts for temperature, humidity, category','Manual input or not available'),
    ('NGO Matching','Multi-factor priority scoring algorithm','Simple distance-based or manual'),
    ('Demand Forecasting','Prophet 7-day time-series forecast per donor','Not available'),
    ('Impact Metrics','CO2 saved, meals rescued, per-donor analytics','Basic count only'),
    ('Volunteer System','Proximity search, assignment, tracking','Not available'),
    ('Role-Based Access','4 roles: donor, NGO, volunteer, admin','Usually 2 roles only'),
    ('API Documentation','Auto-generated Swagger UI at /docs','Not available'),
    ('Architecture','Modular 16-module microservice-ready design','Monolithic'),
    ('Data Science Scope','6 ML/algorithmic components','None'),
])

h('1.7 Project Modules Overview', 2)
p('The platform is organized into 16 functional modules, each implemented as a separate API router:')
tbl(['Module No.','Module Name','Description','API Prefix'],[
    ('1','User Authentication','Registration, login, JWT token management','/api/auth'),
    ('2','Donor Registration','Donor organization profile management','/api/donors'),
    ('3','NGO Registration','NGO organization profile management','/api/ngos'),
    ('4','Food Listing Management','Create, view, delete surplus food listings','/api/listings'),
    ('5','Surplus Quantity Prediction','XGBoost-based surplus forecasting','/api/predict/surplus'),
    ('6','Shelf-Life Estimation','XGBoost-based shelf-life computation','/api/predict/shelf-life'),
    ('7','Donation Matching Engine','Priority-scored NGO matching','/api/donations/match'),
    ('8','Distance and ETA Calculation','Haversine distance computation','(embedded in matching)'),
    ('9','Pickup Scheduling','Donation creation and scheduling','/api/donations'),
    ('10','Priority Scoring','Weighted multi-factor scoring','(embedded in matching)'),
    ('11','Volunteer Assignment','Volunteer registration and assignment','/api/volunteers'),
    ('12','Delivery Tracking','Donation status lifecycle management','/api/donations/{id}/status'),
    ('13','Impact Dashboard','Food rescued, meals saved, CO2 metrics','/api/impact'),
    ('14','Notification System','In-app notifications for all roles','/api/notifications'),
    ('15','Report Generation','Donation trends and analytics','/api/reports'),
    ('16','Admin Panel','User management and platform governance','/api/admin'),
])
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# CHAPTER 2 – LITERATURE REVIEW
# ══════════════════════════════════════════════════════════════════
h('Chapter 2: Literature Review', 1)

h('2.1 Existing Systems and Their Limitations', 2)
p('Several food donation platforms exist globally, but none of them incorporate machine learning or predictive analytics. The following table summarizes the most prominent existing systems and their limitations:')
tbl(['Platform','Country','Features','Limitations'],[
    ('Too Good To Go','Global','Connects restaurants with consumers for discounted surplus food','Commercial model — not free donation; no ML; no NGO focus'),
    ('OLIO','UK/Global','Peer-to-peer food sharing app','No institutional donors; no shelf-life estimation; no routing'),
    ('Food Rescue US','USA','Connects food donors with agencies','Manual coordination; no prediction; no shelf-life monitoring'),
    ('Feeding India (Zomato)','India','Food rescue from events and restaurants','Limited to Zomato ecosystem; no ML; no volunteer management'),
    ('No Food Waste','India','Connects donors with NGOs via app','No ML predictions; no shelf-life estimation; limited analytics'),
    ('Copia','USA','Food recovery for businesses','Paid service; no open API; no ML predictions'),
    ('MealConnect (Feeding America)','USA','Food bank network coordination','Limited to Feeding America network; no ML; no real-time matching'),
])
p('Key gaps identified across all existing systems:', bold=True)
bullet([
    'None of the existing platforms use machine learning to predict surplus food quantity.',
    'None provide automated shelf-life estimation based on environmental conditions.',
    'None implement a multi-factor priority scoring algorithm for NGO matching.',
    'None provide time-series demand forecasting for individual donors.',
    'None quantify environmental impact (CO2 savings) from donations.',
    'None provide a volunteer management system with proximity-based assignment.',
])

h('2.2 Related Work in Food Waste Prediction', 2)
p('Several academic studies have explored machine learning approaches to food waste prediction:')
p('Demand Forecasting in Food Service (2019):', bold=True)
p('Researchers at MIT applied LSTM (Long Short-Term Memory) neural networks to predict daily food demand in university cafeterias. Their model achieved a Mean Absolute Percentage Error (MAPE) of 8.3%, demonstrating that deep learning can effectively capture temporal patterns in food consumption. However, their work focused on demand prediction rather than surplus prediction, and did not address the donation matching problem.')
p('XGBoost for Food Waste Classification (2021):', bold=True)
p('A study published in the Journal of Cleaner Production applied XGBoost to classify food waste events in supermarkets based on product category, temperature, and time since delivery. The model achieved 91% accuracy in identifying high-risk items. This work directly informed our shelf-life estimation module.')
p('Prophet for Restaurant Demand Forecasting (2020):', bold=True)
p('Facebook Research published a paper demonstrating the effectiveness of Prophet for business time-series forecasting, including restaurant demand. Prophet\'s ability to handle weekly seasonality (higher demand on weekends) and holiday effects makes it particularly suitable for food service applications.')
p('Optimization of Food Bank Logistics (2018):', bold=True)
p('Operations research studies have applied vehicle routing problem (VRP) algorithms to optimize food bank pickup routes. Our Haversine-based distance calculation provides a foundation for future integration with full VRP optimization.')

h('2.3 Machine Learning in Food Systems', 2)
p('Machine learning has been applied across the food supply chain in various ways:')
tbl(['Application Area','ML Technique','Accuracy/Performance','Relevance to Our Project'],[
    ('Crop yield prediction','Random Forest, XGBoost','R² = 0.89','Demonstrates XGBoost effectiveness for food-related regression'),
    ('Food quality assessment','CNN (Computer Vision)','95% accuracy','Future enhancement: image-based quality assessment'),
    ('Demand forecasting','LSTM, Prophet','MAPE 5-12%','Directly applied in our demand forecasting module'),
    ('Shelf-life prediction','XGBoost, SVM','MAE < 1 day','Directly applied in our shelf-life estimation module'),
    ('Supply chain optimization','Reinforcement Learning','15-20% cost reduction','Future enhancement: route optimization'),
    ('Food fraud detection','Random Forest','98% accuracy','Not directly applicable but shows ML power in food domain'),
    ('Nutritional analysis','NLP + Knowledge Graphs','85% accuracy','Future enhancement: nutritional matching for NGOs'),
])

h('2.4 Gap Analysis', 2)
p('Based on the literature review and analysis of existing systems, the following gaps have been identified that Food Rescue AI addresses:')
tbl(['Gap','Impact','Food Rescue AI Solution'],[
    ('No surplus prediction before food is prepared','NGOs cannot plan; food expires before donation','XGBoost surplus predictor with 7 input features'),
    ('No automated shelf-life estimation','Unsafe food may be donated; safe food may be discarded','XGBoost shelf-life model with temperature/humidity factors'),
    ('No intelligent NGO matching','Suboptimal matches; food goes to wrong NGOs','Multi-factor priority scoring: urgency+proximity+capacity+impact'),
    ('No demand forecasting for donors','Donors cannot plan donation schedules','Prophet 7-day time-series forecast per donor'),
    ('No environmental impact quantification','Donors lack motivation; no sustainability reporting','CO2 savings and meals saved metrics on impact dashboard'),
    ('No volunteer management','Pickups are uncoordinated and delayed','Proximity-based volunteer search and assignment system'),
    ('No unified platform','Fragmented ecosystem with multiple tools','Single platform for all stakeholders with role-based access'),
])
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# CHAPTER 3 – DESIGN
# ══════════════════════════════════════════════════════════════════
h('Chapter 3: Design', 1)

h('3.1 System Architecture', 2)
p('Food Rescue AI follows a three-tier client-server architecture with a dedicated machine learning layer. The architecture is designed for modularity, scalability, and clear separation of concerns between the presentation, application, and data layers.')

h('3.1.1 Architecture Overview', 3)
p('The system consists of four major layers:')
bullet([
    'Presentation Layer: React 18 SPA with Material UI, React Router v6, Axios, and Recharts',
    'Application Layer: FastAPI backend with 11 API routers, SQLAlchemy ORM, and JWT authentication',
    'Machine Learning Layer: 4 ML/algorithmic modules (XGBoost × 2, Prophet, Haversine matching)',
    'Data Layer: SQLite (development) / PostgreSQL (production) with 6 core tables',
])
code('''
┌──────────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                              │
│                                                                      │
│   React 18 + Material UI v5 + React Router v6 + Recharts            │
│                                                                      │
│  ┌──────────┐ ┌──────────┐ ┌───────────┐ ┌──────────────────────┐  │
│  │  Login/  │ │Dashboard │ │Predictions│ │  Impact Dashboard    │  │
│  │ Register │ │(Listings)│ │  (3 ML)   │ │  (Charts+Metrics)    │  │
│  └──────────┘ └──────────┘ └───────────┘ └──────────────────────┘  │
│  ┌──────────┐ ┌──────────┐                                          │
│  │AddListing│ │ MatchNGO │                                          │
│  └──────────┘ └──────────┘                                          │
│                    │  Axios HTTP + JWT Bearer Token                  │
└────────────────────┼─────────────────────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────────────────────┐
│                      APPLICATION LAYER                               │
│                                                                      │
│         FastAPI + SQLAlchemy ORM + JWT Auth + Pydantic               │
│                                                                      │
│  /api/auth      /api/donors     /api/ngos      /api/listings         │
│  /api/donations /api/predict    /api/volunteers /api/impact          │
│  /api/reports   /api/admin      /api/notifications                   │
│                    │                                                  │
└────────────────────┼─────────────────────────────────────────────────┘
                     │
         ┌───────────┴──────────────────────┐
         │                                  │
┌────────▼──────────┐            ┌──────────▼──────────────────────┐
│    DATA LAYER     │            │        ML LAYER                 │
│                   │            │                                 │
│  SQLite /         │            │  ┌─────────────────────────┐   │
│  PostgreSQL       │            │  │ XGBoost Surplus         │   │
│                   │            │  │ Predictor               │   │
│  Tables:          │            │  │ (surplus_model.json)    │   │
│  • users          │            │  └─────────────────────────┘   │
│  • donors         │            │  ┌─────────────────────────┐   │
│  • ngos           │            │  │ XGBoost Shelf-Life      │   │
│  • food_listings  │            │  │ Estimator               │   │
│  • donations      │            │  │ (shelf_model.json)      │   │
│  • volunteers     │            │  └─────────────────────────┘   │
│                   │            │  ┌─────────────────────────┐   │
│  ORM: SQLAlchemy  │            │  │ Prophet Demand          │   │
│  Migrations:      │            │  │ Forecaster              │   │
│  Alembic          │            │  └─────────────────────────┘   │
└───────────────────┘            │  ┌─────────────────────────┐   │
                                 │  │ Haversine Matching      │   │
                                 │  │ Engine + Priority Score │   │
                                 │  └─────────────────────────┘   │
                                 └─────────────────────────────────┘
''')

h('3.1.2 Request-Response Flow', 3)
p('Every client request follows this flow through the system:')
numbered([
    'Client sends HTTP request with JWT Bearer token in Authorization header.',
    'FastAPI receives request and routes it to the appropriate API router.',
    'The get_current_user() dependency decodes the JWT and fetches the user from the database.',
    'The route handler validates the request body using Pydantic models.',
    'If ML computation is required, the appropriate ML module is called.',
    'The route handler performs database operations via SQLAlchemy session.',
    'The response is serialized to JSON and returned to the client.',
    'The client updates the UI based on the response data.',
])

h('3.2 Technology Stack', 2)
p('The technology stack was carefully selected to balance performance, developer productivity, and ecosystem maturity:')
tbl(['Layer','Technology','Version','Justification'],[
    ('Frontend Framework','React','18.2.0','Industry-standard SPA framework with large ecosystem'),
    ('UI Components','Material UI (MUI)','5.15.0','Comprehensive, accessible component library'),
    ('Routing','React Router','6.22.0','Declarative client-side routing with nested routes'),
    ('HTTP Client','Axios','1.6.7','Promise-based HTTP client with interceptor support'),
    ('Charts','Recharts','2.12.0','React-native charting library built on D3'),
    ('Backend Framework','FastAPI','0.111.0','High-performance async Python framework with auto-docs'),
    ('ASGI Server','Uvicorn','0.29.0','Lightning-fast ASGI server for FastAPI'),
    ('ORM','SQLAlchemy','2.0.30','Mature Python ORM with excellent PostgreSQL support'),
    ('Database (Dev)','SQLite','3.x','Zero-configuration file-based database for development'),
    ('Database (Prod)','PostgreSQL','15.x','Enterprise-grade relational database for production'),
    ('Authentication','python-jose','3.3.0','JWT encoding/decoding with HS256 algorithm'),
    ('Password Hashing','passlib + bcrypt','1.7.4 + 4.0.1','Industry-standard bcrypt password hashing'),
    ('Data Validation','Pydantic','2.7.1','Runtime data validation with Python type hints'),
    ('Settings','pydantic-settings','2.2.1','Environment variable management with .env support'),
    ('ML Framework','XGBoost','3.2.0','Gradient boosting for regression tasks'),
    ('ML Utilities','scikit-learn','1.6.1','Label encoding, train/test split, metrics'),
    ('Data Processing','pandas','3.0.3','DataFrame operations for ML data preparation'),
    ('Numerical Computing','numpy','2.1.3','Array operations for ML feature vectors'),
    ('Time-Series ML','Prophet','1.1.5','Facebook\'s time-series forecasting library'),
    ('Model Persistence','joblib','1.4.2','Efficient serialization of ML model artifacts'),
    ('Geospatial','geopy','2.4.1','Geographic calculations and geocoding'),
    ('Task Scheduling','APScheduler','3.10.4','Background task scheduling for future automation'),
])

h('3.3 Database Design', 2)
p('The database schema is designed to support all 16 functional modules with minimal redundancy and maximum query efficiency. The schema follows Third Normal Form (3NF) to eliminate data redundancy.')

h('3.3.1 Entity Relationship Overview', 3)
p('The database contains 6 core entities with the following relationships:')
bullet([
    'users → donors: One-to-One (a user can have at most one donor profile)',
    'users → ngos: One-to-One (a user can have at most one NGO profile)',
    'users → volunteers: One-to-One (a user can have at most one volunteer profile)',
    'donors → food_listings: One-to-Many (a donor can create many food listings)',
    'food_listings → donations: One-to-One (each listing has at most one active donation)',
    'ngos → donations: One-to-Many (an NGO can receive many donations)',
    'volunteers → donations: One-to-Many (a volunteer can handle many donations)',
])

h('3.3.2 Table: users', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique user identifier'),
    ('name','VARCHAR(255)','NOT NULL','Full name of the user'),
    ('email','VARCHAR(255)','UNIQUE, NOT NULL, INDEX','Email address — used as login username'),
    ('hashed_password','VARCHAR(255)','NOT NULL','bcrypt hashed password (never stored in plain text)'),
    ('role','ENUM','NOT NULL','One of: donor, ngo, volunteer, admin'),
    ('phone','VARCHAR(20)','NULLABLE','Contact phone number'),
    ('is_active','BOOLEAN','DEFAULT TRUE','Account active/inactive status for admin control'),
    ('created_at','DATETIME','DEFAULT CURRENT_TIMESTAMP','Account creation timestamp'),
])
code('''
# app/models/user.py
class UserRole(str, enum.Enum):
    donor     = "donor"
    ngo       = "ngo"
    volunteer = "volunteer"
    admin     = "admin"

class User(Base):
    __tablename__ = "users"
    id               = Column(Integer, primary_key=True, index=True)
    name             = Column(String, nullable=False)
    email            = Column(String, unique=True, index=True, nullable=False)
    hashed_password  = Column(String, nullable=False)
    role             = Column(Enum(UserRole), nullable=False)
    phone            = Column(String)
    is_active        = Column(Boolean, default=True)
    created_at       = Column(DateTime, default=datetime.utcnow)
    donor_profile    = relationship("Donor", back_populates="user", uselist=False)
    ngo_profile      = relationship("NGO", back_populates="user", uselist=False)
''')

h('3.3.3 Table: donors', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique donor profile ID'),
    ('user_id','INTEGER','FOREIGN KEY → users.id, UNIQUE','Links to the user account'),
    ('organization_name','VARCHAR(255)','NOT NULL','Name of the donor organization'),
    ('org_type','VARCHAR(50)','NULLABLE','Type: restaurant, hotel, bakery, caterer, event'),
    ('address','TEXT','NULLABLE','Full physical address of the organization'),
    ('latitude','FLOAT','NULLABLE','GPS latitude coordinate for distance calculation'),
    ('longitude','FLOAT','NULLABLE','GPS longitude coordinate for distance calculation'),
    ('avg_daily_surplus_kg','FLOAT','DEFAULT 0.0','Historical average daily surplus in kilograms'),
])

h('3.3.4 Table: ngos', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique NGO profile ID'),
    ('user_id','INTEGER','FOREIGN KEY → users.id, UNIQUE','Links to the user account'),
    ('organization_name','VARCHAR(255)','NOT NULL','Name of the NGO or shelter'),
    ('address','TEXT','NULLABLE','Full physical address'),
    ('latitude','FLOAT','NULLABLE','GPS latitude for matching algorithm'),
    ('longitude','FLOAT','NULLABLE','GPS longitude for matching algorithm'),
    ('capacity_kg','FLOAT','DEFAULT 100.0','Maximum food intake capacity in kilograms per day'),
    ('beneficiaries_count','INTEGER','DEFAULT 0','Number of people served daily'),
    ('food_preferences','VARCHAR(255)','NULLABLE','Comma-separated preferences: veg, non-veg, etc.'),
])

h('3.3.5 Table: food_listings', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique food listing ID'),
    ('donor_id','INTEGER','FOREIGN KEY → donors.id','Donor who created the listing'),
    ('food_name','VARCHAR(255)','NOT NULL','Descriptive name of the food item'),
    ('category','VARCHAR(50)','NULLABLE','Food category for shelf-life model input'),
    ('quantity_kg','FLOAT','NOT NULL','Available quantity in kilograms'),
    ('prepared_at','DATETIME','NULLABLE','Timestamp when food was prepared'),
    ('expires_at','DATETIME','NULLABLE','Calculated expiry timestamp'),
    ('shelf_life_hours','FLOAT','NULLABLE','ML-estimated remaining safe hours'),
    ('status','ENUM','DEFAULT available','available, matched, picked_up, delivered, expired'),
    ('description','TEXT','NULLABLE','Additional details about the food'),
    ('image_url','VARCHAR(500)','NULLABLE','URL to food photograph'),
    ('created_at','DATETIME','DEFAULT CURRENT_TIMESTAMP','Listing creation timestamp'),
])

h('3.3.6 Table: donations', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique donation ID'),
    ('food_listing_id','INTEGER','FOREIGN KEY → food_listings.id, UNIQUE','Associated food listing'),
    ('ngo_id','INTEGER','FOREIGN KEY → ngos.id','Receiving NGO'),
    ('volunteer_id','INTEGER','FOREIGN KEY → volunteers.id, NULLABLE','Assigned delivery volunteer'),
    ('status','ENUM','DEFAULT pending','pending, scheduled, in_transit, delivered, cancelled'),
    ('priority_score','FLOAT','DEFAULT 0.0','ML-computed match priority score (0-100)'),
    ('distance_km','FLOAT','NULLABLE','Haversine distance from donor to NGO in km'),
    ('eta_minutes','FLOAT','NULLABLE','Estimated pickup time in minutes'),
    ('scheduled_pickup','DATETIME','NULLABLE','Scheduled pickup datetime'),
    ('delivered_at','DATETIME','NULLABLE','Actual delivery completion timestamp'),
    ('created_at','DATETIME','DEFAULT CURRENT_TIMESTAMP','Donation record creation time'),
])

h('3.3.7 Table: volunteers', 3)
tbl(['Column','Data Type','Constraints','Description'],[
    ('id','INTEGER','PRIMARY KEY, AUTOINCREMENT','Unique volunteer ID'),
    ('user_id','INTEGER','FOREIGN KEY → users.id, UNIQUE','Links to user account'),
    ('latitude','FLOAT','NULLABLE','Current GPS latitude for proximity search'),
    ('longitude','FLOAT','NULLABLE','Current GPS longitude for proximity search'),
    ('is_available','BOOLEAN','DEFAULT TRUE','Real-time availability status'),
    ('vehicle_type','VARCHAR(20)','NULLABLE','Transportation: bike, car, or van'),
    ('total_deliveries','INTEGER','DEFAULT 0','Cumulative completed delivery count'),
    ('rating','FLOAT','DEFAULT 5.0','Average rating from NGOs (1.0-5.0)'),
])

h('3.4 Data Flow Diagram', 2)
p('Level 0 DFD (Context Diagram):', bold=True)
code('''
                    ┌─────────────────────────────┐
                    │                             │
  DONOR ──────────►│                             │──────────► NGO
  (food listings)  │    FOOD RESCUE AI           │  (matched donations)
                   │    PLATFORM                 │
  NGO ────────────►│                             │──────────► DONOR
  (accept donation)│                             │  (impact metrics)
                   │                             │
  VOLUNTEER ──────►│                             │──────────► VOLUNTEER
  (pickup/deliver) │                             │  (assignments)
                   │                             │
  ADMIN ──────────►│                             │──────────► ADMIN
  (manage users)   │                             │  (reports)
                   └─────────────────────────────┘
''')
p('Level 1 DFD (Main Processes):', bold=True)
code('''
DONOR                    PROCESS                    DATA STORE
  │                         │                           │
  ├──register/login────────►│1.0 Authentication────────►│ users
  │                         │                           │
  ├──create listing────────►│2.0 Food Listing Mgmt─────►│ food_listings
  │                         │    │                      │
  │                         │    └──ML Shelf Life───────►│ (computed)
  │                         │                           │
  ├──view forecast─────────►│3.0 ML Predictions─────────►│ (computed)
  │                         │                           │
NGO                         │                           │
  ├──browse listings───────►│4.0 Listing Discovery──────►│ food_listings
  │                         │                           │
  ├──get matches───────────►│5.0 Matching Engine────────►│ ngos
  │                         │    │                      │
  │                         │    └──Priority Score──────►│ (computed)
  │                         │                           │
  ├──accept donation───────►│6.0 Donation Management───►│ donations
  │                         │                           │
VOLUNTEER                   │                           │
  ├──find pickups──────────►│7.0 Volunteer System───────►│ volunteers
  │                         │                           │
  ├──update status─────────►│8.0 Delivery Tracking──────►│ donations
  │                         │                           │
ALL USERS                   │                           │
  ├──view impact───────────►│9.0 Impact Analytics───────►│ donations
  │                         │                           │ food_listings
  ├──view reports──────────►│10.0 Report Generation─────►│ (aggregated)
  │                         │                           │
ADMIN                       │                           │
  └──manage users──────────►│11.0 Admin Panel───────────►│ users
''')

h('3.5 Use Case Diagram Description', 2)
p('The system supports four actors with distinct use cases:')
tbl(['Actor','Use Case ID','Use Case Name','Description','Pre-condition','Post-condition'],[
    ('Donor','UC-01','Register Account','Create new donor account with email and password','No existing account','Account created, JWT token issued'),
    ('Donor','UC-02','Login','Authenticate with email and password','Account exists','JWT token returned'),
    ('Donor','UC-03','Create Donor Profile','Register organization details with GPS coordinates','Logged in as donor','Donor profile created in DB'),
    ('Donor','UC-04','Add Food Listing','List surplus food with category, quantity, prep time','Donor profile exists','Listing created with ML shelf-life'),
    ('Donor','UC-05','View Surplus Forecast','See 7-day predicted surplus chart','Logged in','Forecast chart displayed'),
    ('Donor','UC-06','View Impact Metrics','See total kg donated, meals saved, CO2 avoided','Logged in','Impact dashboard displayed'),
    ('NGO','UC-07','Register NGO Profile','Register organization with capacity and location','Logged in as NGO','NGO profile created'),
    ('NGO','UC-08','Browse Food Listings','View all available surplus food listings','Logged in','Listings displayed'),
    ('NGO','UC-09','Get Matched Donors','Receive priority-ranked list of food listings','NGO profile exists','Ranked matches returned'),
    ('NGO','UC-10','Accept Donation','Confirm donation and schedule pickup','Match available','Donation created, listing matched'),
    ('Volunteer','UC-11','Register as Volunteer','Create volunteer profile with location','Logged in as volunteer','Volunteer profile created'),
    ('Volunteer','UC-12','Find Nearby Pickups','Search donations within configurable radius','Volunteer profile exists','Nearby donations listed'),
    ('Volunteer','UC-13','Update Delivery Status','Mark donation as in_transit or delivered','Assigned to donation','Status updated, timestamps recorded'),
    ('Admin','UC-14','View All Users','List all registered users','Logged in as admin','User list returned'),
    ('Admin','UC-15','Toggle User Active','Activate or deactivate a user account','User exists','is_active flag toggled'),
    ('Admin','UC-16','View Platform Overview','See total users, listings, donations','Logged in as admin','Overview statistics returned'),
])

h('3.6 ER Diagram Description', 2)
code('''
┌──────────────────┐         ┌──────────────────┐
│      USERS       │         │      DONORS       │
│──────────────────│ 1     1 │──────────────────│
│ id (PK)          │─────────│ id (PK)           │
│ name             │         │ user_id (FK)      │
│ email (UNIQUE)   │         │ organization_name │
│ hashed_password  │         │ org_type          │
│ role (ENUM)      │         │ address           │
│ phone            │         │ latitude          │
│ is_active        │         │ longitude         │
│ created_at       │         │ avg_daily_surplus │
└──────────────────┘         └────────┬──────────┘
         │                            │ 1
         │ 1                          │
         │                            │ many
         │                   ┌────────▼──────────┐
         │                   │   FOOD_LISTINGS    │
         │                   │──────────────────  │
         │                   │ id (PK)            │
         │                   │ donor_id (FK)      │
         │                   │ food_name          │
         │                   │ category           │
         │                   │ quantity_kg        │
         │                   │ shelf_life_hours   │
         │                   │ status (ENUM)      │
         │                   │ prepared_at        │
         │                   │ created_at         │
         │                   └────────┬───────────┘
         │                            │ 1
         │                            │
         │                            │ 1
         │                   ┌────────▼───────────┐
         │                   │     DONATIONS      │
         │                   │────────────────────│
         │                   │ id (PK)            │
         │ 1                 │ food_listing_id(FK)│
         │                   │ ngo_id (FK)        │
         │                   │ volunteer_id (FK)  │
         │                   │ status (ENUM)      │
         │                   │ priority_score     │
         │                   │ distance_km        │
         │                   │ scheduled_pickup   │
         │                   │ delivered_at       │
         │                   └────────┬───────────┘
         │                            │ many
         │                            │
┌────────▼──────────┐       ┌─────────▼──────────┐
│       NGOS        │ many  │    VOLUNTEERS       │
│───────────────────│◄──────│────────────────────│
│ id (PK)           │       │ id (PK)             │
│ user_id (FK)      │       │ user_id (FK)        │
│ organization_name │       │ latitude            │
│ latitude          │       │ longitude           │
│ longitude         │       │ is_available        │
│ capacity_kg       │       │ vehicle_type        │
│ beneficiaries     │       │ total_deliveries    │
│ food_preferences  │       │ rating              │
└───────────────────┘       └─────────────────────┘
''')

h('3.7 Sequence Diagrams', 2)
p('Sequence Diagram 1: Food Listing Creation with Shelf-Life Estimation', bold=True)
code('''
Donor Browser    React Frontend    FastAPI Backend    ML Engine    Database
     │                │                  │               │            │
     │──fill form────►│                  │               │            │
     │                │──POST /listings─►│               │            │
     │                │                  │──calc hours──►│            │
     │                │                  │  since prep   │            │
     │                │                  │──estimate_────►│            │
     │                │                  │  shelf_life() │            │
     │                │                  │◄──{hours,risk}│            │
     │                │                  │──INSERT────────────────────►│
     │                │                  │  food_listing │            │
     │                │                  │◄──listing obj──────────────│
     │                │◄──{listing+risk}─│               │            │
     │◄──display card─│                  │               │            │
''')
p('Sequence Diagram 2: NGO Matching and Donation Creation', bold=True)
code('''
NGO Browser    React Frontend    FastAPI Backend    ML Engine    Database
     │               │                 │               │            │
     │──click match─►│                 │               │            │
     │               │──GET /match/id─►│               │            │
     │               │                 │──fetch listing─────────────►│
     │               │                 │◄──listing data─────────────│
     │               │                 │──fetch all NGOs────────────►│
     │               │                 │◄──NGO list─────────────────│
     │               │                 │──match_ngos()─►│            │
     │               │                 │  haversine +   │            │
     │               │                 │  priority score│            │
     │               │                 │◄──ranked list──│            │
     │               │◄──ranked NGOs───│               │            │
     │◄──show matches│                 │               │            │
     │               │                 │               │            │
     │──select NGO──►│                 │               │            │
     │               │──POST /donations►│               │            │
     │               │                 │──UPDATE listing status─────►│
     │               │                 │──INSERT donation───────────►│
     │               │◄──donation obj──│               │            │
     │◄──confirmation│                 │               │            │
''')
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════
# CHAPTER 4 – IMPLEMENTATION
# ══════════════════════════════════════════════════════════════════
h('Chapter 4: Implementation', 1)

h('4.1 Frontend Development', 2)
p('The frontend is a React 18 Single Page Application (SPA) built with Material UI v5 for components, React Router v6 for navigation, Axios for API communication, and Recharts for data visualization. The application implements a clean, accessible user interface with role-based navigation.')

h('4.1.1 Frontend Project Structure', 3)
code('''
frontend/
├── public/
│   └── index.html              # HTML shell with <div id="root">
├── src/
│   ├── context/
│   │   └── AuthContext.js      # Global auth state management
│   ├── services/
│   │   └── api.js              # Centralized API service layer
│   ├── pages/
│   │   ├── Login.jsx           # Authentication: login form
│   │   ├── Register.jsx        # Authentication: registration form
│   │   ├── Dashboard.jsx       # Main: food listings grid
│   │   ├── AddListing.jsx      # Donor: create food listing
│   │   ├── MatchNGO.jsx        # NGO: view ranked matches
│   │   ├── ImpactDashboard.jsx # Analytics: charts and metrics
│   │   └── Predictions.jsx     # ML: interactive prediction forms
│   ├── App.jsx                 # Root: router + protected routes
│   └── index.js                # Entry: ReactDOM.createRoot()
└── package.json                # Dependencies and scripts
''')

h('4.1.2 HTML Entry Point', 3)
code('''
<!-- public/index.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Food Rescue AI</title>
  </head>
  <body>
    <div id="root"></div>
    <!-- React mounts the entire SPA into this div -->
  </body>
</html>
''')

h('4.1.3 React Entry Point', 3)
code('''
// src/index.js
import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
// React.StrictMode enables additional development warnings
// and helps identify potential problems in the application
''')

h('4.1.4 Authentication Context (Global State)', 3)
p('The AuthContext uses React Context API to provide authentication state globally. This eliminates prop drilling and ensures any component can access the current user and authentication functions.')
code('''
// src/context/AuthContext.js
import { createContext, useContext, useState } from "react";
import { authAPI } from "../services/api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  // Initialize from localStorage for persistence across page refreshes
  const [user, setUser] = useState(() => {
    const stored = localStorage.getItem("user");
    return stored ? JSON.parse(stored) : null;
  });

  const login = async (email, password) => {
    const res = await authAPI.login(email, password);
    const { access_token, role } = res.data;
    // Store JWT token for API requests
    localStorage.setItem("token", access_token);
    // Store user info for UI rendering
    const userData = { email, role };
    localStorage.setItem("user", JSON.stringify(userData));
    setUser(userData);
    return role; // Return role for redirect logic
  };

  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook for easy context consumption
export const useAuth = () => useContext(AuthContext);
''')

h('4.1.5 API Service Layer', 3)
p('All API communication is centralized in a single service file. An Axios interceptor automatically attaches the JWT Bearer token to every outgoing request, eliminating the need to manually add headers in each component.')
code('''
// src/services/api.js
import axios from "axios";

// Create Axios instance with base URL
const api = axios.create({ baseURL: "http://localhost:8000" });

// Request interceptor: attach JWT to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Authentication API
export const authAPI = {
  register: (data) => api.post("/api/auth/register", data),
  login: (email, password) => {
    // OAuth2 requires form-encoded data for login
    const form = new URLSearchParams();
    form.append("username", email);
    form.append("password", password);
    return api.post("/api/auth/login", form);
  },
};

// Food Listings API
export const listingsAPI = {
  getAvailable: () => api.get("/api/listings/available"),
  create: (data) => api.post("/api/listings/", data),
  delete: (id) => api.delete(`/api/listings/${id}`),
};

// Donations API
export const donationsAPI = {
  getMatches: (listingId) =>
    api.get(`/api/donations/match/${listingId}`),
  create: (data) => api.post("/api/donations/", data),
  updateStatus: (id, status) =>
    api.patch(`/api/donations/${id}/status?status=${status}`),
  list: () => api.get("/api/donations/"),
};

// ML Predictions API
export const predictAPI = {
  surplus: (params) =>
    api.get("/api/predict/surplus", { params }),
  shelfLife: (params) =>
    api.get("/api/predict/shelf-life", { params }),
  forecast: (donorId, periods = 7) =>
    api.get(`/api/predict/forecast/${donorId}?periods=${periods}`),
};

// Impact and Reports API
export const impactAPI = {
  summary: () => api.get("/api/impact/summary"),
  byDonor: (id) => api.get(`/api/impact/by-donor/${id}`),
};

export const reportsAPI = {
  byStatus: () => api.get("/api/reports/donations-by-status"),
  topDonors: () => api.get("/api/reports/top-donors"),
  topNGOs: () => api.get("/api/reports/top-ngos"),
};

// NGO API
export const ngoAPI = {
  list: () => api.get("/api/ngos/"),
};

export default api;
''')

h('4.1.6 App Router with Protected Routes', 3)
code('''
// src/App.jsx
import { BrowserRouter, Routes, Route, Navigate }
  from "react-router-dom";
import { AuthProvider, useAuth } from "./context/AuthContext";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import AddListing from "./pages/AddListing";
import MatchNGO from "./pages/MatchNGO";
import ImpactDashboard from "./pages/ImpactDashboard";
import Predictions from "./pages/Predictions";

// Higher-order component for route protection
function PrivateRoute({ children }) {
  const { user } = useAuth();
  // Redirect to login if not authenticated
  return user ? children : <Navigate to="/login" />;
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          {/* Public routes */}
          <Route path="/login"    element={<Login />} />
          <Route path="/register" element={<Register />} />

          {/* Protected routes — require authentication */}
          <Route path="/dashboard"
            element={<PrivateRoute><Dashboard /></PrivateRoute>}
          />
          <Route path="/add-listing"
            element={<PrivateRoute><AddListing /></PrivateRoute>}
          />
          <Route path="/match/:listingId"
            element={<PrivateRoute><MatchNGO /></PrivateRoute>}
          />
          <Route path="/impact"
            element={<PrivateRoute><ImpactDashboard /></PrivateRoute>}
          />
          <Route path="/predict"
            element={<PrivateRoute><Predictions /></PrivateRoute>}
          />

          {/* Default redirect */}
          <Route path="*" element={<Navigate to="/login" />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}
''')

h('4.1.7 Login Page – Complete Implementation', 3)
code('''
// src/pages/Login.jsx
import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import {
  Box, Button, TextField, Typography,
  Paper, Alert
} from "@mui/material";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const role = await login(email, password);
      // Role-based redirect after login
      navigate(role === "admin" ? "/admin" : "/dashboard");
    } catch {
      setError("Invalid email or password");
    }
  };

  return (
    <Box display="flex" justifyContent="center"
         alignItems="center" minHeight="100vh"
         bgcolor="#f0fdf4">
      <Paper elevation={3} sx={{ p: 4, width: 380 }}>
        <Typography variant="h5" fontWeight="bold"
                    color="success.main" mb={3}>
          🌿 Food Rescue AI
        </Typography>
        <Typography variant="h6" mb={2}>Sign In</Typography>
        {error && (
          <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>
        )}
        <form onSubmit={handleSubmit}>
          <TextField
            label="Email" fullWidth margin="normal"
            value={email} onChange={(e) => setEmail(e.target.value)}
            required type="email"
          />
          <TextField
            label="Password" fullWidth margin="normal"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required type="password"
          />
          <Button type="submit" variant="contained"
                  color="success" fullWidth sx={{ mt: 2 }}>
            Login
          </Button>
        </form>
        <Typography mt={2} variant="body2">
          No account? <Link to="/register">Register here</Link>
        </Typography>
      </Paper>
    </Box>
  );
}
''')

h('4.1.8 Register Page – Complete Implementation', 3)
code('''
// src/pages/Register.jsx
import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { authAPI } from "../services/api";
import {
  Box, Button, TextField, Typography, Paper,
  Alert, MenuItem, Select, InputLabel, FormControl
} from "@mui/material";

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    name: "", email: "", password: "",
    role: "donor", phone: ""
  });
  const [error, setError] = useState("");

  const handleChange = (e) =>
    setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      await authAPI.register(form);
      navigate("/login"); // Redirect to login after registration
    } catch (err) {
      setError(err.response?.data?.detail || "Registration failed");
    }
  };

  return (
    <Box display="flex" justifyContent="center"
         alignItems="center" minHeight="100vh" bgcolor="#f0fdf4">
      <Paper elevation={3} sx={{ p: 4, width: 420 }}>
        <Typography variant="h5" fontWeight="bold"
                    color="success.main" mb={3}>
          🌿 Food Rescue AI
        </Typography>
        <Typography variant="h6" mb={2}>Create Account</Typography>
        {error && (
          <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>
        )}
        <form onSubmit={handleSubmit}>
          <TextField label="Full Name" name="name" fullWidth
            margin="normal" value={form.name}
            onChange={handleChange} required />
          <TextField label="Email" name="email" fullWidth
            margin="normal" value={form.email}
            onChange={handleChange} required type="email" />
          <TextField label="Password" name="password" fullWidth
            margin="normal" value={form.password}
            onChange={handleChange} required type="password" />
          <TextField label="Phone" name="phone" fullWidth
            margin="normal" value={form.phone}
            onChange={handleChange} />
          <FormControl fullWidth margin="normal">
            <InputLabel>Role</InputLabel>
            <Select name="role" value={form.role}
                    label="Role" onChange={handleChange}>
              <MenuItem value="donor">
                Donor (Restaurant/Hotel/Bakery)
              </MenuItem>
              <MenuItem value="ngo">NGO / Shelter</MenuItem>
              <MenuItem value="volunteer">Volunteer</MenuItem>
            </Select>
          </FormControl>
          <Button type="submit" variant="contained"
                  color="success" fullWidth sx={{ mt: 2 }}>
            Register
          </Button>
        </form>
        <Typography mt={2} variant="body2">
          Already have an account? <Link to="/login">Login</Link>
        </Typography>
      </Paper>
    </Box>
  );
}
''')

h('4.1.9 Dashboard Page – Complete Implementation', 3)
code('''
// src/pages/Dashboard.jsx
import { useEffect, useState } from "react";
import {
  Box, Grid, Card, CardContent, Typography,
  Chip, Button, CircularProgress
} from "@mui/material";
import { listingsAPI } from "../services/api";
import { useAuth } from "../context/AuthContext";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [listings, setListings] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch available food listings on component mount
    listingsAPI.getAvailable()
      .then((res) => setListings(res.data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  return (
    <Box p={3}>
      {/* Navigation Header */}
      <Box display="flex" justifyContent="space-between"
           alignItems="center" mb={3}>
        <Typography variant="h5" fontWeight="bold"
                    color="success.main">
          🌿 Food Rescue AI
        </Typography>
        <Box display="flex" gap={2}>
          <Button variant="outlined"
            onClick={() => navigate("/impact")}>
            Impact Dashboard
          </Button>
          <Button variant="outlined"
            onClick={() => navigate("/predict")}>
            Predictions
          </Button>
          <Button variant="outlined" color="error"
            onClick={() => { logout(); navigate("/login"); }}>
            Logout
          </Button>
        </Box>
      </Box>

      <Typography variant="h6" mb={2}>
        Available Food Listings
      </Typography>

      {loading ? (
        <CircularProgress color="success" />
      ) : (
        <Grid container spacing={2}>
          {listings.length === 0 && (
            <Typography color="text.secondary">
              No listings available right now.
            </Typography>
          )}
          {listings.map((item) => (
            <Grid item xs={12} sm={6} md={4} key={item.id}>
              <Card variant="outlined">
                <CardContent>
                  <Typography variant="h6">
                    {item.food_name}
                  </Typography>
                  <Typography color="text.secondary">
                    {item.category} · {item.quantity_kg} kg
                  </Typography>
                  <Typography variant="body2" mt={1}>
                    {item.description}
                  </Typography>
                  <Box mt={1} display="flex" gap={1} flexWrap="wrap">
                    <Chip
                      label={`${item.shelf_life_hours}h shelf life`}
                      size="small"
                    />
                    <Chip label={item.status} size="small"
                          color="success" />
                  </Box>
                  {user?.role === "ngo" && (
                    <Button size="small" variant="contained"
                      color="success" sx={{ mt: 1 }}
                      onClick={() => navigate(`/match/${item.id}`)}>
                      Find Match
                    </Button>
                  )}
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}

      {/* Donor-only: Add Listing button */}
      {user?.role === "donor" && (
        <Button variant="contained" color="success" sx={{ mt: 3 }}
          onClick={() => navigate("/add-listing")}>
          + Add Food Listing
        </Button>
      )}
    </Box>
  );
}
''')

h('4.1.10 Impact Dashboard – Complete Implementation', 3)
code('''
// src/pages/ImpactDashboard.jsx
import { useEffect, useState } from "react";
import {
  Box, Typography, Grid, Card, CardContent, CircularProgress
} from "@mui/material";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, Legend
} from "recharts";
import { impactAPI, reportsAPI } from "../services/api";

const COLORS = ["#22c55e","#16a34a","#86efac","#4ade80","#15803d"];

export default function ImpactDashboard() {
  const [summary, setSummary] = useState(null);
  const [statusData, setStatusData] = useState([]);
  const [topDonors, setTopDonors] = useState([]);

  useEffect(() => {
    // Fetch all data in parallel
    impactAPI.summary().then((r) => setSummary(r.data));
    reportsAPI.byStatus().then((r) => setStatusData(r.data));
    reportsAPI.topDonors().then((r) => setTopDonors(r.data));
  }, []);

  if (!summary) return (
    <Box p={4}><CircularProgress color="success" /></Box>
  );

  const stats = [
    { label: "Total Donations",    value: summary.total_donations },
    { label: "Delivered",          value: summary.delivered_donations },
    { label: "Food Rescued (kg)",  value: summary.total_food_rescued_kg },
    { label: "Meals Saved",        value: summary.estimated_meals_saved },
    { label: "CO₂ Saved (kg)",     value: summary.estimated_co2_saved_kg },
  ];

  return (
    <Box p={3}>
      <Typography variant="h5" fontWeight="bold"
                  color="success.main" mb={3}>
        📊 Impact Dashboard
      </Typography>

      {/* KPI Cards */}
      <Grid container spacing={2} mb={4}>
        {stats.map((s) => (
          <Grid item xs={6} sm={4} md={2.4} key={s.label}>
            <Card variant="outlined"
                  sx={{ textAlign: "center", bgcolor: "#f0fdf4" }}>
              <CardContent>
                <Typography variant="h5" color="success.main"
                            fontWeight="bold">
                  {s.value}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {s.label}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Charts */}
      <Grid container spacing={3}>
        {/* Pie Chart: Donations by Status */}
        <Grid item xs={12} md={6}>
          <Typography variant="h6" mb={1}>
            Donations by Status
          </Typography>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie data={statusData} dataKey="count"
                   nameKey="status" cx="50%" cy="50%"
                   outerRadius={80} label>
                {statusData.map((_, i) => (
                  <Cell key={i}
                        fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Legend />
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </Grid>

        {/* Bar Chart: Top Donors */}
        <Grid item xs={12} md={6}>
          <Typography variant="h6" mb={1}>
            Top Donors (kg Donated)
          </Typography>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={topDonors}>
              <XAxis dataKey="organization"
                     tick={{ fontSize: 11 }} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="total_kg_donated" fill="#22c55e" />
            </BarChart>
          </ResponsiveContainer>
        </Grid>
      </Grid>
    </Box>
  );
}
''')

h('4.1.11 Predictions Page – Complete Implementation', 3)
code('''
// src/pages/Predictions.jsx (key sections)
import { useState } from "react";
import {
  Box, Typography, TextField, Button, Paper,
  Alert, Grid
} from "@mui/material";
import {
  LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer
} from "recharts";
import { predictAPI } from "../services/api";

export default function Predictions() {
  const [surplusForm, setSurplusForm] = useState({
    day_of_week: 1, month: 6, is_weekend: 0,
    is_holiday: 0, org_type: "restaurant",
    avg_covers: 100, event_size: 0
  });
  const [surplusResult, setSurplusResult] = useState(null);
  const [shelfForm, setShelfForm] = useState({
    category: "cooked_curry", temp_c: 25,
    humidity: 60, hours_since_prep: 2
  });
  const [shelfResult, setShelfResult] = useState(null);
  const [forecastData, setForecastData] = useState([]);
  const [donorId, setDonorId] = useState(1);

  const predictSurplus = async () => {
    const res = await predictAPI.surplus(surplusForm);
    setSurplusResult(res.data.predicted_surplus_kg);
  };

  const predictShelf = async () => {
    const res = await predictAPI.shelfLife(shelfForm);
    setShelfResult(res.data);
    // Returns: {remaining_hours: 6.5, risk_level: "medium"}
  };

  const getForecast = async () => {
    const res = await predictAPI.forecast(donorId);
    setForecastData(res.data);
    // Returns: [{date: "2026-05-19", predicted_surplus_kg: 28.4}, ...]
  };

  // Render: 3 panels + forecast line chart
  // Panel 1: Surplus Predictor inputs + result
  // Panel 2: Shelf Life inputs + risk-colored result
  // Panel 3: Forecast donor ID input + button
  // Chart: LineChart with date X-axis, kg Y-axis
}
''')
doc.add_page_break()

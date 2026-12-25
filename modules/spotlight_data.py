"""Hand-written Lesson Spotlight study guides, keyed by (module number, lesson number).

Each item is (question, answer, confirmed[, (image filename, caption)]).
Images live in modules/static/modules/img/. `confirmed` answers are ones the
practice quiz backs up; they render like Module 1's highlighted answers.
Unknown answers use "Don't know this one." to match the clean_spotlight convention.
"""

DONT_KNOW = "Don't know this one."

SPOTLIGHTS = {
    (2, 1): {
        'heading': 'Lesson 1 Spotlight — Welcome to the Beginning of Your Electrical Career!',
        'intro': (
            'Study guide answers for the 35 questions in your Lesson 1 spotlight. '
            'Answers the practice quiz confirms are highlighted.'
        ),
        'items': [
            ('What study habits are recommended to do well in this course?',
             "Develop consistent study habits, complete assignments on time, take notes, "
             "review lessons regularly, and ask questions when you don't understand something. "
             "Stay motivated and responsible.", False),
            ('What elements of the course are actually graded and contribute to your overall score?',
             f"{DONT_KNOW} When you retake a quiz, all attempts are averaged together to "
             "determine your final quiz score.", False),
            ('What is the minimum score needed to continue forward to the next lesson?',
             '75%. You must earn at least 75% on the assessment to advance.', True),
            ('What do PTSI, IBEW, NECA, and etA stand for?',
             'PTSI: ProTech Skills Institute. IBEW: International Brotherhood of Electrical '
             'Workers. NECA: National Electrical Contractors Association. etA: electrical '
             'training ALLIANCE.', False),
            ('Who is the current president of the IBEW? Who does the IBEW represent?',
             f"President: {DONT_KNOW} The IBEW represents electrical workers in various "
             "industries, protecting workers' interests and promoting excellence in the "
             "electrical industry.", False),
            ('Who is the CEO of NECA? Who does NECA represent?',
             f"CEO: {DONT_KNOW} NECA represents electrical contractors, which are the "
             "employers in the electrical construction industry.", False),
            ('Who is the executive director of the etA? What is the purpose of the etA? '
             'What are its responsibilities?',
             f"Executive director: {DONT_KNOW} The electrical training ALLIANCE is a "
             "partnership between the IBEW and NECA. Its purpose is to provide high-quality "
             "electrical training, and it provides local training centers with the resources "
             "needed to deliver high-quality electrical education and instruction.", False),
            ('Name the different industries represented by the IBEW.',
             'Electrical construction, utilities, telecommunications, manufacturing, '
             'broadcasting, railroads, and government.', False),
            ('Are the majority of NECA members large, medium, or small contractors?',
             DONT_KNOW, False),
            ('Approximately how many electrical contractors are members of NECA?',
             DONT_KNOW, False),
            ('How many members does the IBEW approximately represent?',
             DONT_KNOW, False),
            ('What do JATC and AJATC stand for, and what electrical specialties do they each represent?',
             'JATC: Joint Apprenticeship and Training Committee, commonly associated with '
             'inside electrical construction training. AJATC: Area Joint Apprenticeship and '
             'Training Committee, commonly associated with outside electrical construction '
             'training, including linework. Exact program arrangements can vary.', False),
            ('When referring to the IBEW-NECA partnership, which one is management? Which one is labor?',
             'IBEW = labor (electrical workers). NECA = management (electrical '
             'contractors/employers). Together, they support the electrical training ALLIANCE.',
             False),
            ('Why should you take pride in being accepted into this apprenticeship?',
             'You have earned an opportunity to receive professional training, develop '
             'valuable skills, and build a career in the electrical industry. The '
             'apprenticeship is a significant investment in your future.', False),
            ('What does your apprenticeship program expect of you in return for providing '
             'top-notch training at little cost to you?',
             'Responsibility, commitment, hard work, good attendance, a positive attitude, and '
             'consistent effort in both classroom and on-the-job training.', False),
            ('What disability did not stop an IBEW Apprentice of the Year from becoming a '
             'successful electrical worker?',
             DONT_KNOW, False),
            ('Why was the 2018 Journeyman of the Year inspired to participate in Electrical '
             'Workers Without Borders?',
             DONT_KNOW, False),
            ('What personal traits should you have to succeed in this apprenticeship? What '
             'traits will not lead to success?',
             'Successful traits: responsibility, motivation, willingness to learn, and a '
             'positive attitude. Unsuccessful traits: irresponsibility, a poor attitude, lack '
             'of effort, and picking up negative habits from coworkers. You do not need to be '
             'a math genius or unusually intelligent to succeed.', False),
            ('Approximately how many IBEW-NECA affiliated training centers exist in the US today?',
             DONT_KNOW, False),
            ("Why doesn't every AJATC/JATC in North America offer the same benefits, wages, "
             "policies, and training opportunities?",
             'Local apprenticeship programs operate in different geographic areas with '
             'different labor agreements, economic conditions, employer needs, and available '
             'electrical specialties.', False),
            ('How are all electrical training ALLIANCE-affiliated apprenticeship programs alike?',
             'They share the goal of developing skilled electrical workers through structured '
             'classroom instruction and supervised on-the-job training.', False),
            ('Why is it important to teach the same standardized curriculum around the country?',
             'Standardized training helps apprentices develop consistent electrical knowledge, '
             'safety awareness, and technical skills no matter where they train.', False),
            ('What type of work are electrical linemen responsible for? What are their working '
             'conditions like?',
             'They construct, maintain, and repair outdoor electrical power distribution and '
             'transmission systems. They commonly work outdoors, sometimes at heights and in '
             'challenging weather.', False),
            ('What type of work are inside wiremen responsible for? What are their working '
             'conditions like?',
             'They install and maintain electrical systems in commercial and industrial '
             'facilities, including lighting, receptacles, motors, heating equipment, and '
             'energy control systems. They work in commercial buildings, industrial '
             'facilities, and construction environments.', False),
            ('What type of work are installer technicians responsible for? What are their '
             'working conditions like?',
             'They install low-voltage cabling systems used for voice, video, data, and '
             'signaling. They often work in offices, commercial buildings, and other '
             'facilities that need communication networks.', False),
            ('What type of work are residential wiremen responsible for? What are their '
             'working conditions like?',
             'They install and maintain electrical systems in homes, including lighting, '
             'outlets, computer networks, energy management systems, security systems, and '
             'fire alarms. They commonly work in houses and residential construction.', False),
            ('What year of your apprenticeship is a make-it-or-break-it time for success?',
             "The first year. It's when you develop the work habits, responsibility, and "
             'foundational skills you need throughout your career.', False),
            ('Approximately what percentage of electrical apprentices drop or fail out during '
             'the first year? What are the common reasons?',
             '20–50%. Common reasons include poor attendance, lack of motivation, failing to '
             'complete assignments, difficulty balancing work and school, and irresponsible '
             'behavior.', True),
            ('What characteristics should you look for in a mentor?',
             'An experienced electrical worker who is knowledgeable, patient, responsible, '
             'safety-conscious, professional, and willing to teach. Not every Journey-level '
             'worker is necessarily a good mentor.', False),
            ('Why do unions exist?',
             '(1) To create power through solidarity; (2) to provide opportunities for '
             'workers; (3) to uphold high standards of excellence.', True),
            ('Is hazing of apprentices allowed?',
             'No. Hazing, harassment, and bullying are not acceptable. Apprentices should be '
             'treated with respect and given a safe learning environment.', False),
            ('What practices help develop and demonstrate responsibility? How is '
             'responsibility developed?',
             'Responsibility is developed through lifelong practice. Examples include arriving '
             'on time, completing assignments, following instructions, owning your mistakes, '
             'and consistently fulfilling your obligations.', False),
            ('What specific trades can be offered through a lineman apprenticeship program?',
             'Under the journeyworker lineman category: traffic systems technicians, '
             'transmission technicians, and tree trimmer technicians.', True),
            ('Where are JATC and AJATC apprenticeship programs generally located?',
             'Multiple locations in every state and Canada.', True),
            ('Which electrical apprenticeship program takes 4–5 years to complete? Which '
             'programs take 3 years?',
             '3 years: residential wireman, substation technician, and traffic signal '
             'technician. Inside wireman and outside lineman apprenticeships commonly take '
             'about 4–5 years, depending on the program.', True),
        ],
    },
    (2, 2): {
        'heading': 'Lesson 2 Spotlight — Preparing for Your Apprenticeship',
        'intro': (
            'Study guide answers for the 50 questions in your Lesson 2 spotlight. '
            'Answers the practice quiz confirms are highlighted.'
        ),
        'items': [
            ('What are the three main things you are required to have to successfully begin your apprenticeship?',
             'Appropriate tools, appropriate clothing and footwear, and reliable transportation.', True),
            ('What does "reliable transportation" mean?',
             "Dependable transportation that gets you to work and school on time, every time, "
             "no matter where you are assigned. You don't have to own a car, but your "
             "transportation must be available whenever you need it. Public transportation may "
             "not count if jobs are outside its service area.", False),
            ('What type of tools should you have when beginning your apprenticeship? Be able to '
             'identify the different tools represented in the sample tool lists provided.',
             "High-quality, professional-grade hand tools required by your program. Common "
             "examples: lineman's pliers, long-nose pliers, wire strippers, and screwdrivers. "
             "Use your JATC's tool list as the authority.", False),
            ('In general, who is responsible for paying for your tools?',
             'The apprentice. You are responsible for purchasing the necessary hand tools.', True),
            ('What factors impact the life and longevity of your tools?',
             'Tool quality, proper use, regular maintenance, cleaning, and storage.', False),
            ('What are the differences between cheap or used tools and higher-quality tools? Why '
             'are cheap tools not recommended?',
             'High-quality tools are designed for professional use and can last many years with '
             'proper care. Cheap, substandard tools break or wear out more easily, need frequent '
             'replacement, and can create safety risks.', True),
            ('How should you care for your tools and where should they be stored?',
             'Keep tools clean, dry, and properly maintained, and store them securely in a '
             'toolbox or tool bag. Inspect them regularly and replace damaged tools.', False),
            ('What are the biggest safety hazards that electrical workers face?',
             'Electrical shocks, fires, and trips and falls.', True),
            ('What do we call the companies the etA has created partnerships with that '
             'manufacture tools, PPE, and electrical equipment?',
             DONT_KNOW, False),
            ('What alternate name are side-cutting pliers sometimes called? What are long-nose '
             'pliers sometimes called?',
             "Side-cutting pliers: lineman's pliers. Long-nose pliers: needle-nose pliers.", False),
            ('What electrical specialty requires a six-foot folding ruler?',
             DONT_KNOW, False),
            ('Why are good-quality work boots important? What can result from wearing cheap, '
             'inappropriate footwear?',
             'Good-quality safety boots give you the maximum injury protection needed on the '
             'job. Inappropriate footwear increases the risk of foot injuries, slips, falls, and '
             'discomfort during long workdays.', True),
            ('What label should you look for when purchasing work boots? What symbols indicate '
             'electrical safety?',
             'Look for boots that meet ASTM safety standards (ASTM F2413). The EH marking means '
             'Electrical Hazard, identifying footwear tested for electrical hazard protection.',
             False,
             ('astm-boot-label.jpg',
              'Example boot label: ASTM F2413-18, M/I/C (impact and compression safety toe), '
              'EH (Electrical Hazard). It is usually found inside the boot on the tongue or lining.')),
            ('How many volts does OSHA require work boots to withstand?',
             'EH-rated footwear under ASTM F2413 is tested to withstand 18,000 volts for one '
             'minute under dry conditions. EH boots are secondary protection only and do not '
             'make it safe to contact energized equipment.', False),
            ('How do you read an ASTM work boot label? Where is it located?',
             'Look for the ASTM standard, the safety-toe markings, and the EH marking if '
             'electrical-hazard protection is required. The label is usually inside the boot, '
             'often on the tongue or lining.', False),
            ('What time of year should you apply sunblock to avoid sun damage?',
             'Year-round whenever you work outdoors and are exposed to UV radiation, including '
             'winter.', False),
            ('What are the two types of safety toe caps? Which is strongest? Can electrical '
             'workers wear both?',
             "Steel toe and composite toe. Both can meet the same ASTM impact and compression "
             "ratings, so neither is automatically stronger. Electrical workers can wear either "
             "type when the complete boot meets the job's safety requirements.", False),
            ('Who are apprentices paired with on the job to learn the electrical trade?',
             'A Journey-level Electrical Worker, who is responsible for teaching you new skills.',
             True),
            ("What must the contractor provide to help ensure workers' safety? What must the "
             "apprentice purchase?",
             'Contractors generally must provide required workplace protective equipment and '
             'safety measures. Apprentices must purchase their required hand tools, and usually '
             'personal items such as appropriate work boots.', False),
            ('What clothing is appropriate or inappropriate to wear on the job?',
             "Appropriate: required work pants, approved work boots, properly fitted work "
             "clothing, and required protective clothing. Inappropriate: shorts when prohibited, "
             "sneakers when safety boots are required, loose clothing near moving equipment, and "
             "anything that violates safety rules. Follow your JATC's and contractor's dress "
             "requirements.", False),
            ('What does it mean to dress professionally? Why is appearance important?',
             'Wear clean, appropriate work clothing and required safety equipment. Your '
             'appearance reflects professionalism, responsibility, and respect for the trade. If '
             'a Journey-level worker dresses differently from what you were told, ask your '
             'training director why instead of copying them.', False),
            ('In what ways might classroom training be held?',
             'In person, online, or a combination of both.', False),
            ('What federal agency audits apprenticeship programs to ensure compliance with '
             'Standards of Apprenticeship?',
             'The U.S. Department of Labor (DOL).', True),
            ('What are Standards of Apprenticeship? What is their purpose?',
             'Written rules that establish how an apprenticeship program operates, covering '
             'training requirements, supervision, wages, progression, and program '
             'responsibilities. Their purpose is to ensure consistent, structured apprenticeship '
             'training.', False),
            ('What policy explains your on-the-job responsibilities and consequences for '
             'violations?',
             DONT_KNOW, False),
            ('What is a work report? Why is it required? Who requires it? Why must it be accurate?',
             'Documentation you submit regularly to the JATC showing the hours you spent '
             'practicing specific skills on the job. The JATC requires it to track your '
             'on-the-job training and verify you are getting the required experience. It must '
             'be accurate because incorrect records misrepresent your training hours and '
             'progress.', True),
            ('How often must work reports be submitted? What happens if you fail to submit them?',
             f"Exact schedule: {DONT_KNOW} They must be submitted regularly. Failing to submit "
             "them may lead to disciplinary action or delays in your progression, depending on "
             "your JATC's policies.", False),
            ('Why is it important to stay clean and sober throughout your apprenticeship?',
             'Electrical work requires concentration, coordination, sound judgment, and safety '
             'awareness. Impairment endangers you and your coworkers and can cost you your '
             'apprenticeship.', False),
            ('What is the purpose of substance abuse policies?',
             'To maintain a safe workplace, prevent impairment-related incidents, and set '
             'expectations and consequences for substance use.', False),
            ('What policy explains grading, excused and unexcused absences, and minimum passing '
             'scores?',
             DONT_KNOW, False),
            ('What category of policies explains program completion, communication, scholarship '
             'loan agreements, and military accommodations?',
             DONT_KNOW, False),
            ('Who is responsible for knowing and remembering all apprenticeship policies?',
             'You, the apprentice.', False),
            ('How do you earn promotions?',
             "By meeting your program's progression requirements, which may include classroom "
             "performance, required training hours, satisfactory work evaluations, and "
             "following program policies.", False),
            ('What are the recommendations for succeeding in the classroom?',
             'Keeping up with coursework and meeting due dates is vitally important. Attend '
             'class, study regularly, use your syllabus, complete assignments on time, ask '
             'questions, and keep a positive attitude. There are no shortcuts.', True),
            ('What is the role of the training director? When should you consult them?',
             'The training director/JATC handles apprentice assignments, transfers, and '
             'reassignments. Consult the training director or their designee about problems '
             'with instructors or your contractor, and other apprenticeship matters.', True),
            ('What is the role of an instructor?',
             'To teach and demand good classroom and lab performance from all apprentices.', True),
            ('Who is responsible for governing the program and ensuring compliance with its '
             'Standards of Apprenticeship?',
             'The Joint Apprenticeship and Training Committee (JATC).', False),
            ('What are the responsibilities of the joint committee?',
             'It oversees apprenticeship administration, training standards, apprentice '
             'progress, and program compliance, and (through the training director) assigns and '
             'reassigns apprentices.', False),
            ('Is your apprenticeship program for-profit or nonprofit?',
             'Nonprofit.', False),
            ("Who should you consult about apprenticeship problems? Who should you contact if "
             "you don't understand classwork?",
             'Apprenticeship problems: the training director or their designee. Classwork: start '
             'with your instructor. IBEW membership issues: the union hall.', False),
            ('What are possible consequences of failing to progress satisfactorily?',
             'Depending on program policy: warnings, additional training requirements, delayed '
             'advancement, probation, or dismissal from the apprenticeship.', False),
            ('How many committee members can JATCs have? AJATCs?',
             DONT_KNOW, False),
            ('What two organizations partnered to make this apprenticeship program possible?',
             'The IBEW and NECA.', True),
            ('What percentage of committee representatives are appointed by labor and management?',
             '50% by the IBEW (labor) and 50% by NECA (management).', True),
            ('How often do JATCs typically meet?',
             'Monthly.', True),
            ('What type of jurisdiction does the typical JATC operate within? AJATC?',
             "JATC: a local union's geographic jurisdiction. AJATC: regional, encompassing "
             "multiple contiguous states. A jurisdiction is the geographic area within which a "
             "local union operates.", True),
            ('What effect does a positive attitude have on your work environment? What about a '
             'negative attitude?',
             'You must take orders and execute them with a positive attitude. A positive '
             'attitude encourages teamwork, learning, and productivity; a negative attitude '
             'damages morale, creates conflict, and makes learning harder.', False),
            ('Are NECA contractors typically general contractors? What is the difference between '
             'a general contractor and a subcontractor?',
             'No. NECA electrical contractors typically work as specialty contractors or '
             'subcontractors. A general contractor manages the overall construction project; a '
             'subcontractor performs specialized work, such as electrical installation.', False),
            ('What is a union steward?',
             'The union representative on the jobsite who helps workers understand and enforce '
             'their collective bargaining agreement and assists with workplace concerns. For '
             'problems with your contractor, talk to the steward or the training director '
             '(or their designee).', False),
            ('Who is responsible for issuing work assignments to apprentices?',
             'The training director/JATC, which handles assignments, transfers, and '
             'reassignments between jobs or contractors.', True),
        ],
    },
    (2, 3): {
        'heading': 'Lesson 3 Spotlight — The Economics of Working in Construction',
        'intro': (
            'Study guide answers for the 50 questions in your Lesson 3 spotlight. '
            'Answers the practice quiz confirms are highlighted.'
        ),
        'items': [
            ('How many work hours per week is your apprenticeship program required to provide?',
             DONT_KNOW, False),
            ('What factors have the biggest impact on the availability of jobs in the electrical '
             'industry?',
             'The economy, construction demand, available projects, interest rates, and seasonal '
             'conditions.', False),
            ('Why is learning money management skills so important?',
             'So you always know exactly how much money is coming in and going out, and can '
             'control your spending to meet your financial goals and priorities.', True),
            ('In general, do you earn sick leave and vacation days in the construction industry?',
             DONT_KNOW, False),
            ('What directly impacts the amount of work available? Why might construction work '
             'become scarce?',
             'Construction demand and economic conditions. Work may slow because of economic '
             'downturns, project cancellations, reduced investment, bad weather, or seasonal '
             'changes.', False),
            ('What are examples of learning money management the hard way?',
             'Bankruptcy, eviction, and vehicle repossession.', True),
            ('What credit card service has the highest interest rate?',
             'Cash advances. They usually carry higher interest rates than ordinary purchases '
             'and often start charging interest immediately.', False),
            ('What is a collective bargaining agreement (CBA)? What does it contain?',
             'A negotiated contract between a labor union and an employer or group of '
             'employers. It sets employment terms such as wages, benefits, working hours, '
             'overtime, and workplace conditions.', False),
            ('What four steps are required for creating a successful financial plan, and in what '
             'order?',
             '(1) Decide on financial goals; (2) determine your current financial standing; '
             '(3) develop a financial plan and budget; (4) put the plan into action.', True),
            ('What are examples of good money management skills?',
             'Budgeting, saving more and spending less, paying off debt, setting financial '
             'goals, and paying bills on time (for example, with automatic online payments).',
             True),
            ('Why is an emergency fund important? How much should you save? What is the bare '
             'minimum?',
             f'An emergency fund covers unexpected expenses and periods without work. A common '
             f'recommendation is 3–6 months of essential living expenses. Course\'s bare '
             f'minimum: {DONT_KNOW}', False),
            ('What do you get when you subtract debts from assets?',
             'Net worth. Net worth = assets − liabilities. For example, $20,000 in assets minus '
             '$5,000 in debts equals $15,000 in net worth.', False),
            ('How do you calculate your income?',
             'Multiply your hourly wage by the hours worked to get gross earnings, plus any '
             'overtime or other pay. Take-home income is what remains after taxes and '
             'deductions.', False),
            ('What is a credit score? What scale is used?',
             'A number representing your credit risk based on your credit history. FICO scores '
             'range from 300 to 850.', False),
            ('What five factors determine your credit score? Which has the greatest impact?',
             '(1) Payment history; (2) amount of debts owed; (3) length of credit history; '
             '(4) types of credit; (5) new credit. Payment history has the greatest impact.',
             True),
            ('When is your credit report checked? What is the difference between hard and soft '
             'inquiries?',
             'When you apply for loans, credit cards, housing, or certain services. A hard '
             'inquiry happens when you apply for credit and may lower your score; a soft '
             'inquiry is a review that does not affect your score.', False),
            ('What results from managing credit responsibly?',
             'A stronger credit history, better loan terms, lower borrowing costs, and greater '
             'financial opportunities.', False),
            ('What percentage of your credit card balance could be charged in interest? How does '
             'your credit score affect interest rates?',
             'About 20% every month you don\'t pay off your balance. A better credit score '
             'helps you qualify for lower interest rates.', True),
            ('Name the three major credit bureaus.',
             'Experian, Equifax, and TransUnion.', True),
            ('What credit card service allows you to withdraw cash immediately at a very high '
             'interest rate?',
             'A cash advance.', False),
            ('What are red flags indicating financial trouble?',
             'Missing bill payments, regularly spending more than you earn, relying on credit '
             'cards for necessities, growing debt, and having no emergency savings.', False),
            ('How often should you review your credit report? Why?',
             'At least once a year, to catch errors, suspicious activity, and changes to your '
             'credit history.', False),
            ('Who can report delinquent payments and debts to credit bureaus?',
             'Credit card companies, lenders, debt collectors, and other organizations that '
             'furnish credit information.', False),
            ('What is a payday loan? Why is it a bad idea?',
             'A short-term, high-cost loan due on your next payday; you give the lender access '
             'to your checking account. Borrowing $500 at $20 per $100 means $600 is taken on '
             'payday. The high fees make financial problems worse.', True),
            ('What forms do payday lenders take? Where are they commonly found, and why?',
             'Corner-store lenders, instant online loans, and mobile apps. They concentrate in '
             'blue-collar/working-class areas to target people in a financial crisis, low on '
             'hope and desperate, or living paycheck-to-paycheck.', True),
            ('What kinds of fees do payday lenders charge?',
             'Very high borrowing fees, such as $20 for every $100 borrowed.', True),
            ('What physical ailments are often caused by stress?',
             'Headaches, muscle tension, fatigue, sleep problems, and digestive problems.', False),
            ('Name unhealthy habits that may indicate financial or debt stress.',
             'Smoking, drug and alcohol abuse, gambling, and overeating.', True),
            ('Should you make significantly large, costly purchases during your apprenticeship? '
             'Why?',
             'No. A common mistake is buying a big, brand-new truck because your wages are '
             'increasing. Large payments become hard to afford during periods without work.',
             True),
            ('What is the largest financial investment you will probably make?',
             'Buying a home.', False),
            ('What is the first thing you should do when preparing to buy a home?',
             'Research lenders, financial guidance, and the homebuying process.', True),
            ('What can the right lender help you determine before purchasing a home?',
             'Your financial qualifications, credit situation, down payment needs, and '
             'borrowing options.', False),
            ('What are reserve funds? What accounts hold them? Why are they needed?',
             'Savings kept available for unexpected expenses or future needs. They are held in '
             'checking, savings, or money market accounts (not investment accounts). They give '
             'you financial security when emergencies happen.', True),
            ('What percentage is recommended for a down payment on a home?',
             f'Course\'s recommendation: {DONT_KNOW} The traditional benchmark is 20%, though '
             f'many mortgage programs allow less.', False),
            ('How does your down payment affect your monthly mortgage payments?',
             'A larger down payment means borrowing less, which lowers your monthly payments. A '
             'smaller down payment means a larger loan and higher payments.', False),
            ('Who tells you the maximum mortgage loan amount you qualify for?',
             'A mortgage lender.', True),
            ('Should you buy a home for the maximum loan amount you qualify for? Why?',
             'Not necessarily. The maximum may leave too little money for savings, maintenance, '
             'emergencies, and other expenses.', False),
            ('What federal agency helps first-time homebuyers qualify for mortgages with low '
             'down payments?',
             'The Federal Housing Administration (FHA).', False),
            ('What is a balloon loan?',
             'A loan with smaller regular payments followed by one large final payment (the '
             'balloon payment).', False),
            ('What is an adjustable-rate mortgage (ARM)?',
             'A mortgage with a slightly lower starting interest rate and lower initial fees '
             'that stays fixed for a set time (e.g., 3, 5, 7, or 10 years), after which the '
             'rate varies.', True),
            ('What is a 5/1 adjustable-rate mortgage? How does it work?',
             'The rate is fixed for the first 5 years, then adjusts once per year. Your monthly '
             'payment may rise or fall when the rate changes.', False),
            ('What should be your first step when buying a vehicle?',
             'Thoroughly research the vehicle you want online along with what you can afford, '
             'and look for the best sticker price based on Kelley Blue Book values.', True),
            ('How can you determine whether you can afford a down payment and monthly vehicle '
             'payments?',
             'Make regular monthly payments into a savings account for a few months before '
             'buying to see if you can afford them.', True),
            ('Who usually offers the best vehicle financing deals?',
             f'{DONT_KNOW} Credit unions often offer competitive rates.', False),
            ('How can you reduce monthly car payments and pay the loan off early?',
             'Sell or trade in your old vehicle and put the proceeds toward the down payment to '
             'lower monthly payments. Make the largest monthly payments possible to shorten the '
             'loan so the car costs less in the long run.', True),
            ('Which website provides benefits, discounts, and financial advice exclusively for '
             'union members?',
             f'{DONT_KNOW} Possibly Union Plus.', False),
            ('What is ENERGY STAR, and how can it save money?',
             'A U.S. energy-efficiency certification program. Using ENERGY STAR-certified '
             'appliances uses less electricity, lowering utility bills and housing costs.', True),
            ('What is unemployment insurance? Why is it important?',
             'A federal-state insurance safety net that provides weekly payments to workers '
             'laid off through no fault of their own. It provides income during periods of '
             'unemployment.', True),
            ('Who qualifies for unemployment insurance? What is the maximum number of weeks in '
             'most states?',
             'Workers laid off through no fault of their own who meet state earnings and work '
             'history requirements. Most states provide up to 26 weeks; some provide fewer.',
             True),
            ('Does unemployment insurance replace all your wages? Is it enough to survive on?',
             'No. It replaces only part of your previous wages, which is one reason an '
             'emergency fund is important.', False),
        ],
    },
    (2, 4): {
        'heading': 'Lesson 4 Spotlight — The Organized Electrical Industry',
        'intro': (
            'Study guide answers for the 80 questions in your Lesson 4 spotlight. '
            'Answers the practice quiz confirms are highlighted.'
        ),
        'items': [
            # Part 1 — History of the Labor Movement
            ('Why is it important to learn about the history of the labor movement?',
             'To understand why unions were created, recognize how organized labor helped shape '
             'American workplace laws and practices, and appreciate the continuing importance of '
             "protecting workers' social and economic interests.", True),
            ('Labor unions have been the only significant institutions that represent the rights '
             'of whom?',
             'Working people, particularly employees seeking collective representation against '
             'powerful employers.', False),
            ('Who was and continues to be a driving force behind employment-related social issues '
             'in this country?',
             'The American labor movement and labor unions, which have advocated for improved '
             'wages, working conditions, worker protections, and economic opportunities.', False),
            ('What was the name of the first national labor union?',
             'The Knights of Labor, founded in 1869.', False),
            ('What does a "closed shop" refer to?',
             'A workplace where employees must already be union members before being hired. '
             'Closed-shop agreements are generally prohibited under federal labor law.', False),
            ('What were yellow-dog contracts?',
             'Employment agreements requiring workers to promise not to join or participate in '
             'labor unions as a condition of employment.', False),
            ('What working conditions concerned the labor movement in the early 20th century?',
             'Low wages, excessive working hours, dangerous workplaces, child labor, lack of job '
             'security, and limited worker protections.', False),
            ('What is the Fair Labor Standards Act?',
             'A federal law passed in 1938 establishing protections for minimum wages, overtime '
             'pay, child labor, and recordkeeping.', False),
            ('What was the American Federation of Labor? Who did it represent? Who was its first '
             'president?',
             'A federation of labor unions established in 1886. It primarily represented skilled '
             'craft workers. Its first president was Samuel Gompers.', True),
            ("What were the AFL's priorities? Why did it primarily accept skilled craft unions?",
             'The AFL practiced bread-and-butter unionism, focusing on higher wages, shorter '
             'working hours, and better working conditions rather than broad political and social '
             'reform. Samuel Gompers believed skilled workers had greater bargaining power because '
             'employers could not easily replace them. Promoting specific social, political, and '
             'economic policies was not a priority.', True),
            ('How did the Knights of Labor and the AFL differ?',
             'The Knights of Labor organized a broad range of skilled and unskilled workers and '
             'pursued wider social reforms. The AFL primarily organized skilled craft workers and '
             'focused on wages, hours, and working conditions.', False),
            ('What two historical events in the early 20th century caused a sharp decline in '
             'union membership?',
             '1. The economic downturn following World War I (1918–1920s). 2. The Great '
             'Depression beginning in the early 1930s. Both contributed to unemployment, economic '
             'hardship, and declining union membership.', False),
            ('Which U.S. president supported unions because strong unions would balance the power '
             'of big business?',
             'Franklin D. Roosevelt (FDR).', True),
            ('Which labor organization was associated with socialists or anarchists?',
             'The Knights of Labor.', True),
            ('What type of workers did the Congress of Industrial Organizations represent?',
             'Primarily unskilled industrial workers.', True),
            ('What type of union activities did Samuel Gompers oppose?',
             "Radical political and social movements, particularly socialism and anarchism, as "
             "strategies for advancing workers' rights. He preferred collective bargaining and "
             "practical economic improvements.", False),
            ('What relationship did the AFL and CIO have before merging? When did they merge?',
             'They were competing labor federations with different approaches to organizing '
             'workers. They merged in 1955, creating the AFL-CIO.', False),
            ('What is the National Labor Relations Act (NLRA)? What is its purpose?',
             "Also called the Wagner Act, passed in 1935. It protects eligible private-sector "
             "employees' rights to organize, form unions, and bargain collectively with their "
             "employer. Its passage was a huge win for the labor movement. It does not apply to "
             "agricultural workers.", True),
            ('What is the Taft-Hartley Act? What is its purpose?',
             'The Labor Management Relations Act of 1947, which amended the NLRA. It added '
             'restrictions on certain union activities, addressed unfair labor practices by '
             'unions, and permitted states to enact right-to-work laws.', False),
            ('What are right-to-work laws?',
             'State laws that prohibit requiring employees to join a union or pay union dues or '
             'fees as a condition of employment. They do not eliminate unions or collective '
             'bargaining.', False),
            ("What type of unions grew dramatically following President Kennedy's executive order "
             "promoting unionism?",
             'Federal public-sector employee unions.', False),
            ('Who do public-sector unions represent?',
             'Government employees at the federal, state, and local levels, such as teachers, '
             'firefighters, and other public employees.', False),
            ('Which labor organization won major workplace improvements and victories in the '
             'early 1900s?',
             'The American Federation of Labor (AFL). It successfully fought for shorter working '
             'hours, higher wages, and improved working conditions.', False),
            ('What was the New Deal? What was its purpose?',
             'A series of programs and reforms introduced under President Franklin D. Roosevelt '
             'during the Great Depression. Its goals included economic recovery, financial '
             'reform, employment opportunities, and stronger protections for workers.', False),
            ('Why are labor unions still important today? How do they balance corporate power?',
             'Unions provide workers with a collective voice, help balance employer and employee '
             'bargaining power, and advocate for policies intended to improve working conditions '
             'and economic opportunities for both union and nonunion workers.', False),
            # Part 2 — Labor Organizations and IBEW History
            ("What is North America's Building Trades Unions?",
             "North America's Building Trades Unions (NABTU) is an alliance of construction "
             "trade unions representing skilled workers across the United States and Canada.",
             False),
            ('Labor unions have a similar structure to what other type of organization?',
             'Large corporations. However, unlike corporations, labor unions operate through a '
             'democratic organizational structure, where members elect representatives and vote '
             'on important issues.', False),
            ('What does AFL-CIO stand for? What role does it play?',
             "American Federation of Labor and Congress of Industrial Organizations. It is a "
             "federation of labor unions that advocates for workers' interests, labor "
             "protections, and economic opportunities.", False),
            ('What was NAFTA? What effect did it have on the U.S. economy?',
             'The North American Free Trade Agreement between the United States, Canada, and '
             'Mexico, which took effect in 1994. It led to manufacturing job losses and negative '
             'effects on some American workers.', True),
            ('What is the National Apprenticeship Act? What was its alternate name, purpose, and '
             'year?',
             'Also called the Fitzgerald Act, passed in 1937. It established a federal framework '
             'for promoting and supporting apprenticeship programs and protecting apprenticeship '
             'standards.', False),
            ('What type of labor organizations provide registered apprenticeships with quality '
             'training, jobs, and fair pay?',
             'Building and construction trade unions, including IBEW-affiliated apprenticeship '
             'programs.', False),
            ('Who was Henry Miller? Why was he important? What type of electrical worker was he?',
             'A traveling electrical lineman and a founder of the National Brotherhood of '
             'Electrical Workers (NBEW), the predecessor of the IBEW. He traveled across the '
             'country organizing electrical workers and helping establish the union.', True),
            ('Who was the first president of the NBEW? Where was it founded?',
             'Henry Miller. The NBEW was founded in St. Louis, Missouri, in 1891.', False),
            ('Which U.S. court supported the authority of the IBEW Constitution in 1963?',
             DONT_KNOW, False),
            ('What is the highest governing body of the IBEW?',
             'The IBEW International Convention, where delegates make major decisions for the '
             'union.', False),
            ('Who is the chief administrative officer of the IBEW?',
             'The International President.', False),
            ('How many representatives sit on the IBEW International Executive Council? What is '
             'its purpose?',
             f'Number: {DONT_KNOW} The International Executive Council oversees union affairs and '
             'carries out responsibilities established by the IBEW Constitution.', False),
            ('How many members sit on the International Executive Council? How often does it '
             'meet?',
             DONT_KNOW, False),
            ('How many IBEW vice-presidential districts are in North America?',
             DONT_KNOW, False),
            ('Where is the IBEW International Office located?',
             'Washington, D.C.', True),
            ('What responsibilities do IBEW local unions have?',
             'Representing members within their jurisdictions, negotiating and administering '
             'collective bargaining agreements, addressing workplace concerns, and upholding '
             'union standards.', False),
            ('Who is the current IBEW International President? What is their role?',
             f'Name: {DONT_KNOW} The International President leads the union, oversees its '
             'administration, and represents the organization nationally and internationally.',
             False),
            ('Who is the current IBEW International Secretary-Treasurer? What is their role?',
             f'Name: {DONT_KNOW} The International Secretary-Treasurer oversees financial, '
             'recordkeeping, and administrative responsibilities.', False),
            ('What other labor organizations is the IBEW affiliated with?',
             "The AFL-CIO and North America's Building Trades Unions (NABTU).", False),
            ('What business is conducted during the IBEW International Convention?',
             "Delegates consider union policies, constitutional amendments, resolutions, "
             "leadership elections, and other matters affecting the union's direction.", False),
            # Part 3 — Code of Excellence and IBEW–NECA Partnership
            ('What are the goals and values of the Code of Excellence (COE)? What are its '
             'benefits?',
             'It promotes professionalism, safety, accountability, pride in workmanship, and high '
             'performance. Benefits: fewer grievances, higher employee morale, and improved '
             'workplace culture. Its overall objective is to make the IBEW the first choice for '
             'the job.', True),
            ("What are the IBEW's core values, in order?",
             DONT_KNOW, False),
            ('What does SPARQ stand for?',
             DONT_KNOW, False),
            ('Who are the three partners responsible for keeping paychecks coming? What does each '
             'do?',
             'IBEW (labor organization): recruits qualified electrical workers and negotiates '
             'collective bargaining agreements. NECA (electrical contractors): provides '
             'employment, manages projects, and assumes the greatest financial risk. Rank-and-file '
             'union members (electrical workers): perform high-quality work, stay productive, and '
             'protect the reputation of the IBEW.', True),
            ('What has been the key to the successful IBEW–NECA relationship?',
             'A commitment to cooperation, mutual respect, collective bargaining, and peaceful '
             'resolution of disagreements.', False),
            ('In what city did the first electrical contracting business open in 1882?',
             'New York City.', False),
            ('Why was an association of electrical contractors needed in the early 1900s?',
             'To help contractors address common problems involving safety, training, skilled '
             'labor shortages, materials, industry standards, and labor relations.', False),
            ('Who does each NECA chapter elect to represent its members and influence the '
             'national organization?',
             'A governor.', False),
            ("Who is NECA's policy-making body?",
             'The Board of Governors.', True),
            ('How many districts does NECA have? Which district represents line constructors?',
             '10 districts. Nine are geographical, and District 10 represents the nationwide '
             'line-construction chapters.', False),
            ('How often does NECA hold its national convention?',
             'Annually.', False),
            ("Who serves on NECA's Executive Committee? Who chairs it, and who is its CEO?",
             'The district vice presidents serve on the Executive Committee, which is chaired by '
             'the NECA President. A Chief Executive Officer is responsible for operations.', False),
            ("How are NECA's Declaration of Principles related to the Council on Industrial "
             "Relations?",
             'The Declaration of Principles laid the foundation for cooperation and peaceful '
             'dispute resolution between electrical contractors and electrical workers. The '
             'Council on Industrial Relations puts that approach into practice by resolving '
             'labor-management disagreements.', False),
            ('What was the purpose of the Declaration of Principles? What is its preamble?',
             f'To encourage cooperation between employers and workers and promote peaceful '
             f'settlement of disputes instead of disruptive conflict. Preamble: {DONT_KNOW}',
             False),
            ("How often does NECA's Board of Governors meet, and when?",
             "Once per year, before NECA's national convention.", False),
            ('What position does every NECA district elect to chair its district council?',
             'A District Vice President.', False),
            ('The quality of work produced by apprentices and electrical workers directly affects '
             'whose success?',
             "The electrical contractor's. Quality workmanship helps contractors stay "
             "competitive, profitable, and trusted by customers.", False),
            # Part 4 — Contractor Success and Industry Training
            ('If your crew is behind schedule, over budget, and underperforming, who has the most '
             'to lose if the contractor is fired?',
             'The contractor faces major financial losses, but workers may also lose their jobs '
             'or work opportunities.', False),
            ("What percentage of a contractor's budget goes toward materials?",
             DONT_KNOW, False),
            ("Who acts as the contractor's unofficial public relations or marketing department?",
             'The electrical workers on the jobsite. Their professionalism and quality of work '
             'shape how customers view the contractor.', False),
            ('Who can make the difference between profit and loss for a contractor?',
             'The electrical workers and apprentices. Their productivity, efficiency, and '
             'workmanship directly affect project costs and profitability.', False),
            ('How should you react when coworkers make negative comments about the contractor?',
             "Don't spread negativity or adopt someone else's negative attitude. Stay "
             "professional, form your own opinions, and bring legitimate concerns to the right "
             "person through established procedures.", False),
            ('The IBEW and NECA have developed a model for resolving differences that does not '
             'include what?',
             'Strikes, boycotts, and walkouts (disruptive labor-management conflict).', False),
            ('Why did IBEW and NECA form the electrical training ALLIANCE?',
             'To provide standardized, high-quality training and develop a skilled electrical '
             'workforce that benefits workers, contractors, and customers.', False),
            ('What is the instructional method combining textbooks and online courses?',
             'Blended learning.', False),
            ('What technologies does the electrical training ALLIANCE provide for modern '
             'curriculum delivery?',
             f'{DONT_KNOW} Examples include online learning platforms, digital course materials, '
             'multimedia instruction, and computer-based resources.', False),
            # Part 5 — Collective Bargaining and Labor Laws
            ('What is collective bargaining?',
             'The process through which a union negotiates with an employer or employer '
             'association over wages, benefits, hours, and other terms of employment.', False),
            ('What happens if a local IBEW union and NECA chapter cannot agree on a new '
             'collective bargaining agreement?',
             'The dispute may be referred to the Council on Industrial Relations (CIR) for '
             'resolution.', False),
            ('What does CIR stand for? What is its purpose?',
             'Council on Industrial Relations. It resolves disputes between electrical labor and '
             'management without disrupting construction projects or going to court.', False),
            ('How many strikes, boycotts, and walkouts have IBEW and NECA experienced in modern '
             'times spanning several decades?',
             f'{DONT_KNOW} The lesson emphasizes a long history of peaceful labor-management '
             'dispute resolution.', False),
            ('What do NLRA and NLRB stand for? What are their roles?',
             "NLRA: National Labor Relations Act — protects workers' rights. NLRB: National Labor "
             "Relations Board — enforces those protections.", False),
            ('What rights does the NLRA guarantee? What actions are employers prohibited from '
             'taking?',
             'The right to organize, join unions, bargain collectively, act together to improve '
             'working conditions, or choose not to participate in union activities. Employers '
             'cannot threaten, intimidate, retaliate '
             'against, or discriminate against employees for exercising these rights. '
             'Threatening or coercing others to gain union support is not protected conduct.',
             True),
            ('Who appoints members to the NLRB?',
             'The President of the United States, with Senate approval.', True),
            ('What is the maximum time allowed to file an unfair labor practice charge?',
             'Six months from the unfair labor practice, with limited exceptions.', False),
            ('What minimum percentage of employees must sign a petition for a union '
             'representation election?',
             'At least 30% for petitions filed by a union or individual.', True),
        ],
    },
    (2, 5): {
        'heading': 'Lesson 5 Spotlight — Reaping the Rewards of the IBEW–NECA Partnership',
        'intro': (
            'Study guide answers for the 30 questions in your Lesson 5 spotlight, the final '
            'lesson of Introduction to Apprenticeship. Answers the practice quiz confirms are '
            'highlighted. Key numbers: 5 NEBF vesting credits; 1,000 hours for one vesting '
            'credit; 1 credit max per year; JATCs in all 50 states; 9 AJATCs; contracts '
            'negotiated every 2–3 years.'
        ),
        'items': [
            # Part 1 — Pension and Retirement Benefits
            ('Who is the future of the organized electrical industry?',
             'You and your fellow apprentices. Apprentices are the next generation of skilled '
             'electrical workers who will carry the industry forward.', False),
            ('How does the NECA–IBEW partnership demonstrate how valued you are to the industry?',
             'By investing in high-quality apprenticeship training, competitive wages, retirement '
             'plans, and health and welfare benefits for electrical workers and their families. '
             'These benefits show the strong commitment between IBEW and NECA.', True),
            ('As long as you are an active, working IBEW member, what benefits will you never '
             'have to worry about saving for?',
             f'{DONT_KNOW} Likely the employer-funded retirement (pension) and health benefits; '
             'eligibility and coverage depend on the plan rules.', False),
            ('What is the NEBF? When was it established? What type of fund is it?',
             'National Electrical Benefit Fund. A national defined-benefit pension plan '
             'established in 1946 through the IBEW–NECA partnership. A defined-benefit plan pays '
             "retirement benefits calculated by the plan's rules.", True),
            ('What benefits are offered through the NEBF? Why is it important to the partnership?',
             'Retirement pension benefits for qualifying participants, plus certain disability and '
             'survivor benefits. It matters because a strong pension helps attract and retain '
             'skilled electrical workers. The NEBF maintains green (healthy) financial status.',
             True),
            ('When do you become a participant in the NEBF?',
             'On your first day of covered employment. (Being a participant is different from '
             'being vested.)', True),
            ('What are the two types of service credits you earn for working?',
             'Vesting service credits (decide whether you have a nonforfeitable right to a '
             'pension) and pension credits such as benefit service credits and past service '
             'credits (calculate how much your pension is). Quiz trap: vesting service credit is '
             'NOT a type of pension credit.', True),
            ('What does it mean to be vested? Why is it important?',
             'You have worked enough hours in covered employment to earn the required service '
             'credits and have a right to a future pension. Once vested, your earned pension '
             'generally cannot be forfeited just because you leave covered employment.', True),
            ('How many vesting service credits must you earn to become vested in the NEBF?',
             'Five vesting service credits. In a five-year apprenticeship working at least '
             '1,000 hours a year, you are vested around the time you graduate to journey-worker.',
             True),
            ('How many hours must you work to earn one vesting credit? What is the maximum number '
             'you can earn annually?',
             '1,000 hours in a year earns one vesting credit. The maximum is one vesting credit '
             'per year (so five qualifying years = vested).', True),
            ('Who monitors NEBF performance, investment strategies, and investment managers?',
             'The NEBF Board of Trustees.', False),
            ('What credits are earned during covered employment and used to calculate your '
             'pension amount?',
             'Pension credits, such as benefit service credits (and past service credits). '
             'Vesting service credits are separate and only decide whether you are vested.', True),
            ('Who provides your primary pension? Who provides your supplemental pension?',
             'Your local pension fund is the primary pension; the NEBF is a supplemental national '
             'pension. The statement that the NEBF is your primary pension sufficient for all of '
             'retirement is false.', True),
            ('Who qualifies for disability benefits? How do you become eligible?',
             f"{DONT_KNOW} Eligible NEBF participants who meet the plan's service and disability "
             'requirements.', False),
            ('Who may receive a pre-retirement benefit if you die before retirement? What amount '
             'will they receive?',
             f"{DONT_KNOW} An eligible surviving spouse or other qualifying beneficiary, under "
             "the pension plan's rules.", False),
            ('What does NEAP stand for?',
             'National Electrical Annuity Plan, a retirement savings plan for the electrical '
             'industry.', False),
            ('Who qualifies for NEAP pension benefits?',
             'Workers covered by an agreement that requires NEAP contributions. Not every IBEW '
             'member automatically participates.', False),
            # Part 2 — Health Insurance and Local Benefit Funds
            ('Who can receive full health insurance coverage in addition to the IBEW member?',
             'Eligible dependents, generally a spouse and qualifying children, under the health '
             'and welfare plan.', False),
            ('What is a PPO?',
             'Preferred Provider Organization: a health plan with a network of preferred '
             'providers. You can usually go out of network, often at a higher cost.', False),
            ('How often do local IBEW unions and NECA chapters negotiate new contracts?',
             'About every 2–3 years.', True),
            ('Who contributes money to your local pension trust fund? How much must you contribute?',
             'The employer/contractor contributes on your behalf per the collective bargaining '
             f'agreement. {DONT_KNOW} (Whether you contribute, and how much, depends on the plan.)',
             False),
            ('What type of benefit trust funds are pension, health, and JATC trust funds?',
             'Taft-Hartley trust funds (jointly administered labor-management trust funds).',
             False),
            ('Are the local health and welfare fund and pension fund managed by the same Board of '
             'Trustees?',
             'No. The statement that one Board of Trustees manages both is false.', True),
            ('What two federal laws regulate pension and benefit trust funds?',
             'The Taft-Hartley Act (1947) and ERISA, the Employee Retirement Income Security Act '
             '(1974).', False),
            # Part 3 — Training Opportunities and Apprenticeship Completion
            ('What is the difference between the etA core and advanced curricula?',
             'Core studies give essential electrical knowledge and skills, build a well-rounded '
             'craftsperson, and set a consistent training foundation. Advanced studies give '
             'specialized training for regional industry and market needs and let training '
             'centers customize instruction.', True),
            ('Name three programs offered by the etA that create alternative pathways into '
             'apprenticeship.',
             'Pre-Apprenticeship, Interim Credentials, and VEEP (Veterans Electrical Entry '
             'Program). The National Training Institute is not one of them.', True),
            ('How many states have JATC training centers? Which regions have the greatest '
             'concentration?',
             'All 50 states have at least one JATC. The Northeast and Midwest have the greatest '
             'concentration. There are nine AJATCs in the United States.', True),
            ('What nationally recognized document do you receive after completing your '
             'apprenticeship? Who issues it?',
             "A Certificate of Completion of Apprenticeship, issued through the U.S. Department of "
             "Labor's Office of Apprenticeship (or the state apprenticeship agency for "
             'state-registered programs).', False),
            ('What is union pride? How can you demonstrate and earn it? How does it feel?',
             'Taking satisfaction in belonging to an organization built on skilled craftsmanship, '
             'solidarity, and professional standards. Show it through quality work, '
             'professionalism, safety, helping fellow members, and representing the IBEW well. '
             'It is earned through your actions, not just membership.', False),
            ('Why is developing brotherhood and sisterhood among union members important? '
             'Give examples.',
             'It builds solidarity, trust, teamwork, and mutual support. Examples: helping '
             "apprentices learn, sharing knowledge, watching out for coworkers' safety, supporting "
             'members going through hard times, and working together to improve conditions for '
             'everyone.', False),
        ],
    },
}

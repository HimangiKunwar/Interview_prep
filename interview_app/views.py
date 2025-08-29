from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from textblob import TextBlob
import random
import re
from .models import InterviewResult
from .forms import RegisterForm

# This dictionary holds the questions for each job role.
QUESTION_BANK = {
    'developer':[
        'Explain OOP concepts.',
        'What is a REST API?',
        'How do you handle exceptions in Python?',
        'What is a framework in software development?',
        'What are the differences between statically and dynamically typed languages?',
        'What is the difference between monolithic and microservices architecture?',
        'How do you handle scaling a web application?',
        'What is the difference between an array and a linked list?',
        'Explain the concept of a binary search tree (BST)',
        'What is the difference between Agile and Waterfall methodologies?',
        'What is normalization in databases, and why is it important?',
        'How do you approach debugging a production issue under time pressure?',
        'Explain a time you improved the performance of an application.',
        'What is the difference between multithreading and multiprocessing?',
        'What is the purpose of a design pattern in software development?',
        'How do you ensure the maintainability of your code?',
        'What is version control, and why is it important in software development?',
        'How would you deploy an application in the cloud?',
        'Describe a time when you worked in a cross-functional team.',
        'How do you stay updated on the latest software development trends?'
    ],
    'analyst':[
        'Explain what a pivot table is.',
        'What type of data have you worked with?',
        'How do you handle missing or incomplete data?',
        'What is data cleaning, and how do you do it? ',
        'How do you communicate technical concepts to a non-technical audience?',
        'How would you go about measuring the performance of our company?',
        'How do you prioritize your tasks when handling multiple data projects?',
        'What is your statistical knowledge for data analysis?',
        'What is hypothesis testing?',
        'What is the difference between data mining and data profiling?',
        'How do data analysts differ from data scientists?',
        'What are the steps you would take to analyze a dataset?',
        'What is the importance of exploratory data analysis (EDA) in data analysis?',
        'What is Time Series analysis?',
        'Name some of the most popular data analysis and visualization tools used for data analysis.',
        'What is univariate, bivariate, and multivariate analysis?',
        'What is the difference between descriptive and predictive analysis?',
        'What is Data Wrangling?',
        'What are the different tools mainly used for data analysis?',
        'How Data analysis is similar to Business Intelligence?'
    ],
    'data_scientist':[
        'What is Marginal Probability?',
        'What are the Probability Axioms?',
        'What is the difference between Dependent and Independent Events in Probability?',
        'What is Bayes’ Theorem and when do we use it in Data Science?',
        'Define Variance and Conditional Variance.',
        'Explain Type I and Type II errors in hypothesis testing.',
        'What is a p-value in statistics?',
        'How do you calculate a confidence interval and what does it represent?',
        'Describe the process of hypothesis testing, including null and alternative hypotheses.',
        'What is the central limit theorem and why is it significant in statistics?',
        'What is the difference between z-test, F-test and t-test?',
        'Describe the chi-squared distribution.',
        ' Explain the t-distribution and its relationship with the normal distribution.',
        'Describe the Poisson Distribution and its characteristics.',
        'Explain the Exponential Distribution and where it’s commonly used.',
        'What is Bayes’ Theorem and when do we use it in Data Science?',
        'Define Variance and Conditional Variance.',
        ' Explain the concepts of Mean, Median, Mode and Standard Deviation.',
        'What is Normal Distribution and Standard Normal Distribution?',
        'What is the difference between correlation and causation?'
    ],
    'Cybersecurity':[
        'What are the common Cyberattacks?',
        'What are the elements of cyber security?',
        'Define DNS?',
        'What is a Firewall?',
        'What is a VPN?',
        'What are the different sources of malware?',
        'How does email work?',
        'What is the difference between active and passive cyber attacks?',
        'What is a social engineering attack?',
        'Who are black hat hackers and white hat hackers?',
        'Define encryption and decryption?',
        'What is the difference between plaintext and cleartext?',
        'What is a block cipher?',
        'What is the CIA triangle?',
        'What is the Three-way handshake?',
        'How can identity theft be prevented?',
        'What are some common Hashing functions?',
        'What do you mean by two-factor authentication?',
        'What does XSS stand for? How can it be prevented?',
        'What do you mean by Shoulder Surfing?'
    ],
    'Network_Engineer':[
        'Name two technologies by which you would connect two offices in remote locations.',
        'What is internetworking?',
        'Name of the software layers or User support layer in the OSI model.',
        'Define HTTPS protocol?',
        'Can IP Multicast be load-balanced?',
        'What is CGMP(Cisco Group Management Protocol)?',
        'What is Multicast?',
        'What is the difference between Bluetooth and wifi?',
        'What is a reverse proxy?',
        'Can a routing table in the datagram network have two entries with the same destination address?',
        'What kind of arithmetic is used to add data items in checksum calculation?',
        'Define piggybacking?',
        'What are the advantages and disadvantages of piggybacking?',
        'Which technique is used in byte-oriented protocols?',
        'Define the term OFDM?',
        'What is a transparent bridge?',
        'Why do we OSPF a protocol that is faster than our RIP?',
        'What are the two main categories of DNS messages?',
        'Define the term Jitter?',
        'Why Bandwidth is important to network performance parameters?',
    ],
    'Database_Administrator':[
        'Write a simple SQL query to retrieve all columns from a table named "employees."',
        'Explain the difference between INNER JOIN and LEFT JOIN. Provide an example for each.',
        'How to Draw Entity Relationship Diagrams',
        'What is a subquery, and how is it different from a JOIN? Provide an example of using a subquery.',
        'Write a SQL query to calculate the average salary of employees in a specific department.',
        'Write a SQL query to find the second-highest salary in an "employees" table.',
        'SQL HAVING Clause with Examples',
        'Stored procedures in SQL',
        'What is Data Normalization and Why Is It Important?',
        'Third Normal Form (3NF)',
        'Denormalization in Databases',
        'Composite Key in SQL',
        'How to Draw Entity Relationship Diagrams',
        'Database Normalization vs Database Optimization',
        'Difference between MS SQL Server and PostgreSQL',
        'What is the Data Replication?',
        'What is SQL injection?',
        'What is Data Masking?',
        'Control Methods of Database Security',
        'What is Data Encryption?',
    ],
    'Data_Engineer':[
        'What is data engineering?',
        'What are the main responsibilities of a data engineer?',
        'What is the difference between a data engineer and a data scientist?',
        'What is a data pipeline?',
        'What are some common challenges in data engineering?',
        'What is a relational database?',
        'What are the main differences between SQL and NoSQL databases?',
        'What is normalization in database design?',
        'Explain the concept of database indexing',
        'What is a stored procedure?',
        'What is Hadoop?',
        'Explain the concept of MapReduce.',
        'What is Apache Spark?',
        'How does Spark differ from Hadoop MapReduce?',
        'What is Apache Kafka?',
        'What is a data warehouse?',
        'Explain the ETL process.',
        'What is the difference between a data lake and a data warehouse?',
        'What is the slowly changing dimension (SCD)?',
        'What is data mart?',
    ],
    'Cloud_Solution_Architect':[
        'Who are the major performers in Cloud Computing Architecture?',
        'What are Microservices?',
        'Describe the Cloud Computing Architecture.',
        'What is Cloud Storage?',
        'What is Software as a Service(SaaS)?',
        'What is Edge Computing?',
        'What is the difference between Edge Computing and Cloud Computing?',
        'What is API Gateway?',
        'What are cloud-native technologies?',
        'What is Rate Limiting?',
        'What are Low-Density Data Centers?',
        'What is Platform as a Servicea (PaaS)?',
        'What are the various types of Cloud Computing?',
        'What is Eucalyptus in cloud computing?',
        'What is the Difference Between a a A Cloud and Data Center?',
        'What is on-demand functionality?',
        'What is Container as a Service (CaaS)?',
        'What is Hypervisor in cloud computing?',
        'What is Mobile Cloud Computing?',
        'What are Containerized Data Centers?',
    ],
    'DevOps_Engineer':[
        'What is DevOps?',
        'What is a DevOps Engineer?',
        'What are the top programming and scripting languages which is important to learn too become DevOps Engineer?',
        'What is the use of SSH?',
        'What is CI/CD?',
        'What is the difference between Horizontal and Vertical Scaling?',
        'What is the Blue/Green Deployment Pattern?',
        'What is the difference between DevOps & Agile?',
        'What is the continuous testing process?',
        'What is the role of AWS in DevOps?',
        'What do you mean by Configuration Management?',
        'What is Infrastructure as Code (IaC)?',
        'Explain the concept of branching in Git.',
        'What is Git stash?',
        'What is a GIT Repository?',
        'Name three important DevOps KPIs',
        'What Is Jenkins?',
        'What is the use of the cherry-pick command in git?',
        'What is sudo command in Linux?',
        'What is the Difference Between Git Fetch and Git Pull ?',
    ],
    'UI/UX Designer':[
        'Could you explain your design process to me?',
        'Which UI/UX design tools and software are you skilled with?',
        'How do you go about applying criticism to your design work?',
        'Which design principles are the most crucial in your opinion, and how do you implement them?',
        'What is your background in working with stakeholders or cross-functional teams?',
        'How do you assess whether your design solutions are successful?',
        'How do you resolve divergent stakeholder opinions or design preferences?',
        'Describe your prototyping procedure and its importance to your design process.',
        'In what ways do you refine designs in response to user input or the outcomes of testing?',
        'Describe the idea of accessibility in relation to UX/UI design.',
        'For a new project, how would you go about doing user research?',
        'Why is usability testing important, and how is it conducted?',
        'How do you ensure that your design decisions are based on user needs rather than personal preferences?',
        'How do you work together with UX/UI designers to match product objectives with design strategy?',
        'Could you give an example of a project where you successfully managed the design process to reconcile user needs with business objectives?',
        'Tell us about your experience utilizing analytics and data to inform UX/UI decisions.',
        'Could you describe an instance where you effectively oversaw the implementation of a significant redesign or modification within a cross-functional team?',
        'Could you describe a difficult scenario in which you had to choose between meeting project deadlines and design quality?',
        'Explain the kind of workplace you would like to work in and how you support a supportive team culture.',
        'What steps do you take in a difficult field like UX/UI design to preserve work-life balance and avoid burnout?',
    ],
    'Artificial Intelligence (AI) Engineer':[
        'How does artificial intelligence differ from traditional programming?',
        'What are the main branches of AI?',
        'What is the difference between a strong AI and a weak AI?',
        'What is the difference between symbolic and connectionist AI?',
        'What is the difference between parametric and non-parametric models?',
        'What are the steps involved in deploying a machine learning model into production?',
        'What are the techniques used to avoid overfitting?',
        'What is the difference between batch learning and online learning?',
        'What is the difference between eigenvalues and eigenvectors?',
        'What are the different platforms for Artificial Intelligence (AI) development?',
        'Explain Diffusion Model architecture.',
        'Explain the different agents in Artificial Intelligence.',
        'What is a rational agent, and what is rationality?',
        'How do coordination mechanisms impact agents in multiagent environments?',
        'How does an agent formulate a problem?',
        'What are the different types of search algorithms used in problem-solving?',
        'What is the difference between informed and uninformed search AI algorithms?',
        'What is the role of heuristics in local search algorithms?',
        'What is Fuzzy Logic?',
        'What Is Game Theory?',
    ],
}
CRITICAL_KEYWORDS = {
    'developer': ['software', 'development', 'concepts', 'application', 'typed'],
    'analyst': ['data', 'analysis', 'cleaning', 'testing', 'business'],
    'data_scientist': ['probability', 'theorem', 'variance', 'testing', 'distribution'],
    'Cybersecurity': ['cyber', 'attacks', 'security', 'firewall', 'vpn'],
    'Network_Engineer': ['network', 'protocol', 'protocols', 'internetworking', 'dns'],
    'Database_Administrator': ['sql', 'database', 'normalization', 'replication', 'security'],
    'Data_Engineer': ['data', 'pipeline', 'database', 'hadoop', 'spark'],
    'Cloud_Solution_Architect': ['cloud', 'computing', 'microservices', 'container', 'architecture'],
    'DevOps_Engineer': ['devops', 'git', 'continuous', 'deployment', 'linux'],
    'UI/UX Designer': ['design', 'user', 'prototyping', 'research', 'usability'],
    'Artificial Intelligence (AI) Engineer': ['artificial', 'intelligence', 'learning', 'algorithms', 'agents']
}


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login_view')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

@csrf_exempt
def index(request):
    return render(request, 'index.html', {'roles': QUESTION_BANK.keys()})

@login_required
@csrf_exempt
def evaluate(request):
    if request.method == 'POST':
        role = request.POST.get('role')
        answer = request.POST.get('answer')
        question = request.POST.get('question')

        blob = TextBlob(answer)
        grammar_score = max(0, 100 - len(blob.correct().string)+len(answer))
        sentiment = blob.sentiment.polarity

        # Keyword matching
        keywords = CRITICAL_KEYWORDS.get(role, [])
        # answer_words = set(re.findall(r'\b\w+\b', answer.lower()))
        matches = sum(1 for kw in keywords if kw.lower() in answer.lower())
        keyword_score = (matches / len(keywords)) * 100 if keywords else 0

        # Weighted score calculation with a slight sentiment bonus
        score = (grammar_score * 0.4 + keyword_score * 0.6) * (1 + sentiment * 0.1)
        score = round(score, 2)
        
        feedback = []
        if sentiment < 0:
            feedback.append("Your tone sounds a bit negative. Try using more confident and positive phrasing.")
        if matches < len(keywords):
            missing = set(keywords) - set(w.lower() for w in answer.split())
            feedback.append(f"Consider including: {', '.join(missing)}")
        if grammar_score < 70:
            feedback.append("Your answer has some grammatical issues. Proofread for clarity.")
            
        #save to database
        InterviewResult.objects.create(
            user=request.user,
            role=role,
            question=question,
            answer=answer,
            score=score,
            feedback="\n".join(feedback)
        )

        return render(request, 'result.html', {
            'question': question,
            'answer': answer,
            'score': score,
            'feedback': feedback
        })
    else:
        return render(request, 'index.html', {'roles': QUESTION_BANK.keys()})
    
def get_question(request):
    """
    Selects and displays a random question for a chosen job role.
    """
    role = request.GET.get('role')
    question = random.choices(QUESTION_BANK.get(role, []))
    
    return render(request, 'index.html', {
        'selected_role': role,
        'question': question,
        'roles': QUESTION_BANK.keys()
    })

# New view for handling user login
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect('index') # Redirect to the homepage after successful login
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    
    form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# New view for handling user logout
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('index')

@login_required(login_url='login')
# An example using a Django view
def dashboard(request):
    if request.user.is_authenticated:
        # This line fetches the results for the logged-in user
        user_results = InterviewResult.objects.filter(user=request.user).order_by('-created_at')

        # This line passes the data to the template
        context = {'results': user_results}
        return render(request, 'dashboard.html', context)
    else:
        return redirect('login_view')
    
def my_score(request):
    results=InterviewResult.objects.filter(user=request.user).order_by('-timestamp')
    return render(request,'my_score.html',{'results':results})
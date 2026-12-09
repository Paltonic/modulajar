"""cp_kurikulum.py — Capaian Pembelajaran (CP) Kurikulum 2025, satu paragraf per subject per fase.

Sumber: Panduan Mata Pelajaran, Pusat Kurikulum dan Pembelajaran 2025.
Setiap paragraf dipetakan otomatis ke semua kelas di fase tersebut (lihat PHASE_CLASSES)
dan digabung ke CP_GRAPH di ai_modul.py tanpa menimpa entri yang sudah ada.
"""

PHASE_CLASSES = {
    "D": ["J1", "J2", "J3"],
    "E": ["S1"],
    "F": ["S2", "S3"],
}

_SCIENCE_PROCESS_F = (
    "Students apply science process skills by observing scientific phenomena in daily life and in the laboratory "
    "and recording detailed observations to raise questions for investigation; formulating scientific questions and "
    "testable hypotheses about relationships between variables; planning investigations by selecting appropriate "
    "methods, controlling variables and choosing suitable tools and materials, including digital technology, to "
    "collect and record reliable data systematically and accurately; interpreting information honestly and "
    "responsibly, analysing patterns, trends, relationships between variables and inconsistencies in data, and "
    "drawing conclusions consistent with the investigation; evaluating conclusions by identifying sources of "
    "uncertainty and alternative explanations, suggesting specific ways to improve data quality, and analysing the "
    "validity of primary and secondary sources and the approach used; and communicating results systematically and "
    "completely, supported by scientific arguments and open to more relevant views."
)

_SCIENCE_PROCESS_DE = (
    "Students apply science process skills by observing phenomena and events around them and recording "
    "observations with attention to the characteristics of the objects observed; identifying questions that can be "
    "investigated scientifically and making predictions; planning and carrying out operational steps to answer "
    "questions, using measuring tools to obtain accurate data while recognising potential errors; processing data "
    "into tables, graphs and models, explaining patterns and relationships, and using scientific understanding to "
    "draw evidence-based conclusions; evaluating conclusions by identifying sources of uncertainty and alternative "
    "explanations and suggesting specific ways to improve data quality; and communicating the results of "
    "investigations systematically and completely with arguments and language appropriate to the context."
)

CP_BY_PHASE = {
    # ------------------------------------------------------------------ MATHEMATICS
    ("D", "Mathematics"): (
        "At the end of Phase D, students are able to read, write and compare integers, rational numbers, decimals, "
        "numbers with integer exponents and roots, and numbers in scientific notation, apply arithmetic operations on "
        "real numbers, make estimates when solving problems (including financial literacy contexts) and use ratios "
        "(scale, proportion and rate of change); recognise, predict and generalise patterns, express situations in "
        "algebraic form and use the commutative, associative and distributive properties to produce equivalent "
        "algebraic expressions; understand relations and functions (domain, codomain and range) and represent them as "
        "arrow diagrams, tables, sets of ordered pairs and graphs, distinguish non-linear from linear functions "
        "graphically, solve linear equations and inequalities in one variable, and solve systems of linear equations "
        "in two variables using several methods; determine the circumference, area, arc length, angle and sector "
        "area of circles, explain how to find the surface area and volume of prisms, cylinders, spheres, pyramids and "
        "cones, and explain the effect of proportional change on length, angle size, area and volume; construct nets "
        "of prisms, cylinders, pyramids and cones, use angle relationships formed by intersecting lines and by "
        "parallel lines cut by a transversal, explain and apply congruence and similarity of triangles and "
        "quadrilaterals, prove and apply Pythagoras' theorem (including irrational numbers and the distance between "
        "two points on the Cartesian plane), and perform single transformations (reflection, translation, rotation "
        "and dilation) on the coordinate plane; and formulate questions, collect, present and analyse data using bar "
        "and pie charts, take representative samples, determine and interpret the mean, median, mode and range to "
        "compare data sets, make predictions and decisions, investigate how changes in data affect these measures, "
        "and use probability and relative frequency to determine the expected frequency of an event in a simple "
        "experiment."
    ),
    ("E", "Mathematics"): (
        "At the end of Phase E, students are able to generalise the properties of exponents (including fractional "
        "exponents) and use them to solve problems; solve problems involving systems of linear inequalities in two "
        "variables, quadratic equations and functions (including imaginary roots), and exponential equations (with "
        "the same base) and exponential functions; apply the trigonometric ratios (sine, cosine and tangent) of acute "
        "angles; and represent and interpret data by determining quartiles and the interquartile range, construct and "
        "interpret box plots to compare data sets, choose between box plots, histograms and dot plots according to the "
        "nature of the data and the purpose, use scatter diagrams to investigate and explain relationships between two "
        "numerical variables (including time as the independent variable), and evaluate statistical reports in the "
        "media based on their display, statistics and data representation, including data presented in matrix form."
    ),
    ("F", "Mathematics"): (
        "At the end of Phase F, students are able to explain arithmetic and geometric sequences and series and apply "
        "them to a range of problems, especially simple and compound interest, model loans and investments using "
        "compound interest and annuities, and investigate numerically or graphically the effect of each parameter "
        "(interest rate and payment period) in these models; determine inverse functions, composite functions and "
        "function transformations to model real-world situations using appropriate linear, quadratic and "
        "exponential functions; apply, identify and explain the relationships between the elements of a circle to "
        "solve problems; and carry out statistical investigations to identify and explain associations between two "
        "categorical variables and between two numerical variables, estimate the line of best fit for numerical data, "
        "distinguish association from causation, explain probability and determine the expected frequency of compound "
        "events, investigate independent and mutually exclusive events and determine their probabilities, and "
        "understand conditional probability and independent events using permutations and combinations."
    ),
    ("F", "Advanced Mathematics"): (
        "At the end of Phase F (Advanced Mathematics), students are able to perform arithmetic operations on "
        "polynomials, determine polynomial factors and use polynomial identities to solve problems; perform algebraic "
        "operations on matrices and apply them to geometric transformations; express trigonometric functions using the "
        "unit circle, model periodic phenomena with trigonometric functions, and prove and apply trigonometric "
        "identities and the sine and cosine rules; recognise a variety of functions (including rational, radical, "
        "exponential, logarithmic, absolute value, step and piecewise functions) and use them to model phenomena; "
        "represent vectors in the plane, perform algebraic operations on vectors and use vectors in geometric proofs, "
        "and state the geometric properties of the equations of circles, ellipses and tangent lines; understand "
        "discrete random variables (the binomial distribution) and probability functions (the normal distribution), "
        "use them to model data, interpret distribution parameters and calculate expected values to solve problems; "
        "and understand average and instantaneous rates of change as the key idea of the derivative, both "
        "geometrically and algebraically, differentiate polynomial, exponential and trigonometric functions and apply "
        "derivatives to curve sketching, gradients and tangent lines, instantaneous velocity and optimisation, "
        "understand integration both as the reverse of differentiation and as a way to calculate area, and understand "
        "the fundamental theorem of calculus as the link between derivatives and integrals."
    ),
    # ------------------------------------------------------------------ SCIENCE (IPA)
    ("D", "Science"): (
        "At the end of Phase D, students are able to examine the identification of living things according to their "
        "characteristics; analyse the classification, properties and changes of matter; analyse levels of "
        "organisation in living things, the functions of organ systems and their disorders; analyse interactions "
        "between living things and their environment in designing efforts to prevent and address climate change; "
        "analyse inheritance and make conventional biotechnology products from their surroundings; apply measurement "
        "of physical quantities in daily life; analyse types of motion, force and pressure, the relationship between "
        "work and energy, the effect of heat and heat transfer on temperature change, and waves and their uses in daily "
        "life; analyse magnetism and electricity to solve everyday challenges, including the use of environmentally "
        "friendly electrical energy sources; analyse the relative positions of the Earth, Moon and Sun in the solar "
        "system to explain natural phenomena and climate change; and evaluate appropriate decisions to avoid "
        "additives and addictive substances that harm themselves and the environment. " + _SCIENCE_PROCESS_DE
    ),
    ("E", "Science"): (
        "At the end of Phase E, students are able to apply the principles of classification and strategies for "
        "conserving biodiversity; describe the roles of viruses, bacteria and fungi in life; analyse interactions "
        "between ecosystem components and their influence on ecosystem balance; use systems of measurement in "
        "scientific work; analyse two-dimensional motion; analyse the use of alternative energy to address energy "
        "availability problems; analyse the particles that make up matter and apply the concept of stoichiometry to "
        "quantitative aspects of chemical reactions; and apply science concepts to address problems related to "
        "climate change. " + _SCIENCE_PROCESS_DE
    ),
    ("F", "Physics"): (
        "At the end of Phase F, students are able to analyse the relationship between motion and force and use it to "
        "explain natural phenomena, design and structural engineering; create work that demonstrates the application "
        "of fluid laws in daily life; analyse heat and thermodynamics and their application in identifying climate "
        "change phenomena; analyse wave phenomena and their applications in daily life; evaluate electric circuits; "
        "analyse electromagnetic phenomena; analyse the basic theories of modern physics and their influence on "
        "technological development; and apply basic digital theory in daily life. " + _SCIENCE_PROCESS_F
    ),
    ("F", "Biology"): (
        "At the end of Phase F, students are able to relate the structure and function of organelles in the cell; "
        "apply the principles of bioprocesses that take place in the cell; analyse the interrelationship of organ "
        "systems in the body in responding to internal and external stimuli; apply the principles of inheritance; "
        "relate the mechanisms of evolution to the emergence of diversity and the survival of organisms; apply the "
        "principles of growth and development; and analyse modern biotechnology processes. " + _SCIENCE_PROCESS_F
    ),
    ("F", "Chemistry"): (
        "At the end of Phase F, students are able to analyse the relationship between atomic structure and the "
        "periodic table; compare types of chemical bonding and relate them to molecular shape and intermolecular forces "
        "in predicting the physical properties of matter; relate the standard enthalpy changes of chemical reactions to "
        "energy sources in their surroundings; analyse the factors that affect the rate of reaction; analyse chemical "
        "equilibrium and its applications in daily life and industry; explain the electrical conductivity and "
        "colligative properties of solutions; explain how electrochemical cells work and their applications; and "
        "explain the structure, properties and roles of carbon compounds and macromolecules. " + _SCIENCE_PROCESS_F
    ),
    # ------------------------------------------------------------------ COMPUTER SCIENCE (INFORMATIKA)
    ("D", "Computer Science"): (
        "At the end of Phase D, students are able to apply computational thinking to everyday problems and to "
        "computing problems, understand the concept of structured data sets in daily life and the concept of "
        "spreadsheets, apply computational thinking to solve problems involving small, simply structured data sets, "
        "and write sets of instructions in pseudocode using a limited vocabulary or set of symbols (Computational "
        "Thinking); and understand how search engines work and use them, judge the quality of information and the "
        "credibility of digital sources, recognise the digital press ecosystem and distinguish facts, opinions and "
        "hoaxes, use word-processing, spreadsheet and presentation tools, describe the components, functions and "
        "workings of a computer, understand wired and wireless local and internet connectivity, recognise types of "
        "virtual public spaces, use digital technology to produce and distribute content, be mindful of their digital "
        "footprint, show tolerance and empathy online and understand the impact of cyberbullying, create secure "
        "passwords and protect devices from malware, separate private from public information to protect personal "
        "data and digital identity, and practise mindfulness in the digital world (Digital Literacy)."
    ),
    ("E", "Computer Science"): (
        "At the end of Phase E, students are able to understand standard data structures and algorithms, apply human "
        "computation individually or in groups to obtain quality data, apply standard algorithms and data structures to "
        "produce several solutions to a problem, write simple program designs in pseudocode close to a programming "
        "language, understand the von Neumann computer model by simulating input–process–output, and understand the "
        "role of the operating system (Computational Thinking); and use search engines with more search variables, "
        "recognise the fact-checking ecosystem and distinguish facts from non-facts, use lateral reading to evaluate "
        "digital information, use a wider range of document, spreadsheet and presentation tools, understand and apply "
        "basic security configuration for wired and wireless local and internet connectivity, use digital media to "
        "produce and share content and to participate and collaborate, respect intellectual property rights, recognise "
        "professions in informatics, understand the digitalisation of Indonesian culture, filter negative online "
        "content, manage passwords with a password manager, apply simple two-step authentication, and configure "
        "privacy and security settings on platform accounts (Digital Literacy)."
    ),
    ("F", "Computer Science"): (
        "At the end of Phase F, students are able to understand the process of developing programs or digital products, "
        "write efficient, effective and optimal algorithms, analyse problems to produce several alternative solutions "
        "using algorithmic strategies and justify the efficiency, strengths and limitations of each, choose and apply "
        "the most efficient and optimal solution using more complex and abstract data structures, and recognise "
        "computer network models, send data between devices and troubleshoot network problems (Computational "
        "Thinking); use search engines for research, verify the accuracy of text, image and video content, use lateral "
        "reading to evaluate complex digital information, design computer system requirements to suit user needs, "
        "understand and configure advanced security for wired and wireless local and internet connectivity, create "
        "digital content using varied tools and methods, understand Indonesian laws and regulations on digital issues "
        "and the role of digital technology in democracy, manage passwords and apply various forms of two-step "
        "authentication, and understand how marketplaces, digital banking and e-wallets work and their security "
        "aspects (Digital Literacy); use open, trustworthy and legal data sources to process data for decision-making "
        "and prediction effectively, efficiently and optimally, with or without a computer (Data Analysis); and "
        "understand algorithmic strategies, write structured programs in algorithmic or other notation based on an "
        "appropriate strategy, develop, maintain and refine standard algorithms into quality source code, and design "
        "and implement programs that use complex data structures with available libraries or tools (Algorithms and "
        "Programming)."
    ),
    # ------------------------------------------------------------------ JAPANESE
    # CP SEKOLAH (bukan CP resmi pemerintah): pemerintah tidak menerbitkan CP Bahasa Jepang untuk Fase D/E.
    # Disusun dari materi Minna no Nihongo Shokyu I (Bab 1-25) untuk Fase D dan Shokyu II (Bab 26-50) untuk Fase E.
    ("D", "Japanese"): (
        "At the end of Phase D, based on Minna no Nihongo Elementary I (Lessons 1–25), students are able to read and "
        "write hiragana and katakana accurately, recognise and use basic kanji for numbers, dates, time and everyday "
        "words, and use the vocabulary of daily life, school, family, hobbies, shopping, transport and food; understand "
        "short, slowly spoken dialogues and announcements about familiar topics and respond appropriately with "
        "greetings, classroom expressions and polite ます/です speech (Listening – Speaking); introduce themselves and "
        "others, ask and give information about objects, places, time, prices and quantities using demonstratives "
        "(これ/それ/あれ, ここ/そこ/あそこ), counters and particles (は, が, を, に, へ, で, と, も), describe existence and location "
        "with あります/います, describe people and things with い- and な-adjectives, compare things (より, のほうが, "
        "いちばん), express wishes (〜たい, ほしい), make invitations and suggestions (〜ませんか, 〜ましょう), talk about giving "
        "and receiving (あげます, もらいます, くれます), make requests and give or ask permission and prohibition using the "
        "て-form (〜てください, 〜てもいいです, 〜てはいけません), describe ongoing actions and states (〜ています), express "
        "obligation and negative requests with the ない-form (〜なければなりません, 〜ないでください), talk about abilities, "
        "hobbies and experiences with the dictionary and た-forms (〜ことができます, 〜たことがあります, 〜たり〜たり), use plain "
        "style in casual conversation, report thoughts and speech (〜と思います, 〜と言いました), modify nouns with clauses, and "
        "express time and conditions (〜とき, 〜と, 〜たら, 〜ても) (Speaking); read and understand short simple texts such as "
        "notes, invitations, schedules, menus and diary entries written in kana with basic kanji (Reading); and write "
        "short texts such as self-introductions, messages, simple letters and diary entries about daily activities and "
        "experiences (Writing), while showing courtesy and respect for Japanese culture, manners and daily life."
    ),
    ("E", "Japanese"): (
        "At the end of Phase E, based on Minna no Nihongo Elementary II (Lessons 26–50), students are able to understand "
        "conversations and short spoken texts on everyday and social topics at natural, moderate speed and catch the "
        "main idea and key details (Listening); explain situations, reasons and feelings with 〜んです and 〜し, express "
        "ability with potential verbs, describe simultaneous and habitual actions (〜ながら, 〜ています), completed or "
        "regretted actions (〜てしまいます), prepared and resulting states (〜ておきます, 〜てあります, intransitive and "
        "transitive verb pairs), state intentions and plans (volitional form, 〜つもりです, 〜予定です), give conditions and "
        "advice (〜ば, 〜なら), express appearance, conjecture and hearsay (〜そうです, 〜ようです, 〜はずです), describe purpose "
        "and change (〜ために, 〜ように, 〜ようになります, 〜ことにします), try things out and describe degree (〜てみます, 〜すぎます, "
        "〜やすい/にくい), express contrast and cause (〜のに, 〜ので), talk about timing (〜ところです, 〜たばかりです), ask "
        "indirect questions (〜か, 〜かどうか), use passive and causative forms, make polite requests (〜ていただけませんか, "
        "〜させていただけませんか), and use basic honorific and humble language (尊敬語, 謙譲語) appropriately in formal "
        "situations (Speaking); read and understand longer simple texts such as letters, emails, notices, short "
        "articles and stories written with kana and kanji from the textbook, and infer the writer's intention (Reading); "
        "and write coherent texts such as emails, formal and informal letters, short reports, opinions and narratives "
        "about personal experiences using appropriate speech style and connectors (Writing), while showing awareness of "
        "Japanese social customs, politeness levels and cultural differences."
    ),
    # CP resmi Bahasa Jepang 2025 hanya ada untuk Fase F (setara JF Standard A2.1).
    ("F", "Japanese"): (
        "At the end of Phase F, at a level equivalent to JF Standard A2.1 (beginner), students are able to draw "
        "conclusions from spoken or multimodal texts containing ideas and information in simple Japanese (Listening, "
        "聞く); communicate ideas and information orally in simple Japanese (Speaking, 話す); draw conclusions from "
        "texts containing ideas and information and relate them to other texts in simple Japanese (Reading, 読む); and "
        "compose written or multimodal texts about simple ideas and information in Japanese (Writing, 書く)."
    ),
    # ------------------------------------------------------------------ SOCIAL STUDIES (IPS) & SOCIAL SCIENCES
    ("F", "History"): (
        "At the end of Phase F, students are able to apply historical thinking, historical literacy, historical "
        "research and historical awareness through inquiry to explain Western colonialism in Indonesia, regional "
        "resistance against the colonisers, the Indonesian national movement, the Japanese occupation, the "
        "Proclamation of Independence, the struggle to defend independence, the Sukarno and Suharto governments and "
        "the Reform era, and evaluate the values in these events so that they can be connected to present-day life. "
        "Through process skills, students think diachronically (chronologically) and synchronically, build historical "
        "understanding, analyse and interpret history, conduct historical research, develop historical literacy, "
        "analyse historical issues and make decisions, and reflect on the meaning of historical events, by observing, "
        "asking questions, gathering sources (heuristics), analysing information through source criticism, drawing "
        "conclusions, communicating their findings, and reflecting on and collaboratively planning follow-up projects."
    ),
    ("D", "Social Studies"): (
        "At the end of Phase D, students are able to explain Indonesia's diverse geographical conditions, spatial "
        "connectivity in the use and conservation of natural resources, and the human activities that contribute to "
        "climate change and potential natural disasters; predict the impact of climate change on economic, social and "
        "cultural life and reflect on adaptation and disaster mitigation patterns that support the Sustainable "
        "Development Goals (SDGs) in local, regional and global contexts; identify how people meet their needs through "
        "economic activities, prices, markets, financial institutions and international trade; examine the role of "
        "society and the state in driving economic growth in the digital era and Indonesia's potential to become a "
        "developed country; elaborate on social interaction, social institutions, social dynamics and socio-cultural "
        "change in a plural society to achieve national integration based on the principle of diversity; explain the "
        "basic concepts of history (people, space, time, chronology and change); and analyse connections between the "
        "past, present and future through local history, toponymy and significant local, national and global events "
        "related to the origins of Indonesia's ancestors and the Nusantara spice route. Through process skills, "
        "students systematically observe phenomena and find similarities and differences, ask questions to explore "
        "and clarify information and predict causes, collaboratively plan investigations and gather and document "
        "information from primary sources, process relevant information and prioritise ideas, test and apply concepts "
        "through experiments, simulations, case studies or real situations, evaluate and reflect to draw accurate "
        "conclusions, communicate findings using appropriate media, and collaboratively plan follow-up actions."
    ),
    ("E", "Social Studies"): (
        "At the end of Phase E, students are able to explain the basic concepts of geography and the physical "
        "geographic phenomena of the lithosphere, atmosphere and hydrosphere as living space, and use geospatial "
        "technologies such as maps, remote sensing and Geographic Information Systems (GIS); examine the nature of "
        "economics as the study of human efforts to meet their needs, distinguish between bank and non-bank financial "
        "products as a basis for using financial products and services, understand financial risk and prepare personal "
        "financial statements; explain the function of sociology as a critical, analytical, creative and "
        "solution-oriented study of society, examine individual status and roles in social groups, give examples of "
        "social phenomena and analyse human and cultural diversity as part of a multicultural society; and examine the "
        "basic concepts of history and conduct historical research to reflect on connections between the past, present "
        "and future through significant local, national and global events from the Hindu-Buddhist kingdoms to the "
        "Islamic kingdoms. Through process skills, students systematically observe human life in the dimensions of "
        "space and time, independently formulate questions, collect and document information from primary and/or "
        "secondary sources and observation, draw conclusions, communicate their analysis in digital and/or non-digital "
        "media, and reflect on their findings to plan follow-up actions."
    ),
    ("F", "Economics"): (
        "At the end of Phase F, students are able to explain basic economic concepts; identify economic and financial "
        "problems in their surroundings, including their links to economic and digital financial literacy, and analyse "
        "the impact of current economic and financial problems; understand national income and economic growth and "
        "their relationship to poverty and economic inequality, along with solutions; understand employment, its "
        "problems and solutions; understand money and its circulation in relation to inflation and monetary policy; "
        "understand basic financial accounting to assess the financial condition of a business unit (the accounting "
        "equation, the accounting cycle and financial statements); and understand fiscal policy, the functions of "
        "national and regional budgets, taxation, and international economics and its problems. Through process "
        "skills, students observe economic conditions and problems at local, regional or national level, question and "
        "predict their causes, gather, validate and analyse information, draw conclusions and propose solutions, "
        "communicate their findings, reflect on solutions for the benefit of their community, and collaboratively plan "
        "follow-up projects to reduce economic problems in their surroundings."
    ),
    ("F", "Geography"): (
        "At the end of Phase F, students are able to analyse the advantages of Indonesia's strategic position in terms "
        "of its astronomical, geographical and geological location and the use of its natural resources; understand "
        "patterns of biodiversity in Indonesia and the world; understand the geographical characteristics of "
        "Indonesia's population; understand climate change, disasters and the environment as integral parts of "
        "Indonesia's natural conditions; and understand regional development and international cooperation. Through "
        "process skills, students observe phenomena in Indonesia and/or the world to understand patterns and "
        "characteristics and pose scientific questions, collect data through direct observation and/or literature "
        "review, document and analyse data scientifically and draw conclusions, communicate their analysis through "
        "maps, graphs, tables, infographics and digital applications, reflect on the process and results to refine "
        "their understanding, and carry out collaborative projects on geographic phenomena using geospatial technology."
    ),
    ("F", "Sociology"): (
        "At the end of Phase F, students are able to think critically and creatively, conduct literature-based studies "
        "of sociological phenomena, and analyse, present, report and communicate their findings; demonstrate awareness "
        "as good citizens; and produce innovative digital or non-digital projects on sociological phenomena. These "
        "competencies are built as students analyse social problems, conflict and social integration in society, "
        "devise solutions to social problems from an empowerment perspective, apply the principle of equality amid "
        "social differences to build a multicultural society, and analyse the relationship between social change in "
        "groups or communities and globalisation. Through process skills and a deep learning approach, students "
        "observe, document, collect, process, present, report and communicate social phenomena in Indonesia and/or the "
        "world, drawn from social reality and digital media, logically and systematically, and design collaborative, "
        "solution-oriented projects on social problems, conflict and violence arising from difference, social "
        "integration, socio-cultural change and globalisation, so that their collaborative work produces meaningful "
        "experiences and collective awareness in building a harmonious society."
    ),
    # ------------------------------------------------------------------ PANCASILA EDUCATION
    ("D", "Pancasila Education"): (
        "At the end of Phase D, students are able to understand the history of the birth of Pancasila and its position "
        "as the foundation of the state, the nation's way of life and the state ideology, apply it in daily life, and "
        "understand how Pancasila is linked to the 1945 Constitution, Bhinneka Tunggal Ika and the Unitary State of "
        "the Republic of Indonesia (NKRI); apply norms and rules, understand the hierarchy of laws and regulations in "
        "Indonesia, exercise their rights and fulfil their obligations as citizens, understand the history, function "
        "and position of the 1945 Constitution, and practise freedom of expression as citizens in the era of "
        "information openness; identify the diversity of ethnicity, religion and belief, race and social groups within "
        "the framework of Bhinneka Tunggal Ika and accept diversity in community life, understand the importance of "
        "preserving traditions, local wisdom and regional cultures as national identity, and take responsibility for "
        "actively preserving them in a global society; and understand the Proclamation of Indonesian Independence and "
        "the territory of NKRI in the context of Wawasan Nusantara, and participate actively in maintaining the "
        "integrity of the nation's territory."
    ),
    ("E", "Pancasila Education"): (
        "At the end of Phase E, students are able to analyse the views of the formulators of Pancasila on the "
        "foundation of the state and analyse the position of Pancasila as the foundation of the state, the nation's way "
        "of life and the state ideology; practise law-abiding behaviour based on applicable regulations to create "
        "harmony with others and the environment, analyse the hierarchy of laws and regulations in Indonesia, and "
        "analyse the meaning of Pancasila as the source of all sources of state law; present the meaning of Bhinneka "
        "Tunggal Ika as social capital and understand the principle of gotong royong as the embodiment of an inclusive "
        "and just Pancasila economic system; and understand their role and position as Indonesian citizens, the "
        "national defence and security system, Indonesia's role in international relations, and Pancasila values in "
        "the context of national development."
    ),
    ("F", "Pancasila Education"): (
        "At the end of Phase F, students are able to describe the formulation of Pancasila and the interrelationship of "
        "its principles, analyse the opportunities and challenges of applying Pancasila values in global life in the "
        "context of Pancasila as the state ideology, and make behaviour consistent with Pancasila values a habit as part "
        "of national identity; analyse the dynamics of the implementation of the 1945 Constitution, show democratic "
        "attitudes based on the 1945 Constitution in the era of information openness, analyse cases of violations of "
        "citizens' rights and neglect of their obligations and formulate solutions as a form of legal protection, and "
        "analyse the unity of Pancasila and the 1945 Constitution; analyse potential conflicts and offer fair solutions "
        "to problems of diversity in society, and design joint activities based on gotong royong in daily life; and "
        "demonstrate democratic practice grounded in Pancasila in national life, analyse and formulate solutions to the "
        "threats, challenges, obstacles and disturbances (ATHG) facing Indonesia, and analyse Indonesia's system of "
        "government and the roles of state institutions in politics, economics, social affairs, culture, defence and "
        "security."
    ),
    # ------------------------------------------------------------------ ENGLISH
    ("D", "English"): (
        "At the end of Phase D, students are able to understand the entire flow of information, main ideas and details "
        "of oral texts about everyday topics or topics of interest, and use English to express ideas and experiences "
        "orally in various types of texts using simple and compound sentences, both formally and informally, in line "
        "with the context (Listening – Speaking); understand the entire flow of information and the explicit and "
        "implicit information in various types of written or multimodal texts about everyday topics or topics of "
        "interest and respond in line with the context (Reading – Viewing); and communicate their ideas and experiences "
        "in various types of written or multimodal texts about everyday topics or topics of interest, beginning to use "
        "simple and compound sentences with appropriate text structures and language features, and express their "
        "opinions and defend their arguments on issues related to everyday topics or topics of interest "
        "(Writing – Presenting)."
    ),
    ("E", "English"): (
        "At the end of Phase E, students are able to understand the entire flow of information, main ideas and details "
        "in fiction and non-fiction spoken texts about various topics relevant to everyday life or current issues, and "
        "use English to express their opinions and defend their arguments about the topics discussed "
        "(Listening – Speaking); understand the entire flow of information and analyse and infer explicit and implicit "
        "information in fiction and non-fiction written and multimodal texts about everyday topics or current issues "
        "(Reading – Viewing); and communicate their ideas and experiences in written or multimodal fiction and "
        "non-fiction texts using different print and digital media to achieve specific goals with appropriate text "
        "structures and language features, and express their opinions and defend their arguments about everyday "
        "topics or current issues (Writing – Presenting)."
    ),
    ("F", "English"): (
        "At the end of Phase F, students are able to understand the entire flow of information in fiction and "
        "non-fiction spoken texts about current issues or topics related to other subjects, and use English to express "
        "their opinions and defend their arguments about the topics discussed (Listening – Speaking); evaluate explicit "
        "and implicit information in fiction and non-fiction written and multimodal texts about current issues or "
        "topics related to other subjects (Reading – Viewing); and communicate ideas and experiences in written or "
        "multimodal fiction and non-fiction texts with appropriate and complex text structures and language features, "
        "using different print and digital media for different purposes, demonstrate correction strategies in writing "
        "conventions with the help of a teacher or independently, and express their opinions and defend their "
        "arguments on current issues or topics related to other subjects (Writing – Presenting)."
    ),
    ("F", "Advanced English"): (
        "At the end of Phase F (Advanced English), students are able to understand the storyline or information in "
        "narrative, exposition and discussion texts on current issues and topics related to other subjects in spoken "
        "or multimodal form, and use English to express their opinions and defend their arguments about the topics "
        "discussed (Listening – Speaking); evaluate and reflect on explicit and implicit information in narrative, "
        "exposition and discussion texts on national and global current issues or topics related to other subjects in "
        "written or multimodal form (Reading – Viewing); and communicate ideas and experiences in narrative, exposition "
        "and discussion texts on various topics with appropriate, clear and detailed text structures and language "
        "features using print and digital modes, including writing short stories, opinion pieces whose arguments are "
        "supported by data and facts, and discussions of the benefits and drawbacks, or the arguments for and against, "
        "a controversial current issue (Writing – Presenting)."
    ),
    # ------------------------------------------------------------------ BAHASA INDONESIA
    ("D", "Bahasa Indonesia"): (
        "At the end of Phase D, students are able to analyse ideas, views, instructions and/or messages in non-literary "
        "aural texts and the intrinsic elements of literary aural texts (Listening); analyse ideas, views, instructions "
        "and/or messages in various visual and/or audiovisual texts to find explicit and implicit meanings, interpret "
        "information to express concern and/or pro or contra opinions, and evaluate the quality and credibility of "
        "texts using other sources of information (Reading and Viewing); present ideas, views, instructions and/or "
        "messages to propose suggestions and offer solutions in monologues, logical dialogues and various text types "
        "critically and creatively, and present expressions of concern through various texts and multimodal texts "
        "(Speaking and Presenting); and write ideas, views, instructions, messages, experiences and/or imagination in "
        "various text types logically, critically, creatively, engagingly and/or beautifully, write expressions of "
        "concern and/or pro or contra opinions in multimodal texts, and use new vocabulary with denotative, connotative "
        "and figurative meanings (Writing)."
    ),
    ("E", "Bahasa Indonesia"): (
        "At the end of Phase E, students are able to evaluate ideas, views, instructions and/or messages in "
        "non-literary aural texts and the intrinsic and extrinsic elements of literary aural texts (Listening); evaluate "
        "information in various visual and/or audiovisual texts to find explicit and implicit meanings, creatively "
        "interpret information to express ideas and feelings (sympathy, care and empathy), evaluate the quality and "
        "credibility of texts using other sources of information, and compare the content of texts (Reading and "
        "Viewing); present ideas, views, instructions and/or messages in monologues, dialogues and/or talk shows "
        "systematically, critically and/or creatively, and creatively express concern through various texts and "
        "multimodal texts (Speaking and Presenting); and write ideas, views, instructions, messages and/or imagination "
        "in various text types logically, critically and creatively, and publish their work in print, electronic "
        "and/or digital media (Writing)."
    ),
    ("F", "Bahasa Indonesia"): (
        "At the end of Phase F, students are able to evaluate ideas, feelings, views, instructions and/or messages in "
        "non-literary aural texts and appreciate literary aural texts (Listening); evaluate information in various "
        "visual and/or audiovisual texts to find explicit and implicit meanings based on the principles of logical "
        "reasoning, reflect on ideas and views based on logical reasoning, and appreciate various visual and/or "
        "audiovisual texts (Reading and Viewing); present ideas, feelings, views, instructions, messages and/or "
        "linguistic creativity in monologues, dialogues, talk shows and other text types logically, systematically, "
        "critically and creatively in line with Indonesian norms of politeness and culture, present literary works "
        "creatively and engagingly, and defend research findings with arguments (Speaking and Presenting); and write "
        "ideas, views, imagination and/or metacognitive knowledge in various text types logically, critically and "
        "creatively, and publish their work in print, electronic and/or digital media (Writing)."
    ),
    ("F", "Advanced Bahasa Indonesia"): (
        "At the end of Phase F (Advanced Bahasa Indonesia), students are able to evaluate non-literary aural texts used "
        "in social, academic and professional contexts and appreciate Indonesian and world literature in aural and "
        "audio form (Listening); evaluate print and digital texts used in social, academic and/or professional "
        "contexts and appreciate the Indonesian and world literature they read and view (Reading and Viewing); present "
        "texts in social, academic and/or professional contexts through various media and present Indonesian and world "
        "literature in digital form or as a performance (Speaking and Presenting); and write various text types for "
        "social, academic and professional contexts, adapt Indonesian and world literary texts into oral, print or "
        "digital multimedia forms, and publish their work in print and digital media (Writing)."
    ),
    # ------------------------------------------------------------------ HEALTH AND PHYSICAL EDUCATION (PJOK)
    ("D", "Health and Physical Education"): (
        "At the end of Phase D, students are able to apply movement skills and transfer them to various movement "
        "situations, and demonstrate movement strategies that can be used to improve skill performance (Moving "
        "Skilfully); prove which movement strategies are most effective in different situations, investigate rule "
        "modifications that support fair play and inclusive participation, and apply leadership, collaboration and "
        "group decision-making in various physical activities (Learning Through Movement); participate in physical "
        "activity, explain the body's responses to different levels of intensity, and explain strategies to increase "
        "physical activity and prevent sedentary behaviour (Active Lifestyle); and analyse lifestyle-related health "
        "risks and design preventive actions through physical activity based on health authority recommendations, "
        "design a healthy diet based on an analysis of nutritional content matched to their physical activity needs, "
        "and practise first-aid procedures for injuries that put health and safety at risk (Choosing a Healthy Life)."
    ),
    ("E", "Health and Physical Education"): (
        "At the end of Phase E, students are able to apply specific movement skills in a variety of challenging "
        "situations and develop movement strategies for success across those situations (Moving Skilfully); reflect on "
        "the transfer of mastered movement strategies to different situations, demonstrate fair play and evaluate the "
        "influence of ethical behaviour on individual and group performance, and apply team decision-making strategies "
        "that show leadership and collaboration (Learning Through Movement); participate in fitness activities, "
        "investigate the health impact of regular participation, and design strategies to increase fitness activity "
        "for health (Active Lifestyle); and evaluate lifestyle-related health risks and preventive actions through "
        "physical activity and promote them through various media, evaluate healthy diets based on an analysis of "
        "nutritional content matched to physical activity needs, and practise first aid (Choosing a Healthy Life)."
    ),
    ("F", "Health and Physical Education"): (
        "At the end of Phase F, students are able to evaluate specific movement skills and movement strategies in a "
        "variety of challenging situations to improve performance (Moving Skilfully); evaluate mastered movement "
        "strategies in new, challenging situations, evaluate fair play and reflect on the influence of ethical "
        "behaviour on individual and group performance, and evaluate team decision-making strategies that show "
        "leadership and collaboration (Learning Through Movement); participate in fitness activities, evaluate the "
        "health impact of regular participation and evaluate the effectiveness of fitness improvement strategies "
        "(Active Lifestyle); and advocate an active and healthy lifestyle through physical activity using various "
        "media, advocate healthy, balanced nutrition to others according to their physical activity needs, and practise "
        "life-saving actions according to standard operating procedures (Choosing a Healthy Life)."
    ),
    # ------------------------------------------------------------------ MUSIC
    ("D", "Music"): (
        "At the end of Phase D, students are able to recognise and apply the elements of music (pitch, rhythm and "
        "melody) using technology-based instruments suited to local conditions and identify the characteristics of "
        "music from various genres and eras (Experiencing); give feedback on their own and others' playing and musical "
        "works according to genre using appropriate musical terms (Reflecting); apply the whole process of musical "
        "practice to improve and develop their musical skills, perform simple music from their own region and the "
        "Nusantara, and perform modern Indonesian works with appropriate interpretation and expression, individually "
        "or in groups (Thinking and Working Artistically); recognise and produce simple songs by developing rhythm and "
        "melody using various instruments (Creating); and show interest, empathy and concern for issues in their "
        "surroundings through musical activities (Impacting)."
    ),
    ("E", "Music"): (
        "At the end of Phase E, students are able to identify and explain the elements of music (pitch, rhythm, "
        "melody, harmony, timbre, tempo and dynamics) using instruments with technology suited to local conditions, "
        "and analyse music from various genres, eras and instruments (Experiencing); explain the results of analysing "
        "their own and others' playing and musical works according to technique and genre using appropriate musical "
        "terms (Reflecting); undertake musical practice mindfully to improve and develop their skills, perform "
        "Nusantara music expressively, and perform modern Indonesian works with appropriate interpretation and "
        "expression, individually or in groups (Thinking and Working Artistically); create, perform and document "
        "original musical works that express personal experiences or issues in society (Creating); and apply the "
        "positive impact of musical activity in their everyday behaviour (Impacting)."
    ),
    ("F", "Music"): (
        "At the end of Phase F, students are able to listen to and explore the elements of music (pitch, rhythm, "
        "melody, harmony, timbre, tempo and dynamics) using instruments with technology suited to local conditions, and "
        "evaluate musical works musically and responsibly (Experiencing); apply the results of evaluating their solo "
        "and group playing (Reflecting); carry out and document their musical habits carefully, independently or "
        "collaboratively, demonstrating mastery of musical elements, musical understanding and skills, and awareness of "
        "diverse contexts in musical practice, and perform as a youth ensemble using works from other countries with "
        "technology suited to local conditions (Thinking and Working Artistically); create, perform and document "
        "collaborative works applying performance management (Creating); and engage fully in complex collaborative "
        "musical activities that broaden their experience and improve their playing skills, and apply these in daily "
        "life (Impacting)."
    ),
    # ------------------------------------------------------------------ ARTS AND CRAFTS (PRAKARYA KERAJINAN)
    ("D", "Arts and Crafts"): (
        "At the end of Phase D, students are able to understand the process of observing and exploring craft products "
        "based on the characteristics of form, materials, tools, techniques and production procedures in line with the "
        "potential of their environment and local wisdom (Exploration and Observation); design craft products using "
        "materials, tools, techniques and production procedures that take environmental potential and local wisdom "
        "into account (Design and Planning); make craft products according to their designs and present them through "
        "an appropriate product display (Production); and reflect on the processes of observation, exploration and "
        "design and evaluate the craft products (Evaluation and Reflection)."
    ),
    ("E", "Arts and Crafts"): (
        "At the end of Phase E, students are able to explore a variety of Nusantara craft products from various "
        "sources based on their ergonomic aspects and economic value (Exploration and Observation); design Nusantara "
        "craft products by modifying materials, tools, techniques and production procedures based on an analysis of "
        "market needs and/or available resources (Design and Planning); make economically valuable Nusantara craft "
        "products based on their designs and present them with a display and/or packaging (Production); and use "
        "reflection on observation, exploration, design and production to evaluate craft products and suggest "
        "improvements (Evaluation and Reflection)."
    ),
    ("F", "Arts and Crafts"): (
        "At the end of Phase F, students are able to analyse business opportunities for craft products based on "
        "internal and external potential (Exploration and Observation); plan craft products and their marketing "
        "strategies in the form of a business proposal (Design and Planning); make and package craft products and "
        "market them according to the business proposal (Production); and evaluate the craft products and reflect on "
        "the planning, production and marketing processes in entrepreneurial activity (Evaluation and Reflection)."
    ),
}

CP_SUBJECTS = sorted({subject for (_, subject) in CP_BY_PHASE})


def expand_cp_by_phase():
    """Ubah CP_BY_PHASE menjadi {(fase, kelas, subject): [paragraf]} untuk semua kelas di fase itu."""
    out = {}
    for (phase, subject), paragraph in CP_BY_PHASE.items():
        for class_level in PHASE_CLASSES.get(phase, []):
            out[(phase, class_level, subject)] = [paragraph]
    return out

# Job Posting Skill Extractor

**Student:** Dheeban Raj S\
**Course:** T.I.M.E. Generative AI Module\
**Project ID:** AI-11\
**Project Type:** Generative AI Mini Project\
**Technologies:** Python · Streamlit · Groq API · Pandas · Matplotlib

## About Me

I am Dheeban Raj S, a Computer Science and Engineering student
interested in Python programming, Artificial Intelligence, Data Science
and Generative AI.

Through the T.I.M.E. Generative AI Module, I learned how to use AI
tools, write effective prompts, integrate Large Language Models (LLMs)
into Python applications and develop practical AI-powered solutions.

## Skills Learned

-   Python Programming
-   Generative AI and Large Language Models (LLMs)
-   Prompt Engineering
-   Streamlit Application Development
-   Data Analysis using Pandas
-   Data Visualization using Matplotlib
-   Groq API Integration
-   JSON Parsing and Data Validation
-   AI-assisted Application Development

## Mini Project: Job Posting Skill Extractor

### Project Description

Job Posting Skill Extractor is a Python-based web application developed
using Streamlit and Generative AI. It analyses job-posting descriptions
and identifies the technical and soft skills requested by employers.

Users upload a CSV file containing job postings and select a job role.
The application uses the Groq API to extract skills from each
description, checks whether each extracted skill is supported by the
original text or a known synonym, and uses Python and Pandas to
calculate how frequently each verified skill appears in the selected
role.

The application helps students and job seekers understand the skills
commonly requested for a target role and identify skills they may want
to learn.

### Objectives

-   Upload and preview job-posting data from a CSV file.
-   Extract technical and soft skills from job descriptions using
    Generative AI.
-   Request structured JSON output from the AI model.
-   Normalize common skill abbreviations and synonyms.
-   Verify extracted skills against the original job description.
-   Calculate skill frequencies for a selected job role.
-   Display the top 10 in-demand skills for that role.
-   Generate an AI-written summary based on Python-calculated skill
    counts.
-   Download the verified skill-extraction results as a CSV file.

### Technologies Used

  Technology            Purpose
  --------------------- ------------------------------------------------------------
  Python                Application logic, validation and skill verification
  Streamlit             Web interface, file upload, tables, charts and downloads
  Groq API              AI-based skill extraction and role-specific summary
  Pandas                CSV processing, filtering and skill-frequency calculations
  Matplotlib            Top 10 skills bar chart
  JSON                  Parsing structured AI responses
  Python-dotenv         Loading the Groq API key from a local `.env` file
  Regular Expressions   Text normalization and skill-evidence matching

**Groq model:** Configure the model ID supported by your Groq account in
the application. If the app uses a default model, make sure this README
matches that setting before submission.

### Features

1.  **CSV Upload:** Upload a job-postings dataset through the Streamlit
    interface.
2.  **Data Validation:** Check that the CSV contains the required
    columns.
3.  **Dataset Preview:** View the uploaded job-posting records before
    processing.
4.  **AI Skill Extraction:** Use the Groq API to extract technical and
    soft skills from each job description.
5.  **Structured JSON Output:** Ask the AI model to return skills in a
    JSON array for easier processing.
6.  **Skill Normalization:** Convert known abbreviations into standard
    skill names, such as `JS` to `JavaScript` and `ML` to
    `Machine Learning`.
7.  **Evidence Verification:** Check extracted skills against the
    original description or an accepted synonym. Unsupported skills are
    removed.
8.  **Role Selection:** Select a job role to analyse its skill
    requirements.
9.  **Skill-Demand Analysis:** Calculate skill counts using Python and
    Pandas and display the top 10 skills in a bar chart.
10. **AI Role Summary:** Generate a short explanation of the leading
    skills using the calculated results.
11. **CSV Export:** Download the verified skill results for further
    analysis.

### Expected Dataset Format

The application expects a CSV file with these columns:

  Column          Description
  --------------- ------------------------------
  `job_id`        Unique job-posting ID
  `company`       Company name
  `role`          Job title or role
  `location`      Job location or city
  `experience`    Required years of experience
  `description`   Full job description text

The project brief specifies a dataset containing **at least 80 job
postings**. Add the final dataset as `data/job_postings.csv` before
testing and submission.

**Dataset source:** Add the actual dataset name and source link used in
your submission. Do not claim a source until you have selected and
checked the dataset.

### How the Application Works

1.  The user uploads a CSV file containing job postings.
2.  Pandas reads the file and checks for the required columns.
3.  The application displays a preview of the uploaded data.
4.  The user selects a job role.
5.  The application sends the relevant job-description text to the Groq
    API.
6.  The AI model extracts technical and soft skills and returns a JSON
    array.
7.  Python parses the response and normalizes recognized synonyms.
8.  A verification function checks whether each skill is supported by
    the original description or a known synonym.
9.  Unsupported skills are removed.
10. Pandas calculates the frequency of each verified skill for the
    selected role.
11. Streamlit displays the extracted skills, top 10 skills chart and
    role-specific summary.
12. The user can download the verified results as a CSV file.

**Important:** The AI model extracts skills and helps write the role
summary. Python and Pandas perform the numerical calculations, including
skill counts and rankings.

### Skill Verification Examples

The application recognizes selected aliases and converts them into
standard names:

  Text found   Standard skill name
  ------------ -----------------------------
  `JS`         JavaScript
  `ML`         Machine Learning
  `AI`         Artificial Intelligence
  `NLP`        Natural Language Processing
  `SQL`        Structured Query Language

An extracted skill is retained only when the skill itself or an accepted
synonym is found in the original job description. This verification step
helps reduce unsupported AI-generated results.

### Project Folder Structure

``` text
job-posting-skill-extractor/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── test-log.md
├── 5-reflection.md
│
├── data/
│   ├── README.md
│   └── job_postings.csv
│
└── prompts/
    ├── skill_extraction.txt
    └── role_summary.txt
```

`job_postings.csv` is the dataset to be added by the student; it is not
included in the starter project package.

### How to Run the Project

#### Step 1: Install Python

Install a supported version of Python and confirm that Python and pip
are available from your terminal.

#### Step 2: Download or clone the project

Open the project folder in Visual Studio Code or a terminal.

#### Step 3: Install the required libraries

``` bash
pip install -r requirements.txt
```

#### Step 4: Add the Groq API key

Create a file named `.env` in the project folder and add:

``` env
GROQ_API_KEY=your_groq_api_key
```

Replace the example value with your own API key.

#### Step 5: Add the dataset

Place your CSV file in the `data` folder and name it:

``` text
job_postings.csv
```

Make sure it contains at least 80 job postings and all six required
columns listed above. Upload the CSV through the Streamlit app when
prompted.

#### Step 6: Run the Streamlit application

``` bash
streamlit run app.py
```

The application will open in your browser. Upload the job-postings CSV,
select a role and start analysing the skills.

### Testing

The project includes a `test-log.md` file for recording test inputs and
their actual results.

Important cases to test include:

-   A valid CSV containing at least 80 job postings.
-   An empty CSV file.
-   A CSV missing one or more required columns.
-   A job description with very little text.
-   A description written as bullet points.
-   A description containing skill abbreviations such as JS or ML.
-   An AI response containing invalid JSON.
-   An AI response containing a skill that is not present in the
    description.
-   A Groq API error or unavailable API key.
-   A role with no matching job postings.

**Test status:** Update `test-log.md` after running the application.
Record the actual Pass or Fail result for each test; do not mark
untested cases as passed.

### Privacy and API Key Security

-   Keep the Groq API key in `.env` during local development.
-   Never upload `.env` or publish the API key on GitHub.
-   Use Streamlit Secrets when deploying the application.
-   Do not upload confidential job-posting data or personal information.
-   Review the dataset and API usage before sharing the application
    publicly.

### Future Enhancements

-   Add PDF and Excel export options for reports.
-   Support additional job roles and larger datasets.
-   Add more interactive charts and filters.
-   Improve synonym coverage for technical and soft skills.
-   Add comparison between multiple job roles.
-   Provide learning-resource suggestions for skills identified in job
    descriptions.

### Learning Outcomes

Through this mini project, I learned how to integrate a Large Language
Model with a Python application using the Groq API. I gained practical
experience in prompt engineering, structured JSON responses, CSV data
processing with Pandas, skill verification, and building an interactive
dashboard with Streamlit.

I also learned that AI-generated information should be checked against
the original source. In this project, Python verifies extracted skills
and performs all numerical calculations instead of relying on the AI
model to calculate the results.

This project helped me understand how Generative AI can be combined with
traditional programming and data analysis to build useful applications
for students and job seekers.

------------------------------------------------------------------------

**Student:** Dheeban Raj S\
**Course:** T.I.M.E. Generative AI Module\
**Project:** Job Posting Skill Extractor\
**Project ID:** AI-11

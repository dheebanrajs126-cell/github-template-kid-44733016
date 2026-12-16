# My AI Portfolio – Dheeban Raj S

Welcome to my personal GitHub AI Portfolio! This repository showcases my learning, practical experiments, coding activities, productivity tasks and individual AI mini-project completed as part of the **T.I.M.E. Generative AI Module**.

## Student Information

- **Name:** Dheeban Raj S
- **Course:** B.E. Computer Science and Engineering
- **Programme:** T.I.M.E. Generative AI Module
- **Project ID:** AI-11
- **Project Name:** Job Skill Extractor

## About Me

I am Dheeban Raj S, a Computer Science and Engineering student interested in Python programming, Artificial Intelligence, Data Science and Generative AI.

Through the Generative AI Module, I learned how to use AI tools for prompt engineering, coding, debugging, productivity and application development. I enjoy exploring new technologies and developing practical applications that solve real-world problems.

## Skills I Learned

- Python Programming
- Generative AI and Large Language Models (LLMs)
- Prompt Engineering
- AI-Assisted Coding and Debugging
- Streamlit Application Development
- Data Analysis using Pandas
- CSV Data Processing
- Data Visualization
- Groq API Integration
- JSON Processing and Validation
- Git and GitHub
- Testing and Responsible AI Usage

## My Work

| Day | Folder / File | What is Inside |
|---|---|---|
| Day 1 | `day1/` | AI tool comparison and hallucination log |
| Day 2 | `1-prompt-templates/` | Five prompt examples, before-and-after comparisons and score sheet |
| Day 3–4 | `2-ai-coding/` | AI-assisted code, bug identification, proposed fix and explanation |
| Day 4 | `3-productivity/` | Project summary, professional email and presentation slide outline |
| Day 5 | `4-ai-mini-project/` | Job Skill Extractor application |
| Day 5 | `5-reflection.md` | Reflection on what AI did well, where it failed and what I learned |

## Mini Project: AI-11 – Job Skill Extractor

### Project Description

Job Skill Extractor is a Python-based web application developed using Streamlit, Pandas and the Groq API.

The application analyses job postings provided through a CSV file and extracts technical and soft skills from job descriptions using a Generative AI model. It normalizes skill names and aliases, checks extracted skills against the original job description, and calculates skill frequencies for a selected job role.

The application helps users understand which skills are commonly requested in different job postings and roles.

### Objectives

- Analyse job postings stored in a CSV file.
- Extract technical and soft skills from job descriptions.
- Normalize different names and aliases for the same skill.
- Verify extracted skills against the original job description.
- Summarize commonly requested skills for a selected role.
- Display skill frequency information using tables and charts.
- Allow users to export processed results as a CSV file.

### Technologies Used

- **Python** – application logic and data processing
- **Streamlit** – interactive web application interface
- **Pandas** – CSV loading, cleaning and analysis
- **Groq API** – Generative AI-based skill extraction
- **JSON** – structured AI output
- **Python-dotenv** – optional environment-variable configuration
- **CSV** – job posting dataset and exported results

### Features

- **CSV Upload:** Upload a dataset containing job postings.
- **Data Validation:** Check that the required job-posting columns are available.
- **Skill Extraction:** Use the Groq API to identify technical and soft skills in job descriptions.
- **Structured Output:** Request skill information in JSON format for easier processing.
- **Skill Normalization:** Map common aliases to consistent skill names, such as `JS` to `JavaScript` and `ML` to `Machine Learning`.
- **Evidence Verification:** Check whether extracted skills are supported by the original job description.
- **Role-Based Summary:** Select a job role and review its commonly requested skills.
- **Skill Frequency Analysis:** Count how often skills appear in the processed postings.
- **Data Visualization:** Present skill-frequency results using charts.
- **CSV Export:** Download the processed skill-extraction results.

### Expected Dataset Columns

The input CSV file should contain these columns:

| Column | Description |
|---|---|
| `job_id` | Unique identifier for the job posting |
| `company` | Company name |
| `role` | Job role or job title |
| `location` | Job location |
| `experience` | Required experience information |
| `description` | Full job description used for skill extraction |

The course project guide requires a dataset containing at least **80 job postings**. Add the dataset file as `data/job_postings.csv` before running the application.

### Project Structure

```text
job-posting-skill-extractor/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── data/
│   ├── README.md
│   └── job_postings.csv
│
└── prompts/
    ├── role_summary.txt
    └── skill_extraction.txt
```

*The `job_postings.csv` file is the dataset to add. Keep private API keys out of the repository.*

### How to Run the Project

**Step 1: Clone your GitHub repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd job-posting-skill-extractor
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Configure the Groq API key**

Create a `.env` file in the project folder if the application is configured to read environment variables, and add:

```env
GROQ_API_KEY=your_groq_api_key
```

Alternatively, use the API-key input provided by the application, if available.

**Important:** Never upload your real API key or `.env` file to GitHub. Use `.env.example` as a template with a placeholder value only.

**Step 5: Add the dataset**

Place your job-posting CSV file in the `data/` folder and name it:

```text
job_postings.csv
```

Make sure it contains the six expected columns listed above and at least 80 job postings, as required by the project guide.

**Step 6: Run the application**

```bash
streamlit run app.py
```

**Step 7: Use the application**

- Upload or select the job-posting CSV file, according to the app interface.
- Process the job descriptions to extract skills.
- Select a job role to view its skill summary.
- Review the extracted skills and frequency charts.
- Download the processed results as a CSV file, if the export option is available.

### Testing and Validation

The project includes a test log with scenarios for checking the application. Run the tests manually and record the actual result for each scenario before marking it as passed.

Important checks include:

- Valid CSV file with all required columns.
- CSV file with missing required columns.
- Empty or blank job descriptions.
- Skill extraction from a normal job description.
- Skill alias normalization.
- Verification that extracted skills appear in the source description.
- Role-based skill summaries.
- Skill-frequency calculations.
- CSV export.
- Handling of API errors or invalid API responses.

AI-generated skill extraction can be incomplete or incorrect. Review the original job description and verify results before relying on them.

### Future Enhancements

- Support additional job-posting file formats.
- Add more job roles and skill categories.
- Improve skill normalization and evidence checking.
- Add filters for location, experience and company.
- Compare skill requirements across multiple roles.
- Export reports as PDF or Excel.
- Add more automated tests and improve error handling.
- Improve the dashboard with additional visualizations.

### Learning Outcomes

Through this mini-project, I learned how to:

- Integrate a Generative AI API into a Python application.
- Build an interactive web application using Streamlit.
- Read, clean and analyse CSV data using Pandas.
- Design prompts for structured AI responses.
- Process and validate JSON output.
- Normalize skill names and verify extracted information.
- Visualize data using charts.
- Test and troubleshoot an AI-powered application.
- Understand the importance of checking AI outputs instead of trusting them blindly.

This project helped me understand how Generative AI can be used to analyse job descriptions and identify the skills required in different career roles.

## Learning and Experience

The T.I.M.E. Generative AI Module helped me improve my practical knowledge of AI tools, prompt engineering, Python programming and application development.

I learned that AI can improve productivity and support application development, but its outputs must be tested, reviewed and verified before being used.

## Acknowledgement

I would like to thank T.I.M.E. for providing the opportunity to learn and explore Generative AI through practical activities and individual project development.

This GitHub portfolio represents my learning journey, practical work and progress throughout the programme.


https://github.com/user-attachments/assets/f9dc0af5-1657-48e0-8ffd-eede5ecaaf64
# Job Posting Skill Extractor

**Project ID:** AI-11\
**Student:** Dheeban Raj S\
**Project duration:** 3 hours\
**Tech stack:** Streamlit · Groq API · Pandas

## 1. Project Overview

The Job Posting Skill Extractor is a Generative AI mini-project that
extracts technical and soft skills from job descriptions and shows which
skills are most in demand for a selected job role.

Users upload a CSV file containing job postings. The application
extracts skills from each job description, verifies that each skill is
supported by the original description or a listed synonym, and uses
Python/Pandas to calculate skill frequency.


https://github.com/user-attachments/assets/495b2589-9ba0-4179-9bee-26af45b0cbde



## 2. Project Goals

-   Upload and preview a job-postings CSV file.
-   Extract technical and soft skills from job descriptions using the
    Groq API.
-   Return extracted skills as a JSON array.
-   Normalize common skill synonyms, such as `JS` to `JavaScript` and
    `ML` to `Machine Learning`.
-   Verify extracted skills against the original description and remove
    unsupported skills.
-   Show the top 10 skills for a selected role.
-   Display extracted skills in a table and allow the results to be
    downloaded as CSV.
-   Generate a skill-demand summary for the selected role.

## 3. Intended User

The primary user is a student or job seeker who wants to understand the
skills commonly requested for a target job role and prioritize which
skills to learn.

## 4. Dataset

The application expects a CSV file named `job_postings.csv` with **at
least 80 rows**.

  Column          Description
  --------------- ------------------------------
  `job_id`        Unique job posting ID
  `company`       Company name
  `role`          Job title
  `location`      City
  `experience`    Required years of experience
  `description`   Full job description text

**Dataset source:** Synthetic or public dataset (for example, Kaggle).\
**Dataset used in final testing:**
`[Add the exact dataset name and source link]`

The app checks for the required columns and displays a clear message if
the file is empty, invalid, or missing required columns.

## 5. System Workflow

1.  The user uploads a CSV file through Streamlit.
2.  Pandas reads the file, validates its required columns, and displays
    a preview.
3.  The user selects a job role.
4.  Python prepares only the job description text needed for extraction.
5.  The Groq API extracts technical and soft skills and returns a JSON
    array.
6.  Python parses the response, normalizes known synonyms, and checks
    each skill against the original description or synonym list.
7.  Unsupported skills are dropped, and the number of dropped skills is
    recorded.
8.  Pandas filters the selected role and calculates skill frequencies.
9.  Streamlit displays the verified skills table, top 10 skills bar
    chart, and role-specific skill-demand summary.
10. The user can download the extracted skill data as a CSV file.

## 6. Technology Stack

  -----------------------------------------------------------------------
  Tool / Library                      Purpose
  ----------------------------------- -----------------------------------
  Python                              Application logic, validation, and
                                      skill verification

  Streamlit                           Web interface, CSV upload, tables,
                                      chart display, and download

  Groq API                            LLM-based skill extraction and role
                                      skill-demand summary

  Pandas                              Dataset handling, filtering,
                                      frequency counts, and output
                                      preparation

  Matplotlib                          Top 10 skills bar chart

  `groq` Python package               Calls the Groq API from Python

  `python-dotenv`                     Loads the local API key from `.env`

  `json`                              Parses the LLM's JSON output

  `re`                                Text and synonym matching
  -----------------------------------------------------------------------

## 7. AI and Code Responsibilities

### Groq LLM

-   Extract technical and soft skills from a job description.
-   Return the extracted skills in the requested JSON format.
-   Write a skill-demand summary for the selected role based on
    calculated results provided to it.

### Python and Pandas

-   Validate the uploaded CSV and required columns.
-   Normalize known synonyms.
-   Verify extracted skills against the original description or listed
    synonyms.
-   Drop unsupported skills.
-   Calculate all skill counts, totals, averages, filters, and rankings.
-   Prepare the verified output table and downloadable CSV.

**Important:** The LLM does not calculate skill counts or totals. All
numerical analysis is performed in code.

## 8. Skill Verification Rule

Each extracted skill must appear in the original job description or
match a listed synonym. Python performs a substring or synonym check and
drops any skill that fails.

Examples of synonym normalization:

-   `JS` → `JavaScript`
-   `ML` → `Machine Learning`

The application reports how many extracted skills were dropped by the
verification check.

## 9. Output

The application provides:

-   A preview of the uploaded dataset.
-   An extracted-skills table.
-   A top 10 skills bar chart for the selected role.
-   A skill-demand summary for the selected role.
-   A CSV download of the verified skills.

Recommended result structure: one row per job posting and verified
skill.

  `job_id`     `role`         `skill`
  ------------ -------------- ------------------------
  Example ID   Example role   Example verified skill

## 10. Error Handling

The application displays clear messages for:

-   Empty or invalid CSV files.
-   Missing required columns.
-   Empty job descriptions or no extracted skills.
-   Groq API failures.
-   Invalid or unexpected LLM output.
-   Skills that fail verification.

## 11. Privacy and API Key Security

-   The Groq API key is read from `.env` during local development or
    Streamlit app Secrets during deployment.
-   The API key must not be hardcoded or committed to GitHub.
-   Only the rows and columns required for the prompt are sent to the
    LLM; the entire CSV is not sent.
-   Do not upload real personal or confidential data.
-   If real company data is used, company names are hidden in charts as
    required by the project brief.

## 12. Testing

At least 10 test inputs will be run and recorded in `test-log.md` with
pass/fail results.

Required edge cases include:

-   A very short job description.
-   A job description written in bullet-point format.
-   Invalid or empty CSV input.
-   Missing required columns.
-   Empty or invalid AI output.
-   A skill returned by the LLM that is not present in the description
    or synonym list.

One prompt change will be made, followed by a re-test. The README and
test log should report honestly whether the change improved the result.

**Test results:** `[Add actual pass/fail results after testing]`\
**Prompt improvement and re-test:**
`[Describe the one prompt change and observed result]`

## 13. Project Structure

``` text
job-posting-skill-extractor/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── data/
│   └── job_postings.csv
├── prompts/
│   ├── skill_extraction.txt
│   └── role_summary.txt
├── src/
│   ├── data_processor.py
│   ├── skill_extractor.py
│   ├── skill_validator.py
│   └── analysis.py
└── test-log.md
```

The `src/` modules are a suggested organization. The assignment requires
the Streamlit app in `app.py`; the implementation may keep helper logic
in that file if preferred.

## 14. Run Locally

1.  Clone or download this repository.

2.  Install the dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

3.  Create a `.env` file and add your Groq API key:

    ``` text
    GROQ_API_KEY=your_groq_api_key
    ```

4.  Run the application:

    ``` bash
    streamlit run app.py
    ```

Do not share or commit your `.env` file.

## 15. Deployment

The planned deployment platform is **Streamlit Community Cloud**.

-   Add `GROQ_API_KEY` to the app's Secrets settings.
-   Do not include the real API key in the repository.
-   Confirm the deployed app works end-to-end with the sample CSV.
-   Add the live app URL here: `[Add deployed app link]`

## 16. Constraints and Scope

-   The project follows the provided AI-11 brief and its required
    technology stack.
-   The project is designed for a 3-hour mini-project.
-   Skill counts, totals, averages, filters, and rankings are computed
    in code.
-   Clustering is not required by the brief and is not included in the
    planned scope.
-   No paid services beyond the permitted Groq API access and deployment
    limits should be assumed.

## 17. Model and Prompt Details

**Groq model used:**
`[Add the exact model ID used in your application]`\
**Skill extraction prompt:** `prompts/skill_extraction.txt`\
**Role summary prompt:** `prompts/role_summary.txt`

The exact model ID and final prompts must match the implementation.

## 18. Responsible AI

-   The extractor reports skills supported by the job description or the
    defined synonym list.
-   Unsupported extracted skills are removed by a programmatic
    verification step.
-   The application is intended to help users understand job-posting
    skill demand; it does not guarantee employment or determine a
    person's suitability for a job.
-   Dataset source, test results, and prompt improvement results should
    be reported accurately.

## 19. Submission Checklist

-   [ ] `app.py`
-   [ ] `requirements.txt`
-   [ ] Sample CSV in `data/`
-   [ ] All prompts in `prompts/`
-   [ ] `.env.example` with no real secrets
-   [ ] `README.md`
-   [ ] `test-log.md` with at least 10 test inputs and pass/fail results
-   [ ] Meaningful GitHub commit history
-   [ ] Streamlit Community Cloud deployment
-   [ ] App Secrets configured securely
-   [ ] Sample CSV runs end-to-end on the deployed app
-   [ ] Live app link added to this README

------------------------------------------------------------------------

**Student:** Dheeban Raj S\
**Project:** Job Posting Skill Extractor\
**Assignment ID:** AI-11

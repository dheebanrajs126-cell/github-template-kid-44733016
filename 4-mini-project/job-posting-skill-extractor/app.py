"""
Job Posting Skill Extractor
Student: Dheeban Raj S
Assignment: AI-11

Run:
    pip install -r requirements.txt
    streamlit run app.py

Set GROQ_API_KEY in .env (local) or Streamlit Secrets (deployment).
Optional: set GROQ_MODEL to the model enabled for your Groq account.
"""

import json
import os
import re
from typing import Any

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="Job Posting Skill Extractor",
    page_icon="🧩",
    layout="wide",
)

REQUIRED_COLUMNS = [
    "job_id",
    "company",
    "role",
    "location",
    "experience",
    "description",
]

# Canonical skill name -> accepted spellings/abbreviations.
# Add synonyms only when they are genuinely equivalent.
SYNONYMS = {
    "JavaScript": ["javascript", "js"],
    "Machine Learning": ["machine learning", "ml"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Cascading Style Sheets": ["cascading style sheets", "css"],
    "HyperText Markup Language": ["hypertext markup language", "html"],
    "Amazon Web Services": ["amazon web services", "aws"],
    "Microsoft Azure": ["microsoft azure", "azure"],
    "Google Cloud Platform": ["google cloud platform", "gcp"],
    "Structured Query Language": ["structured query language", "sql"],
}

SKILL_PROMPT = """
You extract skills from job posting descriptions.

Return ONLY a valid JSON array of strings.
Extract only skills explicitly mentioned in the supplied description:
- Include technical skills and soft skills.
- Do not infer skills from the job title or common expectations.
- Do not include explanations, categories, or skills absent from the text.
- Preserve concise skill names.
Description:
{description}
"""

SUMMARY_PROMPT = """
Write a concise skill-demand summary for the selected job role.
Use only the verified skill names and their counts supplied below.
Do not calculate, change, or invent counts. Do not claim the counts represent
the entire job market; they represent only the uploaded dataset.
Mention the leading skills and briefly describe what a learner may prioritize.
Role: {role}
Verified skill counts (calculated by Python): {counts}
"""


def get_api_key() -> str:
    """Read the Groq key from Streamlit Secrets or the local environment."""
    try:
        secret_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        secret_key = ""
    return secret_key or os.getenv("GROQ_API_KEY", "")


def normalize_text(value: Any) -> str:
    """Lowercase text and collapse punctuation/spacing for matching."""
    text = str(value or "").lower()
    text = re.sub(r"[^a-z0-9+#.]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def find_skill_evidence(skill: str, description: str) -> bool:
    """
    Confirm that a skill or one of its known aliases occurs in the source text.
    This deliberately uses conservative whole-phrase matching.
    """
    source = normalize_text(description)
    candidate = normalize_text(skill)

    aliases = [candidate]
    for canonical, known_aliases in SYNONYMS.items():
        canonical_norm = normalize_text(canonical)
        all_names = [canonical_norm] + [normalize_text(a) for a in known_aliases]
        if candidate in all_names:
            aliases = all_names
            break

    for alias in aliases:
        if not alias:
            continue
        # Word boundaries avoid matching short skills inside unrelated words.
        pattern = r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])"
        if re.search(pattern, source):
            return True
    return False


def canonicalize_skill(skill: str) -> str:
    """Convert recognized aliases to the canonical skill name."""
    normalized = normalize_text(skill)
    for canonical, aliases in SYNONYMS.items():
        accepted = [normalize_text(canonical)] + [normalize_text(a) for a in aliases]
        if normalized in accepted:
            return canonical
    return skill.strip()


def parse_skill_json(content: str) -> list[str]:
    """Parse a JSON array, or a JSON object containing a skills array."""
    content = content.strip()
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError:
        # Recover a JSON array if the model accidentally adds surrounding text.
        match = re.search(r"\[[\s\S]*\]", content)
        if not match:
            raise ValueError("The AI response did not contain a JSON array.")
        parsed = json.loads(match.group(0))

    if isinstance(parsed, dict):
        parsed = parsed.get("skills")

    if not isinstance(parsed, list):
        raise ValueError("AI output must be a JSON array of skills.")

    skills = []
    for item in parsed:
        if isinstance(item, str) and item.strip():
            skills.append(item.strip())
    return skills


def extract_skills(client: Groq, model: str, description: str) -> list[str]:
    """Ask Groq to extract skills from one job description."""
    response = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": SKILL_PROMPT.format(description=description[:12000]),
            }
        ],
    )
    content = response.choices[0].message.content or ""
    return parse_skill_json(content)


def verify_skills(
    extracted: list[str], description: str
) -> tuple[list[str], list[str]]:
    """Normalize and keep only skills evidenced in the original description."""
    verified = []
    dropped = []
    seen = set()

    for skill in extracted:
        canonical = canonicalize_skill(skill)
        if not find_skill_evidence(skill, description):
            dropped.append(skill)
            continue

        key = normalize_text(canonical)
        if key and key not in seen:
            seen.add(key)
            verified.append(canonical)

    return verified, dropped


def analyze_skills(results: pd.DataFrame, selected_role: str) -> pd.DataFrame:
    """Count verified skills with Pandas; never ask the LLM to count."""
    role_rows = results[results["role"] == selected_role]
    if role_rows.empty:
        return pd.DataFrame(columns=["skill", "count"])

    counts = (
        role_rows.groupby("skill", dropna=False)["job_id"]
        .nunique()
        .reset_index(name="count")
        .sort_values(["count", "skill"], ascending=[False, True])
        .head(10)
        .reset_index(drop=True)
    )
    return counts


def make_role_summary(client: Groq, model: str, role: str, counts: pd.DataFrame) -> str:
    """Ask the LLM to summarize already-calculated counts without doing math."""
    if counts.empty:
        return "No verified skills were found for this role."

    count_records = counts.to_dict(orient="records")
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {
                "role": "user",
                "content": SUMMARY_PROMPT.format(
                    role=role,
                    counts=json.dumps(count_records, ensure_ascii=False),
                ),
            }
        ],
    )
    return (response.choices[0].message.content or "").strip()


def load_and_validate_csv(uploaded_file) -> tuple[pd.DataFrame | None, str | None]:
    """Read CSV and validate required columns and useful data."""
    try:
        dataframe = pd.read_csv(uploaded_file)
    except Exception as exc:
        return None, f"Could not read this CSV file: {exc}"

    if dataframe.empty:
        return None, "The uploaded CSV has no data rows."

    dataframe.columns = [str(column).strip() for column in dataframe.columns]
    missing = [column for column in REQUIRED_COLUMNS if column not in dataframe.columns]
    if missing:
        return None, "Missing required columns: " + ", ".join(missing)

    dataframe["description"] = dataframe["description"].fillna("").astype(str)
    dataframe["role"] = dataframe["role"].fillna("").astype(str).str.strip()
    dataframe["job_id"] = dataframe["job_id"].astype(str)
    dataframe["company"] = dataframe["company"].fillna("").astype(str).str.strip()
    dataframe["location"] = dataframe["location"].fillna("").astype(str).str.strip()

    if not dataframe["description"].str.strip().any():
        return None, "No job descriptions were found in the description column."

    return dataframe, None


# ---------------------------------------------------------------------------
# Search & filter (runs locally with Pandas + the same evidence check; no API)
# ---------------------------------------------------------------------------

def parse_skill_query(text: str) -> list[str]:
    """Split a comma/semicolon/newline separated skill query into clean terms."""
    terms = [t.strip() for t in re.split(r"[,;\n]+", text or "")]
    unique = []
    for term in terms:
        if term and term.lower() not in [u.lower() for u in unique]:
            unique.append(term)
    return unique


def search_jobs(
    dataframe: pd.DataFrame,
    job_id_query: str,
    companies: list[str],
    roles: list[str],
    locations: list[str],
    experience_range: tuple[int, int] | None,
    skills: list[str],
    match_all: bool,
) -> pd.DataFrame:
    """Filter job postings by ID, company, role, location, experience and skills."""
    result = dataframe.copy()

    if job_id_query.strip():
        result = result[
            result["job_id"].str.contains(job_id_query.strip(), case=False, regex=False)
        ]
    if companies:
        result = result[result["company"].isin(companies)]
    if roles:
        result = result[result["role"].isin(roles)]
    if locations:
        result = result[result["location"].isin(locations)]
    if experience_range is not None:
        years = pd.to_numeric(result["experience"], errors="coerce")
        result = result[years.between(experience_range[0], experience_range[1])]

    result = result.copy()
    if skills and not result.empty:
        # Synonym-aware: searching "JS" also finds "JavaScript" and vice versa.
        matched = result["description"].apply(
            lambda text: [s for s in skills if find_skill_evidence(s, text)]
        )
        keep = matched.apply(len) == len(skills) if match_all else matched.apply(len) > 0
        result["matched_skills"] = matched.apply(", ".join)
        result = result[keep]
    else:
        result["matched_skills"] = ""

    return result.reset_index(drop=True)


def render_search_tab(dataframe: pd.DataFrame) -> None:
    """UI for finding jobs by skill and narrowing by ID / company / role / location."""
    st.subheader("Search job postings")
    st.caption(
        "Type one or more skills to see which postings require them, then narrow "
        "the results by job ID, company, role, location or experience. "
        "Searching happens locally in the CSV, so it needs no API key."
    )

    skill_text = st.text_input(
        "Skills to search (comma separated)",
        placeholder="e.g. SQL, Python, JS",
        help="Synonyms work: 'JS' matches JavaScript, 'ML' matches Machine Learning.",
        key="search_skills",
    )
    match_mode = st.radio(
        "When several skills are entered, show jobs that have",
        ["Any of the skills", "All of the skills"],
        horizontal=True,
        key="search_mode",
    )

    col1, col2 = st.columns(2)
    with col1:
        job_id_query = st.text_input(
            "Job ID contains", placeholder="e.g. JP045", key="search_job_id"
        )
        roles = st.multiselect(
            "Role",
            sorted(r for r in dataframe["role"].unique() if r),
            key="search_roles",
        )
    with col2:
        companies = st.multiselect(
            "Company",
            sorted(c for c in dataframe["company"].unique() if c),
            key="search_companies",
        )
        locations = st.multiselect(
            "Location",
            sorted(l for l in dataframe["location"].unique() if l),
            key="search_locations",
        )

    experience_range = None
    years = pd.to_numeric(dataframe["experience"], errors="coerce").dropna()
    if not years.empty and int(years.min()) < int(years.max()):
        lo, hi = int(years.min()), int(years.max())
        chosen = st.slider(
            "Experience required (years)", lo, hi, (lo, hi), key="search_experience"
        )
        if chosen != (lo, hi):
            experience_range = chosen

    skills = parse_skill_query(skill_text)
    results = search_jobs(
        dataframe,
        job_id_query,
        companies,
        roles,
        locations,
        experience_range,
        skills,
        match_all=(match_mode == "All of the skills"),
    )

    st.markdown("---")
    st.metric("Matching job postings", f"{len(results)} of {len(dataframe)}")

    if results.empty:
        st.warning("No job postings match these filters. Try removing a filter.")
        return

    display_columns = ["job_id", "company", "role", "location", "experience"]
    if skills:
        display_columns.append("matched_skills")
    st.dataframe(results[display_columns], use_container_width=True, hide_index=True)

    st.subheader("Charts for matching jobs")
    if skills:
        # How many of the matching jobs contain each searched skill (Pandas count).
        skill_counts = pd.Series(
            {
                skill: int(
                    results["matched_skills"]
                    .apply(lambda m: skill in [s.strip() for s in m.split(",")])
                    .sum()
                )
                for skill in skills
            },
            name="jobs",
        )
        st.write("**Jobs per searched skill**")
        st.bar_chart(skill_counts, use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.write("**Matching jobs by role**")
        st.bar_chart(results["role"].value_counts(), use_container_width=True)
    with right:
        st.write("**Matching jobs by location**")
        st.bar_chart(results["location"].value_counts(), use_container_width=True)

    experience_counts = (
        pd.to_numeric(results["experience"], errors="coerce")
        .dropna()
        .astype(int)
        .value_counts()
        .sort_index()
    )
    if not experience_counts.empty:
        st.write("**Matching jobs by years of experience required**")
        st.bar_chart(experience_counts, use_container_width=True)

    selected_id = st.selectbox(
        "View the full description of a job", results["job_id"].tolist(), key="search_view"
    )
    chosen_row = results[results["job_id"] == selected_id].iloc[0]
    st.markdown(
        f"**{chosen_row['role']}** · {chosen_row['company']} · "
        f"{chosen_row['location']} · {chosen_row['experience']} yrs"
    )
    st.text(chosen_row["description"])

    st.download_button(
        label="Download search results as CSV",
        data=results.drop(columns=["matched_skills"]).to_csv(index=False).encode("utf-8"),
        file_name="job_search_results.csv",
        mime="text/csv",
    )


# ---------------------------------------------------------------------------
# Skill analysis (Groq extraction + verification + Pandas counts)
# ---------------------------------------------------------------------------

def render_analysis_tab(dataframe: pd.DataFrame, model: str) -> None:
    roles = sorted(
        role for role in dataframe["role"].dropna().unique().tolist() if role.strip()
    )
    if not roles:
        st.error("No valid job roles were found in the role column.")
        return

    selected_role = st.selectbox("Select a job role", roles)

    st.caption(
        "The Groq API receives only job_id and description for extraction. "
        "Company names and other unnecessary columns are not sent."
    )

    if st.button("Extract and analyze skills", type="primary"):
        api_key = get_api_key()
        if not api_key:
            st.error(
                "Groq API key not found. Add GROQ_API_KEY to your local .env "
                "file or Streamlit app Secrets."
            )
            return

        client = Groq(api_key=api_key)
        selected_rows = dataframe[dataframe["role"] == selected_role]
        result_rows = []
        dropped_total = 0
        progress = st.progress(0)
        status = st.empty()

        try:
            for index, row in enumerate(selected_rows.itertuples(index=False), start=1):
                row_data = row._asdict()
                description = str(row_data.get("description", "")).strip()
                job_id = str(row_data.get("job_id", ""))
                role = str(row_data.get("role", selected_role))

                if not description:
                    status.write(f"Skipping job {job_id}: empty description.")
                    progress.progress(index / len(selected_rows))
                    continue

                status.write(f"Extracting skills from job {job_id} ({index}/{len(selected_rows)})")
                raw_skills = extract_skills(client, model, description)
                verified, dropped = verify_skills(raw_skills, description)
                dropped_total += len(dropped)

                for skill in verified:
                    result_rows.append(
                        {
                            "job_id": job_id,
                            "role": role,
                            "skill": skill,
                        }
                    )

                progress.progress(index / len(selected_rows))

            result_df = pd.DataFrame(
                result_rows, columns=["job_id", "role", "skill"]
            )
            st.session_state["verified_results"] = result_df
            st.session_state["dropped_total"] = dropped_total
            st.session_state["analysis_role"] = selected_role
            st.session_state.pop("role_summary", None)
            status.success("Skill extraction and verification completed.")

        except Exception as exc:
            status.empty()
            st.error(
                "Skill extraction failed. Check your Groq API key, model name, "
                f"connection, and API limits. Details: {exc}"
            )
        finally:
            progress.empty()

    results = st.session_state.get("verified_results")
    if results is None or st.session_state.get("analysis_role") != selected_role:
        return

    st.subheader("Verified skills")
    st.metric("Unsupported skills dropped", st.session_state.get("dropped_total", 0))

    if results.empty:
        st.warning("No verified skills were found for this selected role.")
        return

    st.dataframe(results, use_container_width=True)

    counts = analyze_skills(results, selected_role)
    st.subheader(f"Top 10 skills — {selected_role}")
    if counts.empty:
        st.info("No skills to chart.")
    else:
        chart_data = counts.set_index("skill")["count"]
        st.bar_chart(chart_data, use_container_width=True)
        st.dataframe(counts, use_container_width=True)

    st.subheader("Skill-demand summary")
    if st.button("Generate role summary"):
        api_key = get_api_key()
        if not api_key:
            st.error("GROQ_API_KEY is missing from .env or Streamlit Secrets.")
        else:
            try:
                client = Groq(api_key=api_key)
                with st.spinner("Writing summary from verified counts..."):
                    summary = make_role_summary(client, model, selected_role, counts)
                st.session_state["role_summary"] = summary
            except Exception as exc:
                st.error(f"Could not generate the summary: {exc}")

    if st.session_state.get("role_summary"):
        st.write(st.session_state["role_summary"])

    csv_bytes = results.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download verified skills as CSV",
        data=csv_bytes,
        file_name="verified_job_skills.csv",
        mime="text/csv",
    )


def main():
    st.title("🧩 Job Posting Skill Extractor")
    st.caption(
        "Upload job postings, search them by skill, and explore skill demand by role."
    )

    with st.sidebar:
        st.header("Project settings")
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        st.write("**Groq model:**", model)
        st.write("**Dataset minimum:** 80 rows")
        st.info(
            "Skill extraction uses Groq. Skill verification, searching and all "
            "counts are performed locally with Python/Pandas."
        )

    uploaded_file = st.file_uploader(
        "Upload job_postings.csv",
        type=["csv"],
        help="Required columns: job_id, company, role, location, experience, description",
    )

    if uploaded_file is None:
        st.markdown(
            """
            **Required CSV columns**

            `job_id`, `company`, `role`, `location`, `experience`, `description`

            The assignment dataset should contain at least 80 rows. You can upload
            a smaller file while testing; the app will show a warning.
            """
        )
        return

    dataframe, error = load_and_validate_csv(uploaded_file)
    if error:
        st.error(error)
        return

    if len(dataframe) < 80:
        st.warning(
            f"This file has {len(dataframe)} rows. The project brief requires "
            "at least 80 rows for the submission dataset."
        )
    else:
        st.success(f"CSV loaded and validated: {len(dataframe)} job postings.")

    st.subheader("Dataset preview")
    st.dataframe(dataframe.head(10), use_container_width=True)

    search_tab, analysis_tab = st.tabs(["🔍 Search jobs", "📊 Skill analysis (AI)"])
    with search_tab:
        render_search_tab(dataframe)
    with analysis_tab:
        render_analysis_tab(dataframe, model)


if __name__ == "__main__":
    main()

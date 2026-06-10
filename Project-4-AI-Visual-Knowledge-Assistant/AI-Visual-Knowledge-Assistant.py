"""
DecodeLabs Industrial Training Kit - Batch 2026
Project 4: AI Visual Knowledge Recognition & Learning Assistant
(Advanced Multimodal Document Analytics & Algorithmic Recommendation Pipeline)

Author: Hummam Ahmad
"""

import os
import re
import time
import difflib
import urllib.parse
import urllib3
import cv2
import pdfplumber
import pytesseract
import requests
from bs4 import BeautifulSoup
from pathlib import Path

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ALGORITHMIC KNOWLEDGE DATABASES

SHARED_VOCABULARY = ["Python", "Machine Learning", "Web Development", "Cloud Computing", "Data Science"]

INVERSE_DOMAIN_WEIGHTS = {
    "Python": 1.2,
    "Machine Learning": 2.5,
    "Web Development": 1.5,
    "Cloud Computing": 2.2,
    "Data Science": 2.0
}

CONCEPT_GLOSSARY_DATABASE = {
    "def": {
        "concept": "def (Python Keyword)",
        "description": "The command used to build a reusable block of code in Python. Think of it like defining a recipe once so you can cook it anytime by just calling its name.",
        "link": "https://www.youtube.com/watch?v=NE97cElcomk",
        "tags": ["Python"]
    },
    "class": {
        "concept": "class (Python Object-Oriented Programming)",
        "description": "A structural blueprint used to create customized objects. For example, a 'Car' class defines the basic layout (wheels, engine) so you can build specific cars from it.",
        "link": "https://www.youtube.com/watch?v=apACNr7Hg_0",
        "tags": ["Python"]
    },
    "lambda": {
        "concept": "lambda (Python Anonymous Functions)",
        "description": "A quick, single-line shorthand function that does not need a formal name. Used for short, throwaway math calculations or quick data transformations.",
        "link": "https://www.youtube.com/watch?v=hYzwCsK78Gs",
        "tags": ["Python"]
    },
    "with": {
        "concept": "with (Python Context Manager)",
        "description": "A safety tool that handles setup and cleanup files. When opening a file, it guarantees the file closes properly afterward, even if the program crashes.",
        "link": "https://www.youtube.com/watch?v=Lr0XkaP0wG4",
        "tags": ["Python"]
    },
    "yield": {
        "concept": "yield (Python Generators)",
        "description": "A smart alternative to 'return'. Instead of giving you a massive list all at once and eating up memory, it drips data out one single piece at a time.",
        "link": "https://www.youtube.com/watch?v=tmeKsb2Fras",
        "tags": ["Python"]
    },
    "decorators": {
        "concept": "Decorators (@ Syntax)",
        "description": "A clean way to modify or wrap the behavior of a function or class without permanently rewriting its internal logic.",
        "link": "https://www.youtube.com/watch?v=FsAPt_9Bf3U",
        "tags": ["Python"]
    },
    "list comprehensions": {
        "concept": "List Comprehensions",
        "description": "A compact, elegant syntax shorthand to create new Python lists out of existing sequences using concise single-line loops.",
        "link": "https://www.youtube.com/watch?v=3dt4OGnU5sM",
        "tags": ["Python"]
    },
    "os": {
        "concept": "os module (Operating System Abstraction)",
        "description": "A built-in library that lets Python speak directly to your computer's filesystem to create folders, delete files, or read system directories.",
        "link": "https://www.youtube.com/watch?v=tJxcKyFMTGo",
        "tags": ["Python"]
    },
    "sys": {
        "concept": "sys module (System Parameters and Functions)",
        "description": "Provides control over the internal Python engine. It tracks background system commands, argument inputs, and can force a script to stop running entirely.",
        "link": "https://www.youtube.com/watch?v=rcYnre06SRE",
        "tags": ["Python"]
    },
    "json": {
        "concept": "json module (JavaScript Object Notation Parser)",
        "description": "The translation tool used to convert nested text data into Python dictionaries and vice versa, which is critical for communicating with web systems.",
        "link": "https://www.youtube.com/watch?v=9N6a-VLBa2I",
        "tags": ["Python", "Web Development"]
    },
    "core concepts": {
        "concept": "Machine Learning: Core Concepts",
        "description": "Moving away from hardcoded commands toward models that look at data features (inputs) and learn to predict correct labels (outputs) on their own.",
        "link": "https://www.youtube.com/watch?v=GwIo3gBGUt0",
        "tags": ["Machine Learning"]
    },
    "data preparation": {
        "concept": "Machine Learning: Data Preparation",
        "description": "Cleaning messy data by filling missing cells (Imputation), adjusting varying scales (Scaling), and changing text into numbers so equations can read them.",
        "link": "https://www.youtube.com/watch?v=0xVqLJe9_CY",
        "tags": ["Machine Learning", "Data Science"]
    },
    "learning taxonomy": {
        "concept": "Machine Learning: Taxonomy Divisions",
        "description": "Dividing software models into Supervised Learning (where data has answers) and Unsupervised Learning (where models group unlabelled data by patterns).",
        "link": "https://www.youtube.com/watch?v=tKZTeKsc2xs",
        "tags": ["Machine Learning"]
    },
    "evaluation metrics": {
        "concept": "Machine Learning: Evaluation Metrics",
        "description": "Mathematical scoreboards (like Accuracy or RMSE error tracking) used to verify exactly how correct or skewed a model's real-world predictions are.",
        "link": "https://www.youtube.com/watch?v=2osIZ-dSPGE",
        "tags": ["Machine Learning"]
    },
    "fit": {
        "concept": "fit() method",
        "description": "The foundational training command in Machine Learning. It instructs an algorithm to analyze an array of data and adjust its mathematical weights to learn the patterns.",
        "link": "https://www.youtube.com/watch?v=b4O4VvIorKg",
        "tags": ["Machine Learning"]
    },
    "predict": {
        "concept": "predict() method",
        "description": "The execution command that takes an unlabelled input feature and runs it through a trained model to generate an optimized inference classification.",
        "link": "https://www.youtube.com/watch?v=b4O4VvIorKg",
        "tags": ["Machine Learning"]
    },
    "regression": {
        "concept": "Linear Regression / Continuous Prediction",
        "description": "A statistical supervised learning technique that models the mathematical relationship between input data features and a continuous, numerical output value.",
        "link": "https://www.youtube.com/watch?v=E5RjzSK0fvY",
        "tags": ["Machine Learning", "Data Science"]
    },
    "fetch": {
        "concept": "fetch() API (Web Development)",
        "description": "A browser mechanism used to request data or transfer information to a backend server asynchronously behind the scenes without refreshing the page.",
        "link": "https://www.youtube.com/watch?v=cuEtnrL9-H0",
        "tags": ["Web Development"]
    },
    "async/await": {
        "concept": "Asynchronous Programming (async/await)",
        "description": "Syntax that prevents a website from freezing up. It allows long network requests to finish while keeping the rest of your application completely interactive.",
        "link": "https://www.youtube.com/watch?v=V_Kr9OSfDeU",
        "tags": ["Web Development"]
    },
    "django": {
        "concept": "Django Web Framework & django.db ORM",
        "description": "A powerful high-level Python web framework designed for secure and fast development. It includes an Object-Relational Mapper (ORM) to interact with databases natively using Python classes.",
        "link": "https://www.youtube.com/watch?v=F5mRW0M-AGE",
        "tags": ["Python", "Web Development"]
    },
    "flask": {
        "concept": "Flask Web Framework",
        "description": "A lightweight micro web framework written in Python. It provides the absolute essentials to spin up backend servers and map endpoints quickly without structural overhead.",
        "link": "https://www.youtube.com/watch?v=Z1RJmh_OqeA",
        "tags": ["Python", "Web Development"]
    },
    "iam policy": {
        "concept": "IAM Policy (Identity & Access Management)",
        "description": "A secure rule blueprint that dictates exactly who is authorized to view or modify specific cloud infrastructure servers and database elements.",
        "link": "https://www.youtube.com/watch?v=YQsK4MtsYIs",
        "tags": ["Cloud Computing"]
    },
    "vpc subnet": {
        "concept": "VPC Subnet (Virtual Private Cloud Network Slicing)",
        "description": "An isolated digital sandbox inside a cloud network used to isolate database assets and internal servers away from open public internet access.",
        "link": "https://www.youtube.com/watch?v=jZNv_ldw2w0",
        "tags": ["Cloud Computing"]
    },
    "aws_s3_bucket": {
        "concept": "aws_s3_bucket (Terraform AWS Resource)",
        "description": "A dedicated Infrastructure as Code resource block used to declare, provision, configure, and maintain secure storage buckets on Amazon Web Services automatically.",
        "link": "https://www.youtube.com/watch?v=epD8L_p6V_c",
        "tags": ["Cloud Computing"]
    },
    "terraform": {
        "concept": "Terraform (Infrastructure as Code)",
        "description": "An open-source automation tool that lets engineers define, version, and deploy cloud infrastructure across multiple providers securely using simple text configuration files.",
        "link": "https://www.youtube.com/watch?v=h970ZBgKINg",
        "tags": ["Cloud Computing"]
    },
    "pandas": {
        "concept": "Pandas Data Analysis Library",
        "description": "The elite, go-to Python library built specifically for data handling and data manipulation. It introduces high-performance spreadsheet-like data structures.",
        "link": "https://www.youtube.com/watch?v=F6elz7U_8Bw",
        "tags": ["Python", "Data Science"]
    },
    "dataframe": {
        "concept": "Pandas DataFrame",
        "description": "An advanced, spreadsheet-like two-dimensional grid built inside Python memory. It gives you columns, rows, and heavy computational features to slice numbers.",
        "link": "https://www.youtube.com/watch?v=F6elz7U_8Bw",
        "tags": ["Python", "Data Science"]
    },
    "sklearn": {
        "concept": "Scikit-Learn (sklearn) Library",
        "description": "The standard machine learning library for Python. It contains pre-built utilities to split data arrays, build classification workflows, and execute performance metrics.",
        "link": "https://www.youtube.com/watch?v=0xVqLJe9_CY",
        "tags": ["Python", "Machine Learning"]
    }
}

ITEM_DATABASE = [
    {"id": 101, "title": "Introduction to Python Programming", "tags": ["Python"]},
    {"id": 102, "title": "Advanced Machine Learning & Data Science Course", "tags": ["Python", "Machine Learning", "Data Science"]},
    {"id": 103, "title": "Full-Stack Web Development Bootcamp", "tags": ["Web Development"]},
    {"id": 104, "title": "Cloud Computing Infrastructure with AWS", "tags": ["Cloud Computing"]},
    {"id": 105, "title": "Data Science Fundamentals and Data Analytics", "tags": ["Python", "Data Science"]},
    {"id": 106, "title": "Modern Web Apps with Python Flask & Django", "tags": ["Python", "Web Development"]}
]

def read_image_ocr(image_path):
    """
    OCR Engine: Standardizes image to matrix format, applies adaptive threshold 
    grayscaling to optimize character boundaries, filters empty tokens, 
    and generates a global confidence rating matrix.
    """
    image = cv2.imread(str(image_path))
    if image is None:
        print("[!] File Ingestion Error: OpenCV failed to resolve image asset.")
        return "", 0.0

    gray_frame = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    ocr_data = pytesseract.image_to_data(gray_frame, output_type=pytesseract.Output.DICT)
    
    words = []
    valid_confidences = []

    for i in range(len(ocr_data["text"])):
        clean_token = ocr_data["text"][i].strip()
        if clean_token:
            words.append(clean_token)
            try:
                conf_val = float(ocr_data["conf"][i])
                if conf_val > 0:
                    valid_confidences.append(conf_val)
            except (ValueError, TypeError):
                pass

    unified_text = " ".join(words)
    calculated_avg_confidence = (sum(valid_confidences) / len(valid_confidences)) if valid_confidences else 0.0
    return unified_text, calculated_avg_confidence


def read_pdf_intelligence(pdf_path):
    """
    PDF Intelligence Engine: Establishes safe memory stream channels with external
    PDF document structures to strip text characters page by page.
    """
    extracted_corpus = ""
    try:
        with pdfplumber.open(pdf_path) as pdf_stream:
            for page_frame in pdf_stream.pages:
                raw_page_text = page_frame.extract_text()
                if raw_page_text:
                    extracted_corpus += raw_page_text + "\n"
    except Exception as exc:
        print(f"[!] Critical Document Exception: Failed to read target filesystem mapping. {exc}")
        
    return extracted_corpus


# LIVE WEB SEARCH ENGINE (Project 3 Crawler Backup)
def execute_live_web_crawl(query):
    """
    Dual-Route Live Web Search fallback from Project 3.
    Enforces domain boundaries to keep searches restricted to tech/computing core concepts.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    # BOUNDARY IMPLEMENTATION: Append industry context anchors to search string
    tech_boundary_anchors = "computer science programming technology computing"
    refined_query = f"what is {query} in {tech_boundary_anchors} concept definition"
    
    text_query = urllib.parse.quote_plus(refined_query)
    text_url = f"https://html.duckduckgo.com/html/?q={text_query}"
    
    clean_desc = ""
    # Constrain YouTube video link mapping context as well
    video_link = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(query + ' programming computer science')}"

    try:
        response = requests.get(text_url, headers=headers, timeout=5, verify=False)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            snippets = soup.find_all('a', class_='result__snippet')
            if snippets:
                clean_desc = snippets[0].get_text().strip()
                sentences = [s.strip() for s in clean_desc.replace('!', '.').replace('?', '.').split('.') if s.strip()]
                # Strip out philosophy, literal conversational terms or layout links
                refined = [s for s in sentences if not any(w in s.lower() for w in ["github", "code example", "click here", "philosophy", "existential", "morality"])]
                clean_desc = ". ".join(refined[:2]) + "." if refined else clean_desc
    except Exception:
        pass

    # Safe fallback structured template customized to state the 5 core Tracks
    if not clean_desc or len(clean_desc) < 15:
        clean_desc = (
            f"A conditional operator, operational logic variable, or architecture parameter structure "
            f"utilized across core tracks like Python, Machine Learning, Web Development, Data Science, "
            f"or Cloud Computing to evaluate structural expressions for {query.upper()}."
        )

    if not any(clean_desc.lower().startswith(x) for x in ["a ", "an ", "the ", query.lower()]):
        clean_desc = f"{query} is a computing concept where " + clean_desc[0].lower() + clean_desc[1:]

    return {
        "concept": query,
        "description": clean_desc,
        "link": video_link
    }


# CORE COGNITIVE DISCOVERY ENGINE
def analyze_extracted_corpus(raw_text):
    """
    Scans corpus using string bounds, regex boundary evaluation, and fuzzy matching 
    to filter keywords. Discovered elements are dynamically mapped to active vocabulary profile strings.
    """
    normalized_text = raw_text.lower()
    discovered_keys = set()
    mapped_interests = set()

    for target_key in CONCEPT_GLOSSARY_DATABASE.keys():
        if target_key in normalized_text:
            discovered_keys.add(target_key)

    isolated_tokens = re.findall(r"\b[a-zA-Z_]{2,}\b", normalized_text)
    for raw_token in isolated_tokens:
        # Check against glossary keys with strict 85% character alignment similarity 
        fuzzy_matches = difflib.get_close_matches(raw_token, CONCEPT_GLOSSARY_DATABASE.keys(), n=1, cutoff=0.85)
        if fuzzy_matches:
            discovered_keys.add(fuzzy_matches[0])
            
    print("\n[🎯 CONCEPT RECOGNITION REPORT]")
    if not discovered_keys:
        print(" -> No known systemic technical signatures found in active memory registries.")
    else:
        for recognized_key in discovered_keys:
            concept_meta = CONCEPT_GLOSSARY_DATABASE[recognized_key]
            print(f"  Recognized Signature: {concept_meta['concept']}")
            print(f"    └─ Definition: {concept_meta['description']}")
            print(f"    └─ Link:       {concept_meta['link']}")
            
            # Map structural components back to active vector tracking groups
            for linked_tag in concept_meta["tags"]:
                mapped_interests.add(linked_tag)
                
    return list(mapped_interests)


# VECTOR COMPUTATION RECOMMENDATION INTERFACE
def text_to_binary_vector(tags_list, vocabulary):
    return [1 if tag in tags_list else 0 for tag in vocabulary]


def calculate_weighted_jaccard(vector_user, vector_item, vocabulary, weights):
    intersection_weight = 0.0
    union_weight = 0.0
    for idx, tag in enumerate(vocabulary):
        weight = weights.get(tag, 1.0)
        user_has_it = vector_user[idx]
        item_has_it = vector_item[idx]
        if user_has_it and item_has_it:
            intersection_weight += weight
            union_weight += weight
        elif user_has_it or item_has_it:
            union_weight += weight
    return intersection_weight / union_weight if union_weight > 0 else 0.0


def processing_recommendation_pipeline(resolved_interest_tags):
    """
    Takes derived domain vectors from structural documents and channels them into 
    the Project 3 mathematical matrix loops.
    """
    if not resolved_interest_tags:
        print("\n[⚠️ MATCH ENGINE INTERCEPT]: Pipeline structural arrays empty. No courses can be prioritized.")
        return

    print("\n------------------------------------------------------------------------")
    print(f"Resolved Functional Profile Dimensions: {resolved_interest_tags}")
    
    # Intercept missing prerequisites automatically
    if any(t in resolved_interest_tags for t in ["Machine Learning", "Data Science"]) and "Python" not in resolved_interest_tags:
        print("[AI INFERENCE INTERCEPT]: Math matrices require script automation frameworks.")
        print(" >> Systematically appending 'Python' vector arrays as a functional base.")
        resolved_interest_tags.append("Python")

    user_vector = text_to_binary_vector(resolved_interest_tags, SHARED_VOCABULARY)
    scored_catalog = []

    for item in ITEM_DATABASE:
        item_vector = text_to_binary_vector(item["tags"], SHARED_VOCABULARY)
        similarity = calculate_weighted_jaccard(user_vector, item_vector, SHARED_VOCABULARY, INVERSE_DOMAIN_WEIGHTS)
        
        scored_item = item.copy()
        scored_item["score"] = round(similarity, 4)
        scored_catalog.append(scored_item)
        
    scored_catalog.sort(key=lambda x: x["score"], reverse=True)
    
    print("\n========================================================================")
    print("                    AI MULTIMODAL LEARNING RECOMMENDATIONS              ")
    print("========================================================================")
    for rank, match in enumerate(scored_catalog[:3], 1):
        if match['score'] > 0:
            print(f"Rank {rank} | Engine Alignment Profile Score: {round(match['score'] * 100, 2)}%")
            print(f"       Target Course Track: {match['title']}")
            print(f"       Mapped Attributes  : {match['tags']}")
            print("------------------------------------------------------------------------")


# MAIN MENU CONTROLLER
def main():
    while True:
        print("\n" + "="*75)
        print("      DECODELABS MULTIMODAL ASSISTANT SYSTEM -- [PROJECT 4 ACTIVE]      ")
        print("="*75)
        print(" 1. Ingest Vision Screen Capture & Run OCR Framework")
        print(" 2. Parse Structural PDF Document Intelligence")
        print(" 3. Access Instant Tech Manual Search Vault (With Live Web Crawl)")
        print(" 4. Terminate Core Engine Processes")
        mode_choice = input("\nSelect Execution Sequence [1-4] >> ").strip()

        if mode_choice == '4':
            print("\n[+] Deallocating standard runtime frames. System shutdown clean. Goodbye!")
            break

        elif mode_choice == '1':
            file_str = input("\nEnter system filesystem route to image screenshot asset >> ").strip()
            path_obj = Path(file_str)
            if not path_obj.exists() or not path_obj.is_file():
                print("[!] Local IO Abort: Path trace failed or file object does not exist.")
                continue
                
            print("\n[⚙️ SYSTEM OPERATION]: Instantiating structural pixels grayscaling grids...")
            extracted_text, confidence = read_image_ocr(path_obj)
            
            print("\n========================= PARSED CORPUS TEXT =========================")
            print(extracted_text if extracted_text else "[Empty Core Strings Detected]")
            print("========================================================================")
            print(f" COGNITIVE ACCURACY CONFIDENCE SCORING: {confidence:.2f}%")
            
            derived_tags = analyze_extracted_corpus(extracted_text)
            processing_recommendation_pipeline(derived_tags)
            input("\n[Press Enter to return to primary tracking panel...]")

        elif mode_choice == '2':
            file_str = input("\nEnter system filesystem route to programmatic PDF document >> ").strip()
            path_obj = Path(file_str)
            if not path_obj.exists() or not path_obj.is_file():
                print("[!] Local IO Abort: Path trace failed or file object does not exist.")
                continue

            print("\n[⚙️ SYSTEM OPERATION]: Unpacking multi-page layout structures inside RAM...")
            extracted_text = read_pdf_intelligence(path_obj)
            
            print("\n========================= PARSED CORPUS TEXT =========================")
            print(extracted_text[:1500] + ("\n\n[... TEXT TRUNCATED FOR CONSOLE DISPLAY PROFILE ...]" if len(extracted_text) > 1500 else ""))
            print("========================================================================")
            
            derived_tags = analyze_extracted_corpus(extracted_text)
            processing_recommendation_pipeline(derived_tags)
            input("\n[Press Enter to return to primary tracking panel...]")

        elif mode_choice == '3':
            print("\n--- HYBRID SYSTEM CONCEPT SEARCH VAULT ---")
            user_query = input("Enter specific command string or keyword >> ").strip()
            if not user_query:
                continue

            query_lower = user_query.lower().strip()
            matched_key = None
            for key in CONCEPT_GLOSSARY_DATABASE.keys():
                if query_lower == key or (len(query_lower) >= 3 and query_lower in key):
                    matched_key = key
                    break
            
            if not matched_key:
                fuzzy_match = difflib.get_close_matches(query_lower, list(CONCEPT_GLOSSARY_DATABASE.keys()), n=1, cutoff=0.65)
                if fuzzy_match:
                    matched_key = fuzzy_match[0]

            if matched_key:
                data = CONCEPT_GLOSSARY_DATABASE[matched_key]
                print("\n------------------------------------------------------------")
                print(f"Target Concept Found: {data['concept']} [LOCAL REGISTRY MATCH]")
                print(f"Simplified Explanation: {data['description']}")
                print(f"Explaining Video Link: {data['link']}")
                print("------------------------------------------------------------")
                processing_recommendation_pipeline(data["tags"])
            else:
                live_data = execute_live_web_crawl(user_query)
                print("\n------------------------------------------------------------")
                print(f"Target Concept Found: {live_data['concept']} [DYNAMIC WEB EXTRACTION]")
                print(f"Simplified Explanation: {live_data['description']}")
                print(f"Explaining Video Link: {live_data['link']}")
                print("------------------------------------------------------------")
                
            input("\n[Press Enter to return to primary tracking panel...]")
            
        else:
            print("[!] Interface Exception: Operational parameter selection out of bounds.")


if __name__ == "__main__":
    main()
    
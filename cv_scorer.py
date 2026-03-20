import re
import PyPDF2

def read_cv(file_path):
    with open(file_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
    return text.lower()
print("CV Scorer ready!")

def read_job_description():
    print("\nPaste the job descrition below.")
    print("When done, type 'END' on a new line and press Enter:\n")

    lines = []
    while True:
        line = input()
        if line.strip() == 'END':
            break
        lines.append(line)
    return '\n'.join(lines).lower()

def extract_keywords(text):
    stop_words = ['a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 
                  'to', 'for', 'of', 'with', 'is', 'was', 'are', 'were', 
                  'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did',
                  'will', 'would', 'could', 'should', 'not', 'this', 'that',
                  'it', 'its', 'we', 'you', 'they', 'he', 'she', 'as', 'by']
    words = re.findall(r'\b[a-z]+\b', text)
    keywords = [word for word in words if word not in stop_words and len(word) >2]

    return set(keywords)

def score_cv(cv_text, job_text):
    cv_keywords = extract_keywords(cv_text)
    job_keywords = extract_keywords(job_text)

    matching = cv_keywords.intersection(job_keywords)
    missing = job_keywords.difference(cv_keywords)

    score = (len(matching) / len(job_keywords)) * 100

    print("\n" + "=" * 50)
    print("CV MATCH SCORE")
    print("=" * 50)
    print(f"\n Score: {round(score, 1)}%")
    print(f"\n Matching keywords ({len(matching)}):")
    print(", ".join(sorted(matching)))
    print(f"\n Missing keywords ({len(missing)}):")
    print(", ".join(sorted(missing)))
    print("\n" + "=" * 50)
    
    if score >= 75:
        print(" Excellent match! Your CV is well optimised!")
    elif score >= 50:
        print(" Good match! Add the missing keywords to improve!")
    else:
        print(" Low match! Update your CV with the missing keywords!")   

cv_path = input("\nEnter your CV file path: ")
cv_text = read_cv(cv_path)
job_text = read_job_description()
score_cv(cv_text, job_text)
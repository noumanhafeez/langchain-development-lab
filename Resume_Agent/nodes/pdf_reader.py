from pypdf import PdfReader

def read_pdf(path):

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:

            text += page_text

    return text


def load_resume(state):

    resume = read_pdf(
        "data/resume.pdf"
    )

    return {
        "resume_text": resume
    }

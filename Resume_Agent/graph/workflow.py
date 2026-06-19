from langgraph.graph import (
    StateGraph,
    END
)

from schemas.state import (
    ResumeState
)

from nodes.pdf_reader import (
    load_resume
)

from nodes.extract_skills import (
    extract_skills
)

from nodes.rewrite_resume import (
    rewrite_resume
)

from nodes.generate_doc import (
    generate_pdf
)


graph = StateGraph(
    ResumeState
)

graph.add_node(
    "load_resume",
    load_resume
)

graph.add_node(
    "extract_skills",
    extract_skills
)

graph.add_node(
    "rewrite_resume",
    rewrite_resume
)

graph.add_node(
    "generate_pdf",
    generate_pdf
)

graph.set_entry_point(
    "load_resume"
)

graph.add_edge(
    "load_resume",
    "extract_skills"
)

graph.add_edge(
    "extract_skills",
    "rewrite_resume"
)

graph.add_edge(
    "rewrite_resume",
    "generate_pdf"
)

graph.add_edge(
    "generate_pdf",
    END
)

app = graph.compile()
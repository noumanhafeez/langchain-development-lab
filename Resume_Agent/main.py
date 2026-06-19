from graph.workflow import app


job_description = """
Looking for MERN stack engineer.

Requirements:

React
Node.js
MongoDB
Express
REST APIs
Git
Deployment
"""


result = app.invoke(
    {
        "job_description": job_description
    }
)

print(
    "\nDONE\n"
)

print(
    result[
        "optimized_resume"
    ]
)
"""A list of skills the matcher knows about.

Each skill has a main name and some other ways people write it.
Add your own skills here to make the matcher smarter.
"""

SKILLS: dict[str, list[str]] = {
    # programming languages
    "python": [],
    "java": [],
    "javascript": ["js"],
    "typescript": ["ts"],
    "c++": [],
    "c#": [],
    "rust": [],
    "swift": [],
    "sql": ["mysql", "postgresql", "sqlite"],
    "html": [],
    "css": [],
    # web and software engineering
    "react": ["reactjs", "react.js"],
    "rest api": ["rest apis", "restful"],
    "api": ["apis"],
    "git": [],
    "github": [],
    "docker": [],
    "linux": [],
    "agile": ["scrum", "kanban"],
    "software testing": ["unit tests", "unit testing", "pytest", "test automation"],
    "software engineering": [],
    "object-oriented programming": ["oop", "object oriented"],
    # data
    "data analysis": ["data analytics", "analytics"],
    "data visualization": ["data visualisation", "visualization", "visualisation"],
    "data cleaning": ["data preprocessing", "data preparation", "data validation"],
    "data modeling": ["data modelling", "data models"],
    "pandas": [],
    "numpy": [],
    "statistics": ["statistical"],
    "excel": [],
    "tableau": [],
    "power bi": ["powerbi"],
    "streamlit": [],
    "database": ["databases"],
    "etl": ["data pipeline", "data pipelines"],
    # AI
    "machine learning": ["ml"],
    "deep learning": [],
    "neural networks": ["neural network", "cnn"],
    "computer vision": [],
    "scikit-learn": ["sklearn", "scikit learn"],
    "pytorch": [],
    "tensorflow": [],
    "llm": ["llms", "large language model", "large language models"],
    "prompt engineering": ["prompting", "prompt optimization"],
    "generative ai": ["genai", "gen ai"],
    "ai agents": ["llm agents", "ai agent"],
    "nlp": ["natural language processing"],
    # tools and office
    "powerpoint": [],
    "microsoft word": ["ms word"],
    "microsoft office": ["ms office"],
    "sharepoint": [],
    "jira": [],
    "trello": [],
    # soft skills
    "teamwork": ["team player", "collaboration", "work in a team", "worked in a team", "in a team of"],
    "communication": ["communicative"],
    "problem solving": ["problem-solving", "solution-oriented"],
    "project management": [],
    "event organization": ["event organisation", "event planning", "organizing events"],
    "presentation": ["presentations", "presenting"],
}
